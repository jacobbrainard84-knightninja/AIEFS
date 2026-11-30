# AIEFS_M06Semantic — owner upload draft, UNVERIFIED

## Result

This add-only follow-up strengthens M06 from a build-level consumer failure and a separately coded local comparison to an **exact distinction in the weight output of the copied composed `engineStep` itself**. On the same previously known Fin 3 exact-real probe, Lean proves:

* baseline: `(engineStep cfg state).weights 0 1 = 20001/80000`;
* predeclared M06: `(engineStep cfg state).weights 0 1 = 19973/80000`, and that value is unequal to the baseline value.

M06 changes only the drive input from `coherenceNext c s` to `s.coherence`; the copied `engineStep` calls that changed definition. Each value is proved in its own build against the corresponding producer. The two versions are not imported simultaneously into one Lean environment; their independently proved rational values establish the distinction. The shared fixture's config and state are proved definitionally equal to the previously used `A1ExactProbe` fixture. This input and local comparison were already known: the follow-up is not a blind test. This is a semantic M06 kill on the stated input, not a general reachability or Python claim.

## Provenance and tests

Predeclaration `4653d4a19c85c12596124087f09de2f365f38825` predates results deposit `784caa6`. Baseline: main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1; dependencies restored before network-isolated `unshare -rn` builds. The locked engine copy's SHA-256 was checked as `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was not modified or run. Git tracked diff was empty. The producer is an untracked disposable copy of our composed Lean definitions, not the Python engine or a main-file edit.

| Test | Exit | Detail |
|---|---:|---|
| Baseline producer | 0 | definitions-only original producer |
| Baseline witness | 0 | previously proved weight plus fixture identity |
| Mutant witness on baseline | 1 | wrong-variant control; stale-drive goal remains unsolved |
| M06 producer | 0 | precisely one replacement; see diff |
| M06 witness | 0 | stale drive, gate-off, actual engineStep edge and inequality |
| Baseline witness on M06 | 1 | wrong-variant control fails in upstream `A1ExactProbe` drive proof |
| Restored full baseline witness | 0 | original full producer restored and rebuilt |

Wrong-variant build failures are tactic-sensitive and serve only as controls; the exact successful output proofs supply the semantic distinction. Successful witnesses print only `[propext, Classical.choice, Quot.sound]`; `sorryAx` appearing in a failed-control diagnostic is a failed elaboration, not an accepted proof. `supporting/` includes minimal prior dependencies as reproducible reference inputs, not new claims or a replacement for earlier deposits.

## Reproduce

In a disposable checkout at the specified main with Lean/mathlib dependencies already installed, run `bash harness/run_m06.sh /path/to/checkout/lean/AIEFGateCore`. Builds are network-isolated. The script copies untracked supporting modules into the disposable checkout, temporarily swaps its untracked A1 producer, and restores the full source on exit. It reports individual statuses but does not enforce them in its overall exit status: inspect the table and logs. Failed and successful variants cannot be built together. Exact single-edit diffs and sanitized logs are included; review the scripts before execution.

## UNVERIFIED / OPEN

This is one semantic kill, not proof that the required eight meaningful kills or A1 acceptance have been achieved. Engine-initialization reachability, A3 initialization and EMA realization, the full statement-pin suite, floating-point and Python/NumPy correspondence, heterogeneous ω and other DIRECTION-19 exclusions remain open. The Fin 3 probe has consistent history and feasible weights, but no engine-init reachability is claimed. Independent review is pending. This folder is prepared for the owner to upload; it has not been deposited by the assistant.
