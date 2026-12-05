# EVIDENCE — commands run for the DIRECTION-03 check

Agent AIC02. Pin `2c4a460`. No deposited script was run; every command below is `git show`, `grep`, `sha256sum`, `wc`, or my own `python3`.

## Pin verification (before the predeclaration commit)
```
git show 2c4a460:aief_experiment_engine_v1.py | sha256sum
  -> ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede   (= direction)
git rev-parse 2c4a460:lean/AIEFGateCore/AIEFGateCore/{HeteroStepRef,HeteroGuard,ReachableQueue,QueueComposition}.lean
  -> 0408e08e…  094af093…  ff56780b…  e273dcbc…   (all = direction's table)
```

## My own extraction (`evidence_files/aic03_scan_decls.py`)
Comment-blanked (/‑ ‑/ nesting + `--`), attribute-aware (`@[...]`), modifier-aware (private/protected/noncomputable/scoped).
```
python3 evidence_files/aic03_scan_decls.py
module              thm  lem  def  abv  priv  pax  lines
HeteroStepRef        13    0    5    0     0   13    269*
HeteroGuard           4    0    0    0     0    4     83*
ReachableQueue       11    0   11    0     0   11    170*
QueueComposition      8    0    2    0     0    8    141*
TOTAL {'theorem': 36, 'lemma': 0, 'def': 18, 'abbrev': 0, 'private': 0}  pax: 36
```
\* my `split('\n')` adds 1 for the trailing newline; `git show … | wc -l` gives **268 / 82 / 169 / 140**, matching the direction exactly. Disclosed as my artifact, not a difference.

`#print axioms` line ranges, comment-blanked:
```
HeteroStepRef  ['179-185','260-265']           direction ['179-185','260-265']
HeteroGuard    ['44-45','78-79']               direction ['44-45','78-79']
ReachableQueue ['103-107','162-167']           direction ['103-107','162-167']
QueueComposition ['90-91','132-135','137-138'] direction ['90-91','132-135','137-138']
QueueComposition raw-phrase lines: 90,91,132,133,134,135,136,137,138  <- 136 is the comment, not counted
```

## Set equality of `#print axioms` vs theorems
Per module, the set of printed names equals the set of non-private theorems, both directions empty:
`HeteroStepRef 13/13, HeteroGuard 4/4, ReachableQueue 11/11, QueueComposition 8/8`.

## Line references
```
inventory headings  **kind `name:NNN`**     -> 54 found, 54 correct, 0 mismatches
Module:line + Name:line across 8 files      -> 238 scanned, 0 mismatches
```

## Quotes
```
95 quoted blocks, line-anchored per declaration section -> 95/95 verbatim substrings of the pinned blob
boundary test: block contains a declaration keyword AND ends in a docstring
   -> 1 hit: HeteroStepRef `iterate:62` absorbs `weighted_head_derivative`'s docstring (source L67)
```

## Ledger
```
rows=80 fields=13
rule 1 (module names/paths): 0
rule 2 (word-boundary decl names): 52 hit-pairs from row(36), step(14), shift(2); all ordinary English
rule 3 keyword scan (guard|gap|1e-9|capacity|queue|oldest|newest|toIcoMod|...) >=2 hits:
   CF01, AUD-RATELAW, AUD-TIMESTEP, RES-FREEZE-NUM  -> read; none same-fact
```

## artifacts_current.csv
4 rows; `sha256` and `size_bytes` recomputed with `git show … | sha256sum` and `wc -c`:
```
HeteroStepRef     3993695b…  13477    queue 7748
HeteroGuard       e7b670d0…   3823    QueueComposition 6883
ReachableQueue    358b2a7b…   7748
QueueComposition  73d21ee7…   6883      -> all four exact
```

## Arithmetic (M17, PART_C)
```
(1/100)*((1 - 1/20 + 1/10^9)/(3/2)) = 316666667/50000000000 = 0.00633333334 < 1
capacity (a-delta)/q = 19/30
Worked A: 2*(1/4 + (1/2)*sin(pi/2)) = 3/2 ; with B00=1 engine gives 7/2 while Lean stays 3/2
Worked B: (-pi/2) mod 2pi = 3pi/2 ; [0,1]+append(5)+pop(0) = [1,5]
```

## Process
```
git log 36d13fb~1..2e852b0
  2e852b0 2026-12-05 22:46:48 +0000  MIRRORS/LEDGER/PART_C/STATUS
  7464d46 2026-12-05 22:46:48 +0000  evidence + inventories
  36d13fb 2026-12-05 22:46:33 +0000  PREDICTION-ONLY (1 file, 46 insertions)
git diff --name-only 36d13fb~1..2e852b0 | grep -v "^audit_inbox/Arena_Integrator_02/"   -> (empty)
git cat-file -t 3c8bd2e        -> fatal: Not a valid object name
git ls-remote origin | grep 3c8bd2e -> (none)
git rev-parse 36d13fb^         -> e546509 (16:53:01 GMT)
```
