"""Inspection only for reviewers. Run only with prepared pinned copies in an offline temp cwd."""
from __future__ import annotations

import difflib
import hashlib
import importlib.util
from itertools import permutations
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

import numpy as np

PIN = 'ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede'
INIT_SEED = 4619122171158768524
STEP_SEED = 0
INFO = ('pre_violation', 'projection_active', 'projection_norm',
        'projection_relative_state', 'projection_relative_update', 'g_min_pre', 'g_min')


def emit(**event):
    print(json.dumps(event, sort_keys=True), flush=True)


def require(test, message):
    if not test:
        raise AssertionError(message)


def replace_once(text, a, b):
    require(text.count(a) == 1, 'expected exactly one patch anchor')
    return text.replace(a, b, 1)


def setup():
    def ip(*args):
        return json.loads(subprocess.check_output(['ip', '-j', *args], text=True))

    links = ip('link', 'show')
    interfaces = [link['ifname'] for link in links]
    lo_up = any('UP' in link['flags'] for link in links if link['ifname'] == 'lo')
    v4_routes = ip('-4', 'route', 'show')
    v6_routes = ip('-6', 'route', 'show')
    emit(event='network', interfaces=interfaces, lo_up=lo_up,
         ipv4_routes=len(v4_routes), ipv6_routes=len(v6_routes))
    require(interfaces == ['lo'] and not lo_up and not v4_routes and not v6_routes,
            'expected a network namespace with no usable interfaces or routes')
    config = np.show_config(mode='dicts')['Build Dependencies']
    keys = ('name', 'version', 'openblas configuration', 'detection method', 'found')
    libs = {name: {key: config.get(name, {}).get(key) for key in keys} for name in ('blas', 'lapack')}
    cpu = next(line.split(':', 1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines()
               if line.startswith('model name'))
    emit(event='environment', python=platform.python_version(), numpy=np.__version__,
         machine=platform.machine(), cpu=cpu, byteorder=sys.byteorder, libraries=libs,
         threads={k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS',
                                                  'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')},
         rng=type(np.random.default_rng(STEP_SEED).bit_generator).__name__)
    base = Path('baseline_locked.py')
    require(base.is_file() and not base.stat().st_mode & 0o222, 'baseline must be read-only')
    require(not any(p.exists() for p in (Path('candidate.py'), Path('wrong_zero.py'))),
            'use a fresh temporary directory')
    raw = base.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PIN, 'baseline bytes differ from the pin')
    original = raw.decode('utf-8')
    candidate = replace_once(original,
        '    shuffle_driver: bool = False,\n) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:',
        '    shuffle_driver: bool = False,\n    *,\n    asymmetry: float = 0.0,\n    directed_pair: tuple[int, int] = (0, 1),\n) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:')
    before_step, advance, after_step = (original[:original.index('def advance_state(')],
        candidate[candidate.index('def advance_state('):candidate.index('def simulate_prefix(')],
        original[original.index('def simulate_prefix('):])
    advance = replace_once(advance, '    N = state.N\n    edges = compute_edges(N)\n',
        '    asymmetry = float(asymmetry)\n'
        '    if not math.isfinite(asymmetry) or not 0.0 <= asymmetry <= 1.0:\n'
        '        raise ValueError("asymmetry must be finite and in [0, 1]")\n'
        '    N = state.N\n'
        '    if N >= 2:\n'
        '        i, j = directed_pair\n'
        '        if not all(isinstance(k, (int, np.integer)) and not isinstance(k, (bool, np.bool_)) for k in (i, j)) or i == j or not (0 <= i < N and 0 <= j < N):\n'
        '            raise ValueError("directed_pair must contain two distinct in-range integer indices")\n'
        '    edges = compute_edges(N)\n')
    candidate = before_step + advance + after_step
    proposal = '    if asymmetry == 0.0 or N == 1:\n'
    candidate = replace_once(candidate,
        '    B_unprojected = 0.5 * (B_unprojected + B_unprojected.T)\n'
        '    np.fill_diagonal(B_unprojected, 0.0)\n',
        proposal +
        '        B_unprojected = 0.5 * (B_unprojected + B_unprojected.T)\n'
        '        np.fill_diagonal(B_unprojected, 0.0)\n'
        '    else:\n'
        '        symmetric = 0.5 * (B_unprojected + B_unprojected.T)\n'
        '        np.fill_diagonal(symmetric, 0.0)\n'
        '        directed = B_unprojected.copy()\n'
        '        np.fill_diagonal(directed, 0.0)\n'
        '        directed[i, j] *= 0.5\n'
        '        B_unprojected = (1.0 - asymmetry) * symmetric + asymmetry * directed\n')
    wrong = replace_once(candidate, proposal,
        '    if asymmetry == 0.0:\n        asymmetry = 1.0\n' + proposal)
    for name, text in (('candidate.py', candidate), ('wrong_zero.py', wrong)):
        Path(name).write_bytes(text.encode('utf-8'))
        diff = difflib.unified_diff(original.splitlines(True), text.splitlines(True),
                                    fromfile=base.name, tofile=name, n=0)
        Path(name + '.diff.txt').write_text(''.join(diff), encoding='utf-8')
    sources = [base, Path('candidate.py'), Path('wrong_zero.py')]
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
    require(len(set(hashes.values())) == 3 and len({p.resolve() for p in sources}) == 3,
            'baseline and variants must be distinct files and bytes')
    emit(event='source_pins_before_import', sha256=hashes)
    return [load(p) for p in sources]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    require(Path(module.__file__).resolve() == path.resolve(), 'unexpected module origin')
    return module


def fixture(module, cfg, star=False):
    theta = np.zeros(cfg.N, dtype=np.float64)
    B = np.zeros((cfg.N, cfg.N), dtype=np.float64)
    if star:
        B[0, 1:] = B[1:, 0] = 1 / 8
    else:
        B[0, 1] = B[1, 0] = 1 / 4
    acc = np.ones(B.shape, dtype=np.complex128)
    require(cfg.delay_steps + 1 == 51, 'fixture must have 51 history slots')
    return module.DynamicState(theta=theta, B=B, coherence_acc=acc,
                               history=[theta.copy() for _ in range(51)])


def fields(state):
    return {'B': state.B, 'theta': state.theta, 'coherence_acc': state.coherence_acc,
            **{f'history[{k}]': slot for k, slot in enumerate(state.history)}}


def check_ownership(a, b):
    arrays = list(fields(a).values()) + list(fields(b).values())
    require(all(not np.shares_memory(x, y) for k, x in enumerate(arrays) for y in arrays[:k]),
            'mutable state arrays overlap')


def snapshot(state, step_return=None):
    # Include B first: the wrong-variant oracle must stop at the changed ordered entry.
    result = {name: value.copy(order='C') for name, value in fields(state).items()}
    if step_return is not None:
        physical, driver, info = step_return
        require(set(info) == set(INFO), 'diagnostic keys differ from the contract')
        result['R_physical'] = physical.copy(order='C')
        result['R_driver'] = driver.copy(order='C')
        for name in INFO:
            expected_type = bool if name in INFO[:2] else float
            require(type(info[name]) is expected_type, f'diagnostic type: {name}')
            result[name] = np.asarray(info[name])
    return result


def record(a, b, idx, field, reason='bytes'):
    return {'field': field, 'index': idx, 'reason': reason,
            'locked_bits': (a if idx is None else a[idx]).tobytes().hex(),
            'variant_bits': (b if idx is None else b[idx]).tobytes().hex()}


def first_diff(a, b):
    if a.keys() != b.keys():
        return {'field': 'snapshot_keys', 'index': None, 'locked_keys': list(a), 'variant_keys': list(b)}
    for field, x in a.items():
        y = b[field]
        if x.shape != y.shape or x.dtype != y.dtype:
            return {'field': field, 'index': None, 'locked_shape': x.shape, 'variant_shape': y.shape,
                    'locked_dtype': x.dtype.str, 'variant_dtype': y.dtype.str,
                    **record(x, y, None, field, 'shape/dtype')}
        bad = ~(np.isfinite(x) & np.isfinite(y))
        if bad.any():
            idx = np.unravel_index(int(np.argmax(bad)), x.shape) if x.ndim else ()
            return record(x, y, tuple(int(i) for i in idx), field, 'nonfinite')
        xb, yb = x.tobytes(order='C'), y.tobytes(order='C')
        if xb != yb:
            offset = next(i for i, (left, right) in enumerate(zip(xb, yb)) if left != right)
            idx = np.unravel_index(offset // x.itemsize, x.shape) if x.ndim else ()
            return record(x, y, tuple(int(i) for i in idx), field)
    return None


def snap_hash(snap):
    h = hashlib.sha256()
    for name, v in snap.items():
        h.update(f'{name}:{v.dtype.str}:{v.shape}\n'.encode())
        h.update(v.tobytes(order='C'))
    return h.hexdigest()


def values(a):
    return {idx: {'value': float(a['B'][i, j]), 'bits': a['B'][i, j].tobytes().hex()}
            for idx, i, j in [('0,1', 0, 1), ('1,0', 1, 0)]}


def run_case(case, base, variant):
    cfg_a, cfg_b = base.DEFAULT_MODEL_CONFIG, variant.DEFAULT_MODEL_CONFIG
    seeded = case in ('Z0', 'ZS')
    shuffle = case == 'ZS'
    steps = 64 if seeded else 1
    e = 1.0 if case == 'D1' else 0.0
    emit(event='start', case=case, init_seed=INIT_SEED if seeded else None, step_seed=STEP_SEED,
         shuffle_driver=shuffle, steps=[0, steps-1], asymmetry=e, module=variant.__name__)
    a = base.initialize_state(INIT_SEED, cfg_a) if seeded else fixture(base, cfg_a, case == 'ZG')
    b = variant.initialize_state(INIT_SEED, cfg_b) if seeded else fixture(variant, cfg_b, case == 'ZG')
    ra, rb = np.random.default_rng(STEP_SEED), np.random.default_rng(STEP_SEED)
    check_ownership(a, b)
    before_a, before_b = snapshot(a), snapshot(b)
    diff = first_diff(before_a, before_b)
    if diff:
        emit(event='mismatch', case=case, step='init', **diff)
        return False
    emit(event='init_equal', case=case, sha256=snap_hash(before_a))
    for step in range(steps):
        x = snapshot(a, base.advance_state(a, cfg_a, ra, shuffle_driver=shuffle))
        y = snapshot(b, variant.advance_state(b, cfg_b, rb, shuffle_driver=shuffle, asymmetry=e))
        diff = first_diff(x, y)
        if diff:
            emit(event='first_difference', case=case, step=step, **diff)
        if case in ('D1', 'W0'):
            if diff is None or (diff['field'], diff['index'], diff['reason']) != ('B', (0, 1), 'bytes'):
                return False
            # W0 is rejected by the unmodified ZF comparison at the first mismatch.
            # D1 deliberately differs; separately check only the positive witnesses
            # specified in the design, including both same-step reporting channels.
            emit(event='ordered_pair', case=case, step=step, locked=values(x), variant=values(y),
                 locked_info={k: x[k].item() for k in INFO}, variant_info={k: y[k].item() for k in INFO})
            if case == 'W0':
                return True
            adjusted = x['B'].copy()
            adjusted[0, 1] *= 0.5
            key = ('B', 'R_physical', 'R_driver', 'pre_violation')
            expected = {'B': adjusted, 'R_physical': x['R_physical'], 'R_driver': x['R_driver'],
                        'pre_violation': np.asarray(False)}
            special_diff = first_diff(expected, {k: y[k] for k in key})
            if special_diff:
                emit(event='control_mismatch', case=case, step=step, **special_diff)
                return False
            require(all(np.isfinite(z).all() for z in (*x.values(), *y.values())), 'nonfinite D1 field')
            return not x['pre_violation'].item() and x['B'][1, 0] > 0
        if diff:
            return False
        if case in ('ZF', 'ZG'):
            expected_gate = np.asarray(case == 'ZG')
            expected = {'pre_violation': expected_gate}
            if case == 'ZG':
                expected['projection_active'] = np.asarray(True)
            diff = first_diff(expected, {k: x[k] for k in expected})
            if diff:
                emit(event='fixture_mismatch', case=case, step=step, **diff)
                return False
        rng_hash = None
        if shuffle:
            state_a = json.dumps(ra.bit_generator.state, sort_keys=True).encode()
            state_b = json.dumps(rb.bit_generator.state, sort_keys=True).encode()
            if state_a != state_b:
                emit(event='rng_mismatch', case=case, step=step, field='RNG state', index=None,
                     locked_bits=state_a.hex(), variant_bits=state_b.hex())
                return False
            rng_hash = hashlib.sha256(state_a).hexdigest()
        # Supplemental, read-only check using the original validator on both zero paths.
        # Never use prefix/future runners or call validate on a directed result.
        a.validate(cfg_a, step)
        b.validate(cfg_b, step)
        unchanged_a, unchanged_b = snapshot(a), snapshot(b)
        for before, after in ((x, unchanged_a), (y, unchanged_b)):
            diff = first_diff({k: before[k] for k in after}, after)
            if diff:
                emit(event='validator_changed_state', case=case, step=step, **diff)
                return False
        emit(event='step_equal', case=case, step=step, sha256=snap_hash(x),
             info={k: x[k].item() for k in INFO}, rng_state_sha256=rng_hash,
             validate='accepted unchanged on both sides')
    return True


def new_fixture(module, cfg, name, pair):
    state = fixture(module, cfg)
    state.B.fill(0)
    if name == 'triangle':
        for i, j in permutations(range(3), 2):
            state.B[i, j] = 1/4
    elif name == 'star':
        for j in range(cfg.N):
            if j != 1:
                state.B[1, j] = state.B[j, 1] = 1/8
    else:
        i, j = pair
        state.B[i, j] = state.B[j, i] = 1/4
    return state


def star_oracle(B, driver, cfg, pair):
    raw = np.maximum(B + cfg.dt * ((cfg.eta + cfg.mu) * driver - cfg.mu - cfg.gamma * B), 0.0)
    np.fill_diagonal(raw, 0.0)
    raw[pair] *= 0.5
    sums = np.sum(raw, axis=1)
    require(list(np.flatnonzero(sums + cfg.scale_epsilon > cfg.capacity)) == [1],
            'oracle expects only the centre to bind')
    scale = cfg.capacity / (sums[1] + cfg.scale_epsilon)
    for j in range(cfg.N):
        if j != 1:
            raw[1, j] *= scale
            raw[j, 1] *= scale
    return raw


def trial(case, name, pair, flavor, base, variant):
    expected_gate = name == 'star'
    cfg_a, cfg_b = base.DEFAULT_MODEL_CONFIG, variant.DEFAULT_MODEL_CONFIG
    a, b = new_fixture(base, cfg_a, name, pair), new_fixture(variant, cfg_b, name, pair)
    check_ownership(a, b)
    before_a, before_b = snapshot(a), snapshot(b)
    diff = first_diff(before_a, before_b)
    if diff:
        emit(event='unexpected', case=case, pair=pair, step='init', **diff)
        return False
    ra, rb = np.random.default_rng(STEP_SEED), np.random.default_rng(STEP_SEED)
    x = snapshot(a, base.advance_state(a, cfg_a, ra, shuffle_driver=False))
    y = snapshot(b, variant.advance_state(b, cfg_b, rb, shuffle_driver=False,
                                        asymmetry=float(flavor == 'D1'), directed_pair=pair))
    full_diff = first_diff(x, y)

    def check(diff):
        if diff:
            emit(event='unexpected', case=case, pair=pair, step=0, **diff)
        return not diff

    flags = {key: np.asarray(expected_gate) for key in ('pre_violation', 'projection_active')}
    if flavor == 'ZF':
        if not check(full_diff) or not check(first_diff(flags, {k: x[k] for k in flags})):
            return False
        a.validate(cfg_a, 0)
        b.validate(cfg_b, 0)
        for old, after in [(x, snapshot(a)), (y, snapshot(b))]:
            if not check(first_diff({k: old[k] for k in after}, after)):
                return False
    else:
        first = (0, 1) if name == 'star' and pair == (1, 2) else pair
        expected_B = x['B'].copy()
        if name == 'star':
            expected_B = star_oracle(before_a['B'], x['R_driver'], cfg_a, pair)
        else:
            expected_B[pair] *= 0.5
        if full_diff is None or (full_diff['field'], full_diff['index'], full_diff['reason']) != ('B', first, 'bytes'):
            emit(event='unexpected_first', case=case, pair=pair, step=0, expected_index=first,
                 difference=full_diff or record(x['B'], y['B'], first, 'B', 'missing difference'))
            return False
        emit(event='expected_difference', case=case, pair=pair, step=0, **full_diff)
        if flavor == 'W0':
            if not check(first_diff({'B': np.asarray(expected_B[first])}, {'B': np.asarray(y['B'][first])})):
                return False
        else:
            expected = {'B': expected_B, 'R_physical': x['R_physical'], 'R_driver': x['R_driver'], **flags}
            if not check(first_diff(expected, {k: y[k] for k in expected})):
                return False
            if not check(first_diff(flags, {k: x[k] for k in flags})):
                return False
            require(name == 'star' or x['B'][pair[::-1]] > 0, 'reverse edge must be positive')
        require(all(np.isfinite(v).all() for v in (*x.values(), *y.values())), 'nonfinite snapshot')
    emit(event='trial', case=case, flavor=flavor, pair=pair, step=0, status='PASS',
         initial_sha256=snap_hash(before_a), locked_sha256=snap_hash(x), variant_sha256=snap_hash(y),
         locked_B_pair=float(x['B'][pair]), variant_B_pair=float(y['B'][pair]),
         gate=[x['pre_violation'].item(), y['pre_violation'].item()],
         projection=[x['projection_active'].item(), y['projection_active'].item()])
    return True


def bit_flip(base, pair):
    cfg = base.DEFAULT_MODEL_CONFIG
    state = new_fixture(base, cfg, 'pair', pair)
    locked = snapshot(state, base.advance_state(state, cfg, np.random.default_rng(STEP_SEED)))
    flipped = {k: v.copy() for k, v in locked.items()}
    flipped['B'].view(np.uint64)[pair] ^= np.uint64(1)
    diff = first_diff(locked, flipped)
    ok = diff is not None and (diff['field'], diff['index'], diff['reason']) == ('B', pair, 'bytes')
    emit(event='bit_flip', pair=pair, step=0, difference=diff, status='PASS' if ok else 'FAIL')
    return ok


def main():
    base, candidate, wrong = setup()
    failed, passed = 0, 0

    def run(case, pair, fn, *args):
        nonlocal failed, passed
        try:
            ok = bool(fn(*args))
        except (AssertionError, RuntimeError, ValueError, TypeError) as exc:
            emit(event='unexpected_exception', case=case, pair=pair, type=type(exc).__name__, detail=str(exc))
            ok = False
        emit(event='verdict', case=case, pair=pair, status='PASS' if ok else 'FAIL')
        failed += not ok
        passed += ok

    for case in ('Z0', 'ZS', 'ZF', 'ZG', 'D1', 'W0'):
        run('regression-' + case, (0, 1), run_case, case, base, wrong if case == 'W0' else candidate)
    for flavor in ('ZF', 'D1', 'W0'):
        for pair in permutations(range(base.DEFAULT_MODEL_CONFIG.N), 2):
            case = flavor + '-all'
            run(case, pair, trial, case, 'pair', pair, flavor, base, wrong if flavor == 'W0' else candidate)
    for name, case, pairs in [('triangle', 'ZF3', [(0, 1), (1, 2)]), ('star', 'ZG3', [(1, 2), (2, 1)])]:
        for flavor in ('ZF', 'D1', 'W0'):
            for pair in pairs:
                run(case + '-' + flavor, pair, trial, case, name, pair, flavor, base,
                    wrong if flavor == 'W0' else candidate)
    for pair in ((0, 1), (1, 2), (11, 10)):
        run('bit-flip', pair, bit_flip, base, pair)
    require(hashlib.sha256(Path('baseline_locked.py').read_bytes()).hexdigest() == PIN, 'baseline pin changed')
    emit(event='complete', baseline_unchanged=True, passed=passed, failed=failed)
    raise SystemExit(bool(failed))


if __name__ == '__main__':
    main()
