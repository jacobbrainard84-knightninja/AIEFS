# AIEFS_DriveCoefficient — local work in progress, NOT READY FOR INTAKE

## New M12 exact probe

`A1DriveCoefficientMutant.lean` defines a complete local composed-step variant using `ηR−μ` in place of `(η+μ)R−μ`; it retains freshly updated coherence, `stepM`, post-update B in phase coupling, wrapping and queue append. This is an isolated Lean candidate, not a modified locked engine or an edit to main. The separately compiled `A1DriveCoefficientProbe.lean` proves:

- for every input of the local model, baseline drive minus variant drive equals `(3/100) * reported (coherenceNext c s)`;
- at the existing Fin 3 probe, the mutant drive is `−3/100` on the diagonal and `−1/100` off diagonal, and its gate is off;
- mutant B entry (0,1) is `19989/80000` versus baseline `20001/80000`, so the complete local variant state differs from the unchanged `engineStep` state.

The general identity and concrete state inequality are semantic results, not merely definitional `rfl` pins. They do not prove probe-state reachability from initialization, Python/NumPy refinement or floating-point behavior.

`unshare -rn lake build AIEFGateCore.A1DriveCoefficientProbe` passed offline with 2,230 jobs (`coefficient_attempt2.log.txt`). The general identity and five probe theorems print standard axioms only: `propext`, `Classical.choice`, `Quot.sound`. Attempt 1 also succeeded, before the general identity was added. Inherited warnings and one new unused-Fintype warning remain. Locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` was rechecked unchanged; no modified engine was run.

## Prior progress and limits

`STALE_NOTE_DRAFT.md` documents the exact M06 complete-local-step distinction. `OFFSET_NOTE_DRAFT.md` documents the exact M09 complex coherence distinction and the unchanged reported R matrix at that one-step probe. `PREVIOUS_NOTE_DRAFT.md` documents exact M05 and M08 wrapped phase differences. Prior interface/numeric results and S01/S02 restricted survivor identities are in `prior_partial_results/`; earlier statements that M12 semantic and full local step were untested are superseded by this note. M04 cutoff 2 is post-hoc.

The earlier A3 deposit at `0ef1442` is unverified; predeclaration `4653d4a19c85c12596124087f09de2f365f38825` preceded these tests and has not been edited. Prior partial-results commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was local and not pushed. This ZIP is local and has not been deposited.

The complete predeclared suite and DIRECTION-19 acceptance are **not** established. Outstanding work includes full-composition mutation testing beyond the local M06/M12 variants, semantic tests for M07, M08 coherence and M10, A1 engine-shaped initialization, all-time lift/wrap equivalence and remaining A1 statement pins. A3 initialization reachability and EMA realization of D, formal Python correspondence, floating-point behavior and other DIRECTION-19 exclusions remain open. A1 is work in progress, not submitted. Independent review is required.

## Reproduction

Copy root Lean files into `lean/AIEFGateCore/AIEFGateCore/` on a fresh checkout of main `4325e45856ba4b54a60c267d0c994717d265c678` with pinned Lean 4.33.1/mathlib dependencies; run the offline build above. Prior partial-results files in the subfolder have separate instructions. All files and `.log.txt` logs are covered by the root SHA256SUMS.
