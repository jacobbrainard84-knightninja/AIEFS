"""Inspection harness. Run only in an offline scratch directory with the pinned inputs."""
import difflib
import hashlib
from pathlib import Path
import subprocess

from run_wave3 import (PIN, STEP_SEED, check_ownership, emit, first_diff, load,
                       new_fixture, np, replace_once, require, snapshot)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fixture_step(module, pair, directed):
    cfg = module.DEFAULT_MODEL_CONFIG
    state = new_fixture(module, cfg, 'pair', pair)
    return state, cfg, {'asymmetry': 1.0, 'directed_pair': pair} if directed else {}


def metrics(matrix, pair):
    i, j = pair
    a, b = matrix[i, j], matrix[j, i]
    return {'B_forward': np.asarray(a), 'B_reverse': np.asarray(b),
            'pair_sum': np.asarray(a + b), 'forward_minus_reverse': np.asarray(a - b)}


def report(pair, module, diff):
    if diff:
        emit(event='mismatch', pair=pair, variant=module, step=0, **diff)
        raise SystemExit(1)


def main():
    def ip(*args):
        import json
        return json.loads(subprocess.check_output(['ip', '-j', *args], text=True))

    links = ip('link', 'show')
    emit(event='offline', interfaces=[x['ifname'] for x in links], flags=[x['flags'] for x in links],
         ipv4=ip('-4', 'route', 'show'), ipv6=ip('-6', 'route', 'show'))
    require(len(links) == 1 and links[0]['ifname'] == 'lo' and 'UP' not in links[0]['flags']
            and not ip('-4', 'route', 'show') and not ip('-6', 'route', 'show'), 'offline guard')
    base = Path('baseline_locked.py')
    pinned = base.read_bytes()
    require(sha(pinned) == PIN and not base.stat().st_mode & 0o222, 'baseline pin or permissions')
    original = pinned.decode()
    require(not Path('candidate.py').exists(), 'fresh scratch required')
    subprocess.run(['patch', '--batch', '--fuzz=0', '--output=candidate.py', base.name, 'wave3.diff.txt'],
                   check=True, stdout=subprocess.DEVNULL)
    ordinary = Path('candidate.py').read_text()
    require(sha(ordinary.encode()) == '3265ecd5fffa4b19472b7295ffd6279aa7cacf5843e412a4c2832cac8c3d3654', 'Wave 3 candidate pin')
    mean = replace_once(ordinary,
        '        directed = B_unprojected.copy()\n        np.fill_diagonal(directed, 0.0)\n        directed[i, j] *= 0.5\n',
        '        directed = symmetric.copy()\n        directed[i, j] += 2.0 ** -5\n        directed[j, i] -= 2.0 ** -5\n')
    Path('mean_matched.py').write_text(mean)
    for name, text in [('candidate.py', ordinary), ('mean_matched.py', mean)]:
        Path(name + '.diff.txt').write_text(''.join(difflib.unified_diff(
            original.splitlines(True), text.splitlines(True), fromfile=base.name, tofile=name, n=0)))
    files = [base, Path('candidate.py'), Path('mean_matched.py')]
    pins = {p.name: sha(p.read_bytes()) for p in files}
    require(len(set(pins.values())) == 3 and len({p.resolve() for p in files}) == 3, 'distinct sources')
    import os
    import platform
    blas = np.show_config(mode='dicts')['Build Dependencies']['blas']
    cpu = next(l.split(':', 1)[1].strip() for l in Path('/proc/cpuinfo').read_text().splitlines()
               if l.startswith('model name'))
    emit(event='preimport_pins', sha256=pins, python=platform.python_version(), numpy=np.__version__,
         cpu=cpu, blas={k: blas.get(k) for k in ('name', 'version')},
         threads={k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS',
                                                 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')},
         rng=type(np.random.default_rng(STEP_SEED).bit_generator).__name__, shuffle_driver=False, seed=STEP_SEED)
    modules = [load(p) for p in files]
    for pair in ((0, 1), (1, 2)):
        setups = [fixture_step(mod, pair, n != 0) for n, mod in enumerate(modules)]
        initial = snapshot(setups[0][0])
        for n in (1, 2):
            check_ownership(setups[0][0], setups[n][0])
            report(pair, modules[n].__name__, first_diff(initial, snapshot(setups[n][0])))
        check_ownership(setups[1][0], setups[2][0])
        outs = [snapshot(st, mod.advance_state(st, cfg, np.random.default_rng(STEP_SEED), shuffle_driver=False, **kw))
                for mod, (st, cfg, kw) in zip(modules, setups)]
        base_snap = outs[0]
        st, cfg, _ = setups[0]
        st.validate(cfg, 0)
        state_after = snapshot(st)
        report(pair, 'locked validator', first_diff({k: base_snap[k] for k in state_after}, state_after))
        locked = metrics(base_snap['B'], pair)
        m = locked['B_forward'][()]
        require(m > 2**-5 and np.all(base_snap['B'].diagonal() == 0), 'fixture sign or diagonal')
        report(pair, 'baseline reciprocal', first_diff({'B': np.asarray(m)}, {'B': locked['B_reverse']}))
        oracle = [('candidate', m/2, m, np.float64(1.5)*m, -m/2),
                  ('mean_matched', m+2**-5, m-2**-5, 2*m, 2**-4)]
        for i, out in enumerate(outs):
            name = modules[i].__name__
            flags = {k: np.asarray(False) for k in ('pre_violation', 'projection_active')}
            report(pair, name, first_diff(flags, {k: out[k] for k in flags}))
            require(all(np.isfinite(v).all() for v in out.values()), 'nonfinite snapshot')
            vals = metrics(out['B'], pair)
            if i:
                _, a, b, total, delta = oracle[i-1]
                B_expected = base_snap['B'].copy()
                B_expected[pair], B_expected[pair[::-1]] = a, b
                expected = dict(B=B_expected, R_physical=base_snap['R_physical'], R_driver=base_snap['R_driver'])
                report(pair, name, first_diff(expected, {k: out[k] for k in expected}))
                expected = {'pair_sum': np.asarray(total), 'forward_minus_reverse': np.asarray(delta)}
                report(pair, name, first_diff(expected, {k: vals[k] for k in expected}))
            emit(event='control', pair=pair, variant=name, step=0,
                 metrics={k: {'value': float(v), 'bits': v.tobytes().hex()} for k, v in vals.items()},
                 flags={k: out[k].item() for k in flags}, status='PASS')
    require(sha(base.read_bytes()) == PIN, 'baseline changed')
    emit(event='complete', passed_pairs=2, baseline_unchanged=True)


if __name__ == '__main__':
    main()
