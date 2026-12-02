# AIEFS_M12Semantic — owner upload draft, UNVERIFIED

## Result

This add-only follow-up strengthens M12 from an unchanged-consumer build failure and a separately coded local comparison to an **exact weight-output distinction on the copied composed `engineStep` itself**. On the previously known Fin 3 exact-real probe, Lean proves:

* baseline: `(engineStep cfg state).weights 0 1 = 20001/80000`;
* predeclared M12: `(engineStep cfg state).weights 0 1 = 19989/80000`, and that value differs from the baseline value.

M12 changes only the drive from `sourceDrive (1/25) (3/100) (coherenceNext c s)` to `(1/25) * reported (coherenceNext c s) i j - 3/100`; the copied `engineStep` uses the changed definition. The baseline and mutant values are proved in separate Lean builds, not by importing both producers simultaneously; the rational values establish the distinction. `A1M06Fixture` is included locally, and the baseline witness proves its config and state definitionally equal to `A1ExactProbe`'s. The test fixture and local M12 values were known before this follow-up: this is not a blind test. It is one semantic kill at this input, not a general reachability or Python claim.

## Provenance and build observations

Predeclaration `4653d4a19c85c12596124087f09de2f365f38825` predates results deposit `784caa6`. Base checkout: main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1; `lake update` and dependency cache retrieval ran online before the offline test builds; the tracked manifest and other tracked files remained unchanged. Locked engine copy SHA-256 checked `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was not modified or run. The producer is an untracked disposable copy of our composed Lean definitions, not the Python engine or a main-file edit.

| Test, corrected run | Exit | Detail |
|---|---:|---|
| Baseline producer | 0 | definitions-only original producer |
| Baseline witness | 0 | baseline output plus fixture identity |
| Mutant witness on baseline | 1 | wrong-variant control; `unfold reported` fails |
| M12 producer | 0 | single edit, see `diffs/M12.diff.txt` |
| M12 witness | 0 | coherence norm, drive, gate-off, engineStep edge and inequality |
| Baseline witness on M12 | 1 | wrong-variant control fails in upstream `A1ExactProbe` |
| Restored baseline witness | 0 | full original source restored and rebuilt |

Wrong-variant build failures are tactic-sensitive controls; the successful exact-value proofs supply the semantic distinction. Successful witnesses print only `[propext, Classical.choice, Quot.sound]`; `sorryAx` in failed diagnostics represents failed elaboration, not an accepted proof. First mutant-witness attempt failed due to an unfinished `split_ifs` proof; it is retained as `evidence_files/mutant_witness_attempt1.log.txt` with the first run's status summary. The corrected proof was tested against both variants. The file `m12_attempt1_run.log.txt` summarizes the first script execution, not a successful witness.

## Reproduction and upload

In a disposable checkout at the stated base with pinned Lean/mathlib dependencies already installed, `bash harness/run_m12.sh /path/to/checkout/lean/AIEFGateCore` uses `unshare -rn` for builds. The script copies untracked supporting modules into that checkout, temporarily swaps the untracked A1 producer, and restores the full source on exit. It overwrites the package's own diffs/logs and reports individual statuses but does not enforce them in its overall exit status: inspect logs and status lines. Build only in a disposable copy and review before execution; the Lead does not execute deposited scripts. Evidence is under `evidence_files/`, not `logs/`, to avoid the repository ignore rule described in DIRECTION-22. Verify the final uploaded file list and checksum from a fresh checkout. Supporting prior dependencies are included for reproducibility, not new claims.

## UNVERIFIED / OPEN

The current prior mutation package is `2026-11-29_232825_AIEFS_A1Mutation/`, with M05/M06 semantic add-ons as described in DIRECTION-22. The targeted M10 discrepancy remains **UNEXPLAINED** in the separate evidence follow-up; this work does not resolve it. DIRECTION-21.F is not met until the Lead's independent network-isolated rebuild. This is one semantic kill, not an assertion that eight meaningful kills or A1 acceptance have been achieved. Engine-initialization reachability, A3 initialization and EMA realization, the full statement-pin suite, floating-point and Python/NumPy correspondence, heterogeneous ω and other DIRECTION-19 exclusions remain open. The probe has consistent history and feasible weights; no engine-init reachability is claimed. A1 remains WIP; independent review is pending. This folder is prepared for owner upload, not deposited by the assistant.
