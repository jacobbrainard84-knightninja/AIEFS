# AIEFS_StaleCoherence — local work in progress, NOT READY FOR INTAKE

## New M06 exact probe

`A1StaleCoherenceMutant.lean` defines a complete local composed-step variant that uses the **old** coherence, rather than the freshly updated coherence, to drive `stepM`; its phase then uses that variant's post-update B and the usual oldest history. It is a separately compiled local Lean candidate, not a modified Python engine or an edit to main.

At the existing Fin 3 exact-real probe, the separately compiled `A1StaleCoherenceProbe.lean` proves:

- the old-coherence drive is `−3/100` on every entry and its gate is off;
- the local mutant's B entry (0,1) is `19973/80000`, versus baseline `20001/80000`;
- the two entries differ, and hence the complete local mutant state differs from the unchanged `engineStep` state (`M06_full_step_difference`).

These are semantic equalities/inequalities, stronger than the earlier M06 definitional interface-pin failure. They do not assert initialization reachability of the probe or a formal Python/NumPy refinement.

Offline `unshare -rn lake build AIEFGateCore.A1StaleCoherenceProbe` passed 2,230 jobs in `stale_attempt3.log.txt`; all printed theorem axioms are `propext`, `Classical.choice`, `Quot.sound`. `stale_attempt1.log.txt` records a failed proof script caused by an extra tactic after goals had closed; attempt 2 passed the edge-only version. Inherited linter warnings remain. The locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` was checked unchanged; no modified engine was run.

## Prior progress and current limits

`OFFSET_NOTE_DRAFT.md` retains the previous M09 exact semantic finding: the complex coherence entry differs, but its reported R matrix is unchanged at that particular zero-coherence probe. `PREVIOUS_NOTE_DRAFT.md` retains the M05 and M08 exact wrapped phase differences. Prior partial interface and numeric tests, S01/S02 restricted survivor identities, logs and details are in `prior_partial_results/`. Their notes that the M06 semantic probe was not yet run are superseded by this note. M04 cutoff 2 is post-hoc. The earlier A3 deposit at `0ef1442` remains unverified; mutation predeclaration `4653d4a19c85c12596124087f09de2f365f38825` preceded these tests and is not edited. Earlier partial-results commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was local and not pushed. This ZIP is local, not deposited.

The complete predeclared suite and DIRECTION-19 acceptance are **not** established. Outstanding work includes full-composition mutation testing beyond this local M06 variant, semantic tests for M07, M08 coherence, M10 and M12, A1 engine-shaped initialization, all-time lift/wrap equivalence and remaining A1 statement pins. A3 initialization reachability and EMA realization of D, formal Python correspondence, floating-point behavior and other DIRECTION-19 exclusions remain open. A1 is work in progress, not submitted. Independent review is required.

## Reproduction

Copy root Lean files into `lean/AIEFGateCore/AIEFGateCore/` on a fresh checkout of main `4325e45856ba4b54a60c267d0c994717d265c678` with its pinned Lean 4.33.1/mathlib dependencies, then run the offline build above. Prior partial-results files in the subfolder have separate instructions. Logs use `.log.txt`; every file is covered by the root SHA256SUMS.
