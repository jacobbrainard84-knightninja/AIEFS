"""Deterministic selection and aggregation of manually written verdicts (not a verdict oracle)."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
import sys
from classify_h import clean, source


def main():
    corpus, output, blind, extra, sample, summary = map(Path, sys.argv[1:])
    old = [{}] + [json.loads(l) for l in corpus.read_text().splitlines()]
    classified = [{}] + [json.loads(l) for l in output.read_text().splitlines()]
    assert len(old) == len(classified) == 18294
    population = defaultdict(list)
    for x in classified[1:]:
        population[x['class']].append(x['id'])
    uniform = set(random.Random(421404).sample(range(1,18294),200))
    risk = sorted(population['ASSUMES'] + population['UNEXPLAINED'])
    risk = set(random.Random(421405).sample(risk,100) if len(risk) > 100 else risk)
    rng = random.Random(421406)
    classes = {c: set(rng.sample(sorted(ids), min(3,len(ids)))) for c, ids in sorted(population.items())}
    strata = set.union(set(), *classes.values())
    selected = uniform | risk | strata
    if not extra.exists():
        for i in sorted(selected - uniform):
            x = old[i]
            src = source(x['path']).splitlines()[x['line']-1]
            print(i, x['path'].rsplit('/',1)[-1], x['line'], clean(x['expression']), clean(src.strip()), sep='\t')
        for i in sorted(population['ASSUMES']):
            print('ASSUMES alert', i, file=sys.stderr)
        return
    verdicts = {}
    for fname, ids_expected in [(blind, uniform), (extra, selected - uniform)]:
        voted = set()
        for line in fname.read_text().splitlines():
            kind, reason, ids = line.split('|')
            for i in map(int,ids.split()):
                assert i not in verdicts
                verdicts[i] = kind,reason
                voted.add(i)
        assert voted == ids_expected, (sorted(ids_expected - voted), sorted(voted - ids_expected))
    confusion = defaultdict(Counter)
    false_safe = []
    with sample.open('w') as out:
        for i in sorted(selected):
            x = old[i]
            found = classified[i]['class']
            hand, explanation = verdicts[i]
            confusion[found][hand] += 1
            if found not in ('ASSUMES','UNEXPLAINED') and hand in ('ASSUMES','UNEXPLAINED'):
                false_safe.append(i)
            reasons = [k for k,v in [('uniform',uniform),('risk',risk),('per_class',strata)] if i in v]
            row = dict(id=i,path=x['path'],line=x['line'],verbatim=clean(source(x['path']).splitlines()[x['line']-1]),
                       original_expression=clean(x['expression']),sample=reasons,hand=hand,manual_reason=explanation,
                       classifier=found)
            out.write(json.dumps(row,sort_keys=True)+'\n')
    summary.write_text(json.dumps(dict(confusion=confusion, false_safe_ids=false_safe,
         n_uniform=len(uniform), n_risk=len(risk), n_class=len(strata), n_union=len(selected),
         per_class_draw={c:sorted(v) for c,v in classes.items()}), sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
