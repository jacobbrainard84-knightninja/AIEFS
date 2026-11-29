# AIEFS_NewestDelay — local work in progress, NOT READY FOR INTAKE

## New M08 composed-step semantic probe

`A1NewestDelayMutant.lean` defines a complete local composed-step variant that reads the **newest** queue slot in both coherence and phase coupling, retaining the normal queue shift/append. The separately compiled `A1NewestDelayProbe.lean` checks it against the unchanged exact-real Fin 3 probe:

- coherence entry (0,1) is `−i/2` rather than baseline `1/2`;
- the complete variant state differs from baseline;
- at this zero-initial-coherence input, all updated coherence magnitudes remain `1/2`, so reported R and the full B matrix are unchanged;
- nonetheless, using newest history in phase coupling changes the actual wrapped phase coordinate 1. The proof connects the full variant to the earlier exact phase calculation: `π/2−19997/40000000` rather than `π/2+10001/5000000`.

The same-R and same-B facts hold **only for this particular probe**, not generally or over a trajectory. The probe state has not been shown reachable from engine initialization. The mutated step is a separate Lean candidate, not the locked engine or a Python/NumPy or floating-point refinement.

`unshare -rn lake build AIEFGateCore.A1NewestDelayProbe` passed offline with 2,235 jobs (`newest_attempt2.log.txt`). The eight printed results use only the standard axioms `propext`, `Classical.choice`, `Quot.sound`; inherited linter warnings remain. Attempt 1 passed the earlier coherence-only version. The locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` was checked unchanged; no modified engine was run.

## Prior progress and limits

`UNWRAPPED_NOTE_DRAFT.md` documents the exact M07 complete-local-step range counterexample; its statement that M08 coherence-read testing remained open is superseded by this note. `COEFFICIENT_NOTE_DRAFT.md` records M12; `STALE_NOTE_DRAFT.md` records M06; `OFFSET_NOTE_DRAFT.md` records M09 and unchanged R at its probe; `PREVIOUS_NOTE_DRAFT.md` records earlier M05/M08 phase-surface distinctions. Prior interface/numeric tests and S01/S02 restricted survivor identities remain in `prior_partial_results/`. M04 cutoff 2 is post-hoc.

Earlier A3 deposit `0ef1442` is unverified; predeclaration `4653d4a19c85c12596124087f09de2f365f38825` preceded these tests and has not been edited. Prior partial-results commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was local and not pushed. This ZIP is local and has not been deposited.

The complete predeclared suite and DIRECTION-19 acceptance are **not** established. Outstanding work includes full-composition tests beyond these local variants, an M10 full feedback test, A1 engine-shaped initialization, all-time lift/wrap equivalence and remaining statement pins. A3 initialization reachability and EMA realization of D, formal Python correspondence, floating-point behavior and other DIRECTION-19 exclusions remain open. A1 remains work in progress, not submitted. Independent review is required.

## Reproduction

Copy root Lean files to `lean/AIEFGateCore/AIEFGateCore/` on a fresh checkout of main `4325e45856ba4b54a60c267d0c994717d265c678` with pinned Lean 4.33.1/mathlib dependencies, then build the module above offline. Prior partial-results files in the subfolder have separate instructions. Root SHA256SUMS covers every file including `.log.txt` logs.
