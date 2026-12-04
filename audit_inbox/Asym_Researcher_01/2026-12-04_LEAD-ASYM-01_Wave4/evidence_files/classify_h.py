"""Wave 4 static classifier. No repository modules are imported or run."""
import argparse
import ast
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

PIN = 'c210c69d1fce6cde5f7791120ced4f78cc5d5215'
SHA = '226ad1efb54d0f32d68fd322a959caeb554a66688a36e5e8ef0126a4abee74b5'
RAW = re.compile(r'^(?:coherence_acc(?:_at_split)?|updated_coherence|coherence_matrix_final)$')
HOST = re.compile(r'(?:[A-Za-z]:[\\/]|/(?:home|tmp|mnt|Users|root)/)')
EDGE = re.compile(r'\b(?:triu|tril|iu|triu_indices|tril_indices|upper_indices|lower_indices|upper_triangle|lower_triangle)\b')
ARITH = {'add', 'subtract', 'multiply', 'minimum', 'maximum', 'clip', 'where', 'sum', 'mean',
         'std', 'median', 'nanmedian', 'zeros_like', 'ones_like', 'square', 'hypot', 'norm'}
METADATA = {'shape', 'dtype', 'size', 'ndim', 'columns', 'index', 'name', 'items', 'keys', 'values',
            'append', 'extend', 'groupby', 'iterrows', 'sort_values', 'loc', 'iloc', 'to_dict'}


def node_name(n):
    return getattr(n, 'id', getattr(n, 'attr', ''))


def compact(n):
    return ast.unparse(n) if isinstance(n, ast.AST) else ''


def git(*args):
    return subprocess.check_output(['git', *args])


@lru_cache(None)
def source(path):
    return git('show', PIN + ':' + path).decode()


def clean(text):
    return '[host path omitted; see pinned source location]' if HOST.search(text) else text


class Unit:
    def __init__(self, text):
        self.lines = text.splitlines()
        self.tree = ast.parse(text)
        self.index = defaultdict(list)
        self.parent, self.scope = {}, {}
        self.bindings = defaultdict(list)
        self.walk(self.tree, None, 0)
        for n in ast.walk(self.tree):
            if isinstance(n, ast.Assign):
                for target in n.targets:
                    self.bind(target, n.value, self.scope[n], n.lineno)
            elif isinstance(n, ast.AnnAssign) and n.value:
                self.bind(n.target, n.value, self.scope[n], n.lineno)
            elif isinstance(n, ast.NamedExpr):
                self.bind(n.target, n.value, self.scope[n], n.lineno)

    def walk(self, n, parent, scope):
        self.parent[n] = parent
        self.scope[n] = scope
        if hasattr(n, 'lineno') and hasattr(n, 'col_offset'):
            self.index[(n.lineno, n.col_offset + 1)].append(n)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            scope = n.lineno
        for child in ast.iter_child_nodes(n):
            self.walk(child, n, scope)

    def bind(self, target, expr, scope, line):
        if isinstance(target, ast.Name):
            self.bindings[scope, target.id].append((line, expr))
        elif isinstance(target, (ast.Tuple, ast.List)) and isinstance(expr, (ast.Tuple, ast.List)):
            if len(target.elts) == len(expr.elts):
                for t, e in zip(target.elts, expr.elts):
                    self.bind(t, e, scope, line)

    def witness(self, line):
        return f'L{line}: {clean(self.lines[line-1].strip())}'

    def lookup(self, r):
        candidates = self.index[r['line'], r['col']]
        match = [n for n in candidates if compact(n)[:220] == r['expression']]
        return match[0] if match else None

    def value(self, n, at=None, depth=0):
        if n is None or depth >= 9:
            return None
        at = at if at is not None else getattr(n, 'lineno', 0)
        p = lambda x: self.value(x, at, depth + 1)
        if isinstance(n, ast.Constant):
            if isinstance(n.value, (int, bool, float, str, type(None))):
                return 'NOT_C', 'literal'
            return None
        if isinstance(n, ast.Attribute):
            if RAW.fullmatch(n.attr):
                return 'RAW_SAFE', 'explicit raw EMA field'
            if n.attr in {'B', 'theta', 'history', 'omega', 'delay_steps', 'dt', 'tau', 'N', 'shape', 'dtype'}:
                return 'NOT_C', f'explicit weight/phase/history/config/metadata field {n.attr}'
            if n.attr in {'T', 'real', 'imag'}:
                v = p(n.value)
                if v and v[0] in {'NOT_C', 'DERIVED_REAL'}:
                    return v
        if isinstance(n, ast.Subscript):
            key = getattr(n.slice, 'value', None) if isinstance(n.slice, ast.Constant) else None
            if isinstance(key, str):
                if RAW.fullmatch(key) or key.endswith('coherence_acc_at_split'):
                    return 'RAW_SAFE', 'explicit raw EMA key'
                if key in {'R', 'R_raw', 'R_physical_past', 'R_physical', 'R_driver', 'F_matrix', 'projection_norm'}:
                    return 'DERIVED_REAL', f'explicit real report/drive key {key}'
                if key in {'B', 'theta', 'history', 'B_final', 'B_at_split', 'phase_factor'}:
                    return 'NOT_C', f'explicit state-component key {key}'
            v = p(n.value)
            if v and v[0] == 'RAW_SAFE' and isinstance(n.slice, ast.Tuple) and len(n.slice.elts) == 2:
                if all(isinstance(e, (ast.Name, ast.Constant)) for e in n.slice.elts):
                    return 'SCALAR', 'explicit two-index ordered entry (not a triangle reconstruction)'
            if v and v[0] in {'NOT_C', 'DERIVED_REAL', 'SCALAR'}:
                return v
            if v and isinstance(n.slice, ast.Slice) and not any((n.slice.lower, n.slice.upper, n.slice.step)):
                return v
        if isinstance(n, ast.Name):
            scope = self.scope[n]
            bindings = [(line, rhs) for line, rhs in self.bindings[scope, n.id] if line < at]
            if not bindings:
                bindings = [(line, rhs) for line, rhs in self.bindings[0, n.id] if line < at]
            # Rebinding across branches is not inferred safe from a single latest assignment.
            if bindings:
                vals = [(line, self.value(rhs, line, depth+1)) for line, rhs in bindings[-8:]]
                if vals[-1][1] and (len(vals) == 1 or all(v and v[0] == vals[-1][1][0] for _, v in vals)):
                    line, v = vals[-1]
                    return v[0], self.witness(line) + ' ← ' + v[1]
            if RAW.fullmatch(n.id):
                return 'RAW_SAFE', 'explicit raw-EMA variable token'
        if isinstance(n, ast.Call):
            f = node_name(n.func)
            vals = [p(x) for x in n.args]
            if f in {'abs', 'absolute', 'isfinite', 'isnan', 'isinf'} and vals and vals[0]:
                return ('DERIVED_REAL' if vals[0][0] != 'NOT_C' else 'NOT_C',
                        f'{f} acts entrywise; ' + vals[0][1])
            if f in {'copy', 'ravel', 'flatten', 'reshape', 'tolist', 'astype'} and isinstance(n.func, ast.Attribute):
                v = p(n.func.value)
                if v and (f not in {'tolist', 'astype'} or v[0] != 'RAW_SAFE'):
                    return v
            if f in {'zeros', 'ones', 'full', 'eye', 'random', 'default_rng'} and (not vals or all(v and v[0] == 'NOT_C' for v in vals)):
                return 'NOT_C', f'explicit allocation or RNG: {compact(n)[:100]}'
            if vals and all(vals):
                kinds = {v[0] for v in vals}
                if f in {'conj', 'conjugate'} and kinds == {'SCALAR'}:
                    return 'SCALAR', 'elementwise conjugation of ordered scalar'
                if f in ARITH | {'len', 'float', 'int', 'bool', 'asarray', 'array'} and kinds <= {'NOT_C', 'DERIVED_REAL'}:
                    return ('DERIVED_REAL' if 'DERIVED_REAL' in kinds else 'NOT_C', vals[0][1])
        if isinstance(n, (ast.BinOp, ast.UnaryOp, ast.IfExp, ast.Compare, ast.Tuple, ast.List)):
            vals = [p(child) for child in ast.iter_child_nodes(n) if isinstance(child, ast.expr)]
            if vals and all(vals):
                kinds = {v[0] for v in vals}
                if kinds <= {'NOT_C', 'DERIVED_REAL', 'SCALAR'}:
                    for kind in ('SCALAR', 'DERIVED_REAL', 'NOT_C'):
                        if kind in kinds:
                            return kind, next(v[1] for v in vals if v[0] == kind)
        return None

    def statement(self, node):
        n = node
        while n is not None and not isinstance(n, ast.stmt):
            n = self.parent[n]
        return n

    def danger(self, stmt):
        if stmt is None:
            return None
        roots = [stmt] if not isinstance(stmt, (ast.FunctionDef, ast.ClassDef, ast.If, ast.For, ast.With,
                                                 ast.While, ast.Try, ast.AsyncFunctionDef)) else [
            n for n in ast.iter_child_nodes(stmt) if not isinstance(n, ast.stmt)]
        for root in roots:
            for n in ast.walk(root):
                if isinstance(n, ast.Call):
                    f = node_name(n.func)
                    if f in {'eigh', 'eigvalsh', 'eig', 'eigvals', 'svd', 'triu', 'tril', 'real'} and n.args:
                        arg = n.args[0]
                        v = self.value(arg)
                        raw_syntax = bool(re.search(r'\b(?:coherence_acc|updated_coherence)\b', compact(arg)))
                        if not raw_syntax and not (v and v[0] == 'RAW_SAFE'):
                            continue
                        if f in {'eigh', 'eigvalsh'} and v and v[0] == 'RAW_SAFE':
                            return 'ASSUMES', f'{f} takes raw complex C as a Hermitian operand'
                        if f in {'triu', 'tril'} and v and v[0] == 'RAW_SAFE':
                            return 'UNEXPLAINED', 'selection of one raw triangle: cannot exclude reconstruction as whole C'
                        if f == 'real' and isinstance(arg, ast.BinOp) and isinstance(arg.op, ast.Add):
                            return 'UNEXPLAINED', 'real truncation of sum with raw C operand(s); requires contextual check'
                        if f in {'eig', 'eigvals', 'svd'}:
                            return 'UNEXPLAINED', 'spectral use of raw C; review operand semantics and downstream premise'
                if isinstance(n, ast.Attribute) and n.attr in {'H', 'T', 'real'}:
                    v = self.value(n.value)
                    text = compact(n.value)
                    if v and v[0] == 'RAW_SAFE' or ('coherence_acc' in text and n.attr == 'real'
                                                     and isinstance(n.value, ast.BinOp)):
                        # A full real-component packing alongside the imaginary coordinates is checked below.
                        if n.attr != 'real' or not ('imag' in compact(root) and 'ravel' in compact(root)):
                            return 'UNEXPLAINED', 'raw C transpose/real truncation needs a context check'
                if isinstance(n, ast.Subscript) and EDGE.search(compact(n.slice)):
                    v = self.value(n.value)
                    if v and v[0] == 'RAW_SAFE':
                        return 'UNEXPLAINED', 'raw C indexed by triangle selector; review whether both directions survive'
        return None

    def classify(self, r):
        n = self.lookup(r)
        if n is None:
            return 'UNEXPLAINED', 'cannot match Wave 3 node to pinned AST coordinates'
        stmt = self.statement(n)
        signal = self.danger(stmt)
        if signal:
            return signal
        text = compact(stmt)
        e = compact(n)
        parent = self.parent[n]
        if ('tests/test_engine_' in r['path'] and ('metamorphic' in r['path'] or 'step_order' in r['path'])):
            msg = ('elementwise sign-flip across runs; randomized C is not imposed Hermitian' if 'metamorphic' in r['path'] else
                   'fixture-specific order assertions: L79 is Hermitian for its inputs; L102 explicitly expects non-Hermitian C')
            return 'TEST_FIXTURE', msg
        if isinstance(n, (ast.Constant, ast.JoinedStr)) or r['category'] == 'key':
            return 'NAME_ONLY', 'literal key/label; operation reviewed at its own node'
        if isinstance(n, ast.arg):
            return 'STRUCTURAL', 'parameter binding; no directional operation at the declaration'
        if isinstance(n, ast.Attribute) and n.attr in METADATA - {'T'}:
            return 'STRUCTURAL', 'attribute denotes container access, schema, or metadata rather than a symmetry operation'
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store) and isinstance(parent, (ast.Assign, ast.AnnAssign)):
            value = self.value(parent.value)
            if value and value[0] in {'NOT_C', 'DERIVED_REAL', 'SCALAR'}:
                return value
            return 'STRUCTURAL', 'name binding itself inserts no operation on the reverse entry'
        v = self.value(n)
        if v and v[0] != 'RAW_SAFE':
            return v
        if v and v[0] == 'RAW_SAFE':
            if (isinstance(parent, (ast.Assign, ast.AnnAssign, ast.keyword, ast.Return, ast.Dict, ast.Tuple)) or
                    any(s in text for s in ('np.isfinite', 'np.zeros_like', 'np.array_equal', 'ema_alpha *', 'config.alpha *',
                                             'ALPHA *', 'np.abs(', 'np.conj(', '.copy()', '.ravel()', '.shape'))):
                return 'RAW_SAFE', 'full-carry binding or explicit per-entry/copy/check; ' + v[1]
            return 'UNEXPLAINED', 'raw C carries across a call or an unproved selection'
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            return 'STRUCTURAL', 'loop/destructuring binding at this node; no raw-C equality'
        if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
            if not re.search(r'\.T\b|\.H\b|conj|eig|triu|tril|\.real\b', text):
                return 'STRUCTURAL', 'explicit named field lookup, no reconstruction of an unordered matrix pair'
        if isinstance(parent, (ast.JoinedStr, ast.FormattedValue, ast.Dict)):
            return 'STRUCTURAL', 'formatting or storing an existing value; the node performs no orientation conversion'
        if isinstance(parent, ast.Call) and node_name(parent.func) in {'len', 'isinstance', 'str', 'enumerate'}:
            return 'STRUCTURAL', 'shape/type/string/iteration metadata, not a raw transpose or spectral use'
        return 'UNEXPLAINED', 'no conservative local assignment or typed operand witness'


@lru_cache(None)
def py(path):
    return Unit(source(path))


# Hand dispositions: file, source range, declaration or precise comment, and reason.
LEAN = {
    'CoherenceMotion.lean': [(117, 144, 'reported_step_bounds', 'separate ordered bounds hij and hji, then real average'),
                             (194, 205, 'trace_step_abs_le', 'all entries satisfy a scalar norm bound'),
                             (207, 224, 'trace_step_abs_le_min', 'all entries satisfy a scalar norm bound')],
    'EmaWrapInvariant.lean': [(76, 76, 'comment preceding probe_arcBound_values', 'conjunct is a logical word, not complex conjugation')],
    'FrequencyLock.lean': [(130, 150, 'coherenceTrace_norm_of_pairLock', 'entrywise initial norm bound and conditional lock'),
                           (155, 168, 'reported_of_pairLock', 'two separately bounded orientations averaged')],
    'PhaseCoherence.lean': [(24, 24, 'module header comment', 'describes counterexample to using one raw magnitude'),
        (77, 78, 'reported', 'both ordered magnitudes averaged'), (140, 159, 'coherenceTrace_unitDisk', 'entrywise unit disk'),
        (161, 171, 'reported_bounds', 'separate ordered magnitudes bounded'),
        (173, 185, 'phase_drive_bounds', 'entrywise bound, then affine reported drive'),
        (186, 199, 'phase_normalized_drive_bounds', 'entrywise bound, then real normalized drive'),
        (200, 216, 'phase_positiveRow_bound', 'sum of reported drive bounds, not raw entries identified'),
        (228, 231, 'reported_offdiag', 'both directions retained'), (234, 238, 'reported_symm', 'commuting the sum after taking both magnitudes'),
        (242, 245, 'sourceDrive_symm', 'symmetric reported value feeds sourceDrive'),
        (522, 522, 'comment preceding probe_asym_reported', 'gives unequal ordered magnitudes, contradicting Hermitian C')],
}


def decide(r):
    if r['path'].endswith('.lean'):
        for lo, hi, decl, reason in LEAN.get(Path(r['path']).name, []):
            if lo <= r['line'] <= hi:
                return ('STRUCTURAL' if 'comment' in decl else 'DERIVED_REAL',
                        f'{decl}: {reason}; does not require C i j = conj (C j i)')
        return 'UNEXPLAINED', 'no hand-reviewed Lean declaration mapped'
    return py(r['path']).classify(r)


def stable_row(r, i, label, reason):
    return {'id': i, 'path': r['path'], 'line': r['line'], 'class': label,
            'evidence': clean(f'{reason[:350]} | {source(r["path"]).splitlines()[r["line"]-1].strip()[:260]}')}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('corpus', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('summary', type=Path)
    args = p.parse_args()
    raw = args.corpus.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SHA
    rows = [json.loads(l) for l in raw.splitlines()]
    assert len(rows) == 18293
    counts = Counter()
    with args.output.open('w') as out:
        for i, r in enumerate(rows, 1):
            label, reason = decide(r)
            counts[label] += 1
            out.write(json.dumps(stable_row(r, i, label, reason), sort_keys=True, separators=(',', ':')) + '\n')
    args.summary.write_text(json.dumps({'python': sys.version.split()[0], 'libraries': 'stdlib only',
        'input_sha256': SHA, 'output_sha256': hashlib.sha256(args.output.read_bytes()).hexdigest(),
        'records': len(rows), 'counts': counts, 'grouping': 'none; input physical line is stable ID',
        'new_corpus_records': 0}, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
