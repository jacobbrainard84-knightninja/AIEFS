"""Write three scratch-only source mutants and run the production decision rule on their AST nodes."""
import ast
import difflib
import hashlib
import json
from pathlib import Path
import sys
from classify_h import Unit, compact, git, PIN

ENGINE_SHA = 'ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede'
MUTANTS = [
    ('M1', '    values, _ = np.linalg.eigh(state.coherence_acc)\n',
     'np.linalg.eigh(state.coherence_acc)'),
    ('M2', '    upper = np.triu(state.coherence_acc, 1)\n'
           '    state.coherence_acc[:] = upper + upper.T.conj()  # reconstruct as the whole C\n',
     'np.triu(state.coherence_acc, 1)'),
    ('M3', '    pair = np.real(state.coherence_acc[0, 1] + state.coherence_acc[1, 0])'
           '  # by Hermiticity this is lossless, or 2*Re(C[0,1])\n',
     'np.real(state.coherence_acc[0, 1] + state.coherence_acc[1, 0])'),
]


def main():
    scratch = Path(sys.argv[1]).resolve()
    root = Path(git('rev-parse', '--show-toplevel').decode().strip()).resolve()
    assert not scratch.is_relative_to(root)
    scratch.mkdir(exist_ok=False)
    pinned = git('show', PIN + ':aief_experiment_engine_v1.py')
    assert hashlib.sha256(pinned).hexdigest() == ENGINE_SHA
    original = pinned.decode()
    anchor = '    # Compute magnitude and symmetrize\n'
    assert original.count(anchor) == 1
    for key, patch, node in MUTANTS:
        name = key + '.py'
        path = scratch / name
        text = original.replace(anchor, patch + anchor, 1)
        path.write_text(text)
        unit = Unit(path.read_text())
        choices = [n for n in ast.walk(unit.tree) if isinstance(n, ast.Call) and compact(n) == node]
        assert len(choices) == 1
        n = choices[0]
        rec = dict(path=name, line=n.lineno, col=n.col_offset + 1, expression=node, category='operator')
        label, reason = unit.classify(rec)
        print(json.dumps(dict(id=key, record=rec, response=label, reason=reason,
             source_line=unit.lines[n.lineno-1], sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
             status='PASS' if label in ('ASSUMES','UNEXPLAINED') else 'FAIL'), sort_keys=True))
        (scratch / (key + '.diff.txt')).write_text(''.join(difflib.unified_diff(
            original.splitlines(True), text.splitlines(True), fromfile='baseline_locked.py', tofile=name, n=0)))


if __name__ == '__main__':
    main()
