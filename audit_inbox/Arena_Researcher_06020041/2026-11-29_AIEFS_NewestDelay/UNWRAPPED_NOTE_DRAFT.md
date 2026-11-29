# AIEFS_UnwrappedProbe — local work in progress, NOT READY FOR INTAKE

## New M07 full local-step semantic counterexample

`A1UnwrappedMutant.lean` defines a complete local composed-step variant that omits output phase wrapping, leaving the coherence and B update and queue append in place. The separately compiled `A1UnwrappedProbe.lean` constructs a Fin 3, delay-one exact-real state with every phase `2π−1/200`, constant matching history, zero coherence, zero B, and constant frequency 1. Lean proves the initial phases lie in `[0,2π)`, the queue is consistent, coherence lies in the unit disk and B satisfies `Good pE`. On the next step, the unwrapped variant has phase coordinate 0 equal to `2π+1/200`, violating the phase-range bound. The baseline next phase remains in range, so the complete local variant state differs from the baseline `engineStep` state.

This is a concrete semantic crossing case, not only an `rfl` pin. The candidate is a local Lean construction, not a modified locked engine. The Fin 3 state has engine-like structural initial properties but is **not** claimed to be an actual engine initialization or a reachable state of its 12-frequency trajectory. It is not a Python/NumPy or floating-point refinement.

`unshare -rn lake build AIEFGateCore.A1UnwrappedProbe` passed offline, 2,229 jobs (`unwrapped_attempt3.log.txt`); all displayed axioms are the standard `propext`, `Classical.choice`, `Quot.sound`. Attempt 1 passed a preliminary Fin 1 crossing with an unused simp-argument warning; attempt 2 passed the Fin 3 crossing before the Good/unit hypotheses were proved. The final build reports no new local warning. Locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` was rechecked unchanged; no modified engine was run.

## Prior progress and limits

`COEFFICIENT_NOTE_DRAFT.md` documents the exact M12 complete-local-step distinction; its earlier statement that the M07 semantic test is outstanding is superseded here. `STALE_NOTE_DRAFT.md` records M06; `OFFSET_NOTE_DRAFT.md` records M09 and its unchanged R observation; `PREVIOUS_NOTE_DRAFT.md` records M05 and M08. Prior interface/numeric tests and restricted S01/S02 survivor identities remain in `prior_partial_results/`. M04 cutoff 2 is post-hoc.

Earlier A3 deposit `0ef1442` is unverified; predeclaration `4653d4a19c85c12596124087f09de2f365f38825` preceded these tests and has not been edited. Prior partial-results commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was local and not pushed. This ZIP is local and has not been deposited.

The complete predeclared suite and DIRECTION-19 acceptance are **not** established. Outstanding work includes full-composition mutation tests beyond these local variants, M08 coherence-read and M10 full feedback tests, A1 engine-shaped initialization, all-time lift/wrap equivalence and remaining statement pins. A3 initialization reachability and EMA realization of D, formal Python correspondence, floating-point behavior and other DIRECTION-19 exclusions remain open. A1 remains work in progress, not submitted. Independent review is required.

## Reproduction

Copy the root Lean files to `lean/AIEFGateCore/AIEFGateCore/` on a fresh checkout of main `4325e45856ba4b54a60c267d0c994717d265c678` with pinned Lean 4.33.1/mathlib dependencies, then build the module above offline. Prior partial-results files in the subfolder have separate instructions. Root SHA256SUMS covers every file including `.log.txt` logs.
