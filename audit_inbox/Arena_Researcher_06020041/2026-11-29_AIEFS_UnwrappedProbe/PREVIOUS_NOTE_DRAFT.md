# AIEFS_SemanticProbe — local work in progress, NOT READY FOR INTAKE

## New result: exact M05 and M08 probe distinctions

On the pre-existing exact-real Fin 3 probe, the local separately compiled producer `A1SemanticMutants.lean` defines two alternative phase lifts. `A1SemanticCounterexamples.lean` proves both differ numerically from the existing composed model, including after exact wrapping:

| Phase coordinate 1 | Lean-checked result |
|---|---|
| Baseline using post-update B and oldest history | π/2 + 10001/5000000 |
| M05: old B, oldest history | π/2 + 1/500 |
| M08: post-update B, newest history **in phase coupling** | π/2 − 19997/40000000 |

The bounds prove neither mutated lift crosses a wrap boundary at this input. Consequently `M05_wrapped_difference` and `M08_wrapped_difference` are inequalities of actual wrapped exact-real phase outputs, not merely `rfl` interface mismatches. They use the unchanged baseline `phaseNext` and pre-existing exact probe. The producer is an isolated local candidate, not a modified engine or full mutated `engineStep`. M08's coherence history read is not mutated or tested here; the probe is not proved reachable from engine initialization.

With a network-isolated Lean build on main `4325e45856ba4b54a60c267d0c994717d265c678`, `unshare -rn lake build AIEFGateCore.A1SemanticCounterexamples` passed (2,233 jobs), with standard axioms `propext`, `Classical.choice`, and `Quot.sound` for the displayed theorems (`semantic_attempt3.log.txt`). Attempt 1 failed on a remaining algebraic normalization, and attempt 2 passed the lift-only proof; both logs are retained. Inherited linter warnings remain. Exact values may be manually compared with the Fraction oracle; there is no proof that the Python oracle or locked Python engine refines this model, nor any floating-point claim.

## Scope and previous evidence

The mutation predeclaration at inbox commit `4653d4a19c85c12596124087f09de2f365f38825` precedes these tests; its file is not edited here. Prior baseline proof and hand-coded variant outcomes were known at predeclaration time. The previous partial results package, including its notes and logs, is retained verbatim under `prior_partial_results/`; its local commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was **not pushed**, owing to authentication failure. The earlier A3 deposit at `0ef1442` is an unverified first-pass deposit. M04 cutoff 2 is post-hoc, not a clean pre-results declaration.

The new semantic inequalities strengthen the earlier M05 and M08 interface failures, but do not constitute separately compiled full-engine mutant tests. Previous local M06/M09 interface pins and M07/M12 numeric surface pins remain limited as described in the prior note; M10 is an arbitrary-feedback counterexample, not a full mutation kill. Both restricted S01 and S02 survivor identities were checked. Do not claim that the full predeclared suite or acceptance criterion is satisfied. In particular, semantic/full-composition tests for M06, M07, M08 coherence, M09, M10 and M12 remain open, alongside A1 engine-shaped initialization, all-time lifted/wrapped equivalence and remaining statement pins. A3 trajectory reachability from engine initialization and EMA realization of its drive, Python correspondence, floating-point wrap and the other DIRECTION-19 exclusions remain open. A1 remains work in progress, not submitted.

## Reproduction and provenance

Copy the seven Lean files in this folder to `lean/AIEFGateCore/AIEFGateCore/` of a fresh checkout at the base SHA, with its pinned Lean 4.33.1/mathlib dependencies available, then run the build above offline. The earlier partial-results sources have their own reproduction notes and distinct module names. The locked `aief_experiment_engine_v1.py` SHA-256 is `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was checked unchanged, not edited or run. No claim is promoted by this local draft; independent review is required. This ZIP has not been deposited.
