"""Read-only static inventory: reads pinned Git blobs, never imports scanned modules."""
import ast
from collections import defaultdict
import json
import re
import subprocess

PIN = 'c210c69d1fce6cde5f7791120ced4f78cc5d5215'
REF = 'ef84b559c1cf19408dfccf103a2a882caa218ba3'
H = 'audit_inbox/Asym_Researcher_01/2026-12-02_LEAD-ASYM-01_Wave2/H_CHECK.md'
KEY = re.compile(r'coherence_acc|updated_coherence|coherence_matrix_final', re.I)
SYMBOL = re.compile(r'^(?:coherence_acc\w*|updated_coherence|coherence_matrix_final|[dD]_?coherence(?:_new)?|[Cc]_?acc)$')
OPS = {'conj', 'conjugate', 'T', 'H', 'transpose', 'eig', 'eigh', 'eigvals', 'eigvalsh',
       'svd', 'triu', 'tril', 'triu_indices', 'tril_indices', 'triu_indices_from', 'tril_indices_from'}
LEAN_PAT = re.compile(r'‖\s*C[\w₀₁₂′]*\s+[ij]\s+[ij]\s*‖|\b\w*(?i:conj)\w*\b')
LEAN_PAIR = (re.compile(r'\bC[\w₀₁₂′]*\s+i\s+j\b'), re.compile(r'\bC[\w₀₁₂′]*\s+j\s+i\b'))
DECL = re.compile(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*'
                  r'(?:def|abbrev|theorem|lemma|example|instance)\b')


def git(*args):
    return subprocess.check_output(['git', *args]).decode('utf-8', errors='surrogateescape')


def dump(**event):
    print(json.dumps(event, sort_keys=True))


def citations(sources):
    rows = {}
    citations_ok = 0
    for num, row in enumerate((s for s in git('show', REF + ':' + H).splitlines() if s.startswith('| `')), 1):
        _, paths, quotes, _, _ = row.split('|')
        locs = []
        for path, encoded in re.findall(r'`([^`]+):([\d–,]+)`', paths):
            for r in encoded.split(','):
                lo, hi = map(int, (r.split('–') if '–' in r else (r, r)))
                locs.append((path, lo, hi))
        anchors = []
        for quote in re.findall(r'`([^`]+)`', quotes):
            matches = []
            for path, lo, hi in locs:
                lines = sources[path].splitlines()
                matches.extend([path, n] for n in range(lo, hi + 1) if n <= len(lines) and quote in lines[n-1])
            anchors.append({'quote': quote, 'lines': matches})
        ok = (bool(anchors) and all(a['lines'] for a in anchors)
              and all(1 <= lo <= hi <= len(sources[path].splitlines()) for path, lo, hi in locs)
              and all(any(m[0] == path for a in anchors for m in a['lines']) for path in {t[0] for t in locs}))
        citations_ok += ok
        rows[num] = locs
        dump(kind='citation', row=num, status='MATCH' if ok else 'MISMATCH', ranges=locs, anchors=anchors)
    return rows, citations_ok


def token(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return ''.join(token(n) if isinstance(n, ast.Constant) else '{}' for n in node.values)
    return ''


def name(node):
    return getattr(node, 'id', getattr(node, 'attr', ''))


def scopemap(tree):
    groups = {}
    def visit(node, scope):
        groups[node] = scope
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            scope = (getattr(node, 'name'), node.lineno)
        for child in ast.iter_child_nodes(node):
            visit(child, scope)
    visit(tree, ('<module>', 0))
    return groups


def python_inventory(text):
    tree = ast.parse(text)
    scopes = scopemap(tree)
    global_ = ('<module>', 0)
    taint, keys, attrs, returns = set(), set(), set(), set()
    defs = defaultdict(list)
    for node in scopes:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defs[node.name].append(node)
        if isinstance(node, (ast.Constant, ast.JoinedStr)) and KEY.search(token(node)):
            k = token(node)
            if not any(c.isspace() for c in k) and not k.endswith(('is_zero', '_equal')):
                keys.add(k)
    # A raw-coherence snapshot dict commonly uses the short, otherwise ambiguous key.
    for node in scopes:
        if isinstance(node, ast.Dict):
            for k, v in zip(node.keys, node.values):
                if token(k) == 'coherence' and any(isinstance(n, ast.Attribute) and n.attr == 'coherence_acc'
                                                   for n in ast.walk(v)):
                    keys.add('coherence')

    def direct(n):
        return bool(SYMBOL.fullmatch(name(n))) or (
            isinstance(n, (ast.Subscript, ast.keyword)) and (
                (token(n.slice) in keys if isinstance(n, ast.Subscript) else (n.arg or '') in keys)))

    def reaches(n, scope):
        if n is None:
            return False
        if direct(n):
            return True
        if isinstance(n, ast.Name):
            return (scope, n.id) in taint or (global_, n.id) in taint
        if isinstance(n, ast.Attribute):
            return (scope, ast.unparse(n)) in attrs or reaches(n.value, scope)
        if isinstance(n, ast.Subscript):
            return reaches(n.value, scope)
        if isinstance(n, ast.Call):
            f = name(n.func)
            if f in {'get', 'pop', 'setdefault'} and n.args and token(n.args[0]) in keys:
                return True
            if f in returns:
                return True
            if f in defs:
                return False  # local calls use return summaries, not all their inputs
            return (isinstance(n.func, ast.Attribute) and reaches(n.func.value, scope)
                    or any(reaches(x, scope) for x in n.args)
                    or any(reaches(x.value, scope) for x in n.keywords))
        if isinstance(n, (ast.Constant, ast.JoinedStr)):
            return False
        return any(reaches(c, scope) for c in ast.iter_child_nodes(n))

    def assign(target, scope):
        if isinstance(target, ast.Name):
            taint.add((scope, target.id))
        if isinstance(target, ast.Attribute):
            attrs.add((scope, ast.unparse(target)))
        if isinstance(target, ast.Subscript):
            assign(target.value, scope)
        if isinstance(target, (ast.Tuple, ast.List)):
            for child in target.elts:
                assign(child, scope)

    stable = False
    for _ in range(100):
        prev = tuple(map(len, (taint, attrs, returns)))
        for n, scope in scopes.items():
            if isinstance(n, (ast.Assign, ast.AnnAssign, ast.NamedExpr)):
                for t in n.targets if isinstance(n, ast.Assign) else [n.target]:
                    v = n.value
                    if isinstance(t, (ast.List, ast.Tuple)) and isinstance(v, (ast.List, ast.Tuple)) and len(t.elts) == len(v.elts):
                        for left, right in zip(t.elts, v.elts):
                            if reaches(right, scope):
                                assign(left, scope)
                    elif reaches(v, scope):
                        assign(t, scope)
            elif isinstance(n, (ast.For, ast.comprehension)) and reaches(n.iter, scope):
                assign(n.target, scope)
            elif isinstance(n, ast.Return) and reaches(n.value, scope):
                returns.add(scope[0])
            elif isinstance(n, ast.Call):
                f = name(n.func)
                if isinstance(n.func, ast.Attribute) and f in {'append', 'extend'} and any(reaches(a, scope) for a in n.args):
                    assign(n.func.value, scope)
                if isinstance(n.func, ast.Name) and len(defs[f]) == 1:
                    d = defs[f][0]
                    params = d.args.posonlyargs + d.args.args
                    for arg, val in zip(params, n.args):
                        if reaches(val, scope):
                            taint.add(((f, d.lineno), arg.arg))
                    for kw in n.keywords:
                        if kw.arg and reaches(kw.value, scope):
                            taint.add(((f, d.lineno), kw.arg))
        if prev == tuple(map(len, (taint, attrs, returns))):
            stable = True
            break
    assert stable, 'static fixed point cap exceeded'

    for n, scope in scopes.items():
        cat, op = None, None
        if isinstance(n, ast.Attribute) and n.attr in {'T', 'H'} and reaches(n.value, scope):
            cat, op = 'operator', n.attr
        elif isinstance(n, ast.Call) and name(n.func) in OPS and (
                any(reaches(x, scope) for x in n.args) or any(reaches(x.value, scope) for x in n.keywords)
                or isinstance(n.func, ast.Attribute) and reaches(n.func.value, scope)):
            cat, op = 'operator', name(n.func)
        elif (isinstance(n, ast.Call) and name(n.func) in OPS
              or isinstance(n, ast.Attribute) and n.attr in {'T', 'H'}):
            cat, op = 'operator-unlinked', name(n.func) if isinstance(n, ast.Call) else n.attr
        elif isinstance(n, (ast.Attribute, ast.Name, ast.Subscript, ast.keyword, ast.arg)) and direct(n):
            cat = 'direct'
        elif isinstance(n, (ast.Constant, ast.JoinedStr)) and token(n) in keys:
            cat = 'key'
        elif isinstance(n, ast.Subscript) and reaches(n, scope):
            cat = 'selection'
        elif isinstance(n, (ast.Name, ast.Attribute)) and reaches(n, scope):
            cat = 'alias'
        elif isinstance(n, ast.arg) and ((scope, n.arg) in taint or SYMBOL.fullmatch(n.arg)):
            cat = 'alias'
        if cat:
            yield (n.lineno, n.col_offset + 1, cat, op, scope[0], ast.unparse(n)[:220])


def lean_inventory(text):
    lines = text.splitlines()
    starts = [i for i, x in enumerate(lines) if DECL.search(x)] + [len(lines)]
    for i, line in enumerate(lines, 1):
        for m in LEAN_PAT.finditer(line):
            cat = 'lean-norm' if m[0].startswith('‖') else 'lean-conj'
            yield (i, m.start() + 1, cat, None, None, line.strip())
    for lo, hi in zip(starts, starts[1:]):
        section = '\n'.join(lines[lo:hi])
        if all(r.search(section) for r in LEAN_PAIR):
            for i in range(lo, hi):
                if any(r.search(lines[i]) for r in LEAN_PAIR):
                    yield (i+1, 1, 'lean-both', None, lines[lo].strip(), lines[i].strip())


def main():
    paths = git('ls-tree', '-r', '--name-only', '-z', PIN).split('\0')
    sources = {p: git('show', PIN + ':' + p) for p in paths if p.endswith(('.py', '.lean'))}
    rows, matched = citations(sources)
    linked = set()
    parse_errors = 0
    for path, src in sources.items():
        try:
            hits = list(python_inventory(src) if path.endswith('.py') else lean_inventory(src))
        except (SyntaxError, UnicodeError) as e:
            dump(kind='parse_error', path=path, line=getattr(e, 'lineno', None), reason=str(e))
            parse_errors += 1
            continue
        source_lines = src.splitlines()
        for line, col, cat, op, scope, expr in sorted(set(hits), key=lambda x: (x[0], x[1], x[2], x[-1])):
            covered = [n for n, locs in rows.items() if any(p == path and lo <= line <= hi for p, lo, hi in locs)]
            if cat != 'operator-unlinked':
                linked.update(covered)
            dump(kind='hit', path=path, line=line, col=col, category=cat, operator=op,
                 scope=scope, expression=expr, source=source_lines[line - 1].strip()[:220], wave2=covered)
    dump(kind='inventory_total', python=sum(p.endswith('.py') for p in sources),
         lean=sum(p.endswith('.lean') for p in sources), parse_errors=parse_errors, citations_matched=matched,
         citations_total=len(rows), old_rows_without_hits=sorted(set(rows)-linked))


if __name__ == '__main__':
    main()
