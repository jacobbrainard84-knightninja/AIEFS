# AIEFS_M09Nonzero — predeclared exact-real probe, UNVERIFIED

## Ordering and scope

The owner deposited the prediction-only file `audit_inbox/Arena_Researcher_06020041/PREDECLARATIONS/2026-12-02_PREDECLARE_M09_nonzeroC.md` in commit **`0025923e99c7bed73d70691a95436386c102b13c`**. Before writing or running these M09 proofs, I fetched audit-inbox, confirmed that commit contains only that prediction file, compared it byte-for-byte with the local prediction, and checked it is an ancestor of observed audit-inbox tip `8b1a233`. Results belong in a separate later commit; after upload the Lead should check `git merge-base --is-ancestor 0025923 <results-commit>`. The M09 edit itself was predeclared in `4653d4a`. The specific state and predicted values were chosen with knowledge of the equations and prior zero-C results; no claim of blindness to those facts.

This is an exact-real/complex Lean test of a **copied** composed `engineStep`, not a modified or executed Python engine. The original zero-C `same_reported_R` result remains a restricted R-level survivor on that *different* probe. This probe has nonzero initial C and heterogeneous omega `[0,2]`; it is an authorized concrete M09 diagnostic, **not a heterogeneous-frequency theorem or a Python refinement**. It is not engineInit-shaped because its initial C is nonzero; reachability from engine initialization is UNVERIFIED.

## Prediction versus author-run observation

The fixture matches the committed prediction: `V=Fin 2`, `d=1`, alpha `1/2`, omega `![0,2]`, tau π, theta and both history slots all zero, off-diagonal C `1/2` and diagonal C zero, B zero. The single M09 replacement is recorded in `diffs/M09.diff.txt` and matches the earlier predeclared composed-definition edit.

| Observable | Prediction baseline | Lean baseline | Prediction M09 | Lean M09 |
|---|---:|---:|---:|---:|
| reported R(0,1), R(1,0) | 1/4 | 1/4 | 3/4 | 3/4 |
| output B(0,1), B(1,0) | 0 | 0 | 9/40000 | 9/40000 |
| output phase 0 | 0 | 0 | 0 | 0 |
| output phase 1 | 1/50 | 1/50 | 1/50 | 1/50 |

The baseline and mutant were compiled in separate runs against their respective copied producers, not imported simultaneously; their independently proved exact values establish the difference. The mutant additionally proves `differs_from_baseline` for R(0,1). Both prove their respective off-diagonal complex C values, drive, gate-off and both predicted weights and phases. **Observed M09 kill at reported-R and weight level on this fixture**, pending independent Lead rebuild. The phase outputs agree at this step; no phase kill is claimed. There is no inference that the result holds for other states or trajectories.

## Build and controls

| Build | Exit | First relevant result |
|---|---:|---|
| Baseline producer | 0 | Definitions-only baseline. |
| Baseline witness | 0 | All predicted baseline values and gate-off proved. |
| M09 witness on baseline | 1 | `C01` first reports unsolved goal; wrong-variant control. |
| M09 producer | 0 | Single edit. |
| M09 witness | 0 | All mutant predictions and R inequality proved. |
| Baseline witness on M09 | 1 | `C01` first reports unsolved goal; wrong-variant control. |
| Full source restored, baseline witness | 0 | Restoration and rebuild. |

Wrong-variant build failures are not themselves semantic proofs; the successful exact values establish the distinction. Successful printed axioms are `[propext, Classical.choice, Quot.sound]`. `sorryAx` printed in failed control diagnostics denotes failed elaboration, not an accepted proof. The initial baseline attempt failed because `wrapPhase 0` was not simplified in the generic input helper; corrected baseline attempts and all logs are retained, including `baseline_attempt1.log.txt`. There are no silently counted failed attempts.

## Reproduction

Main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1; dependencies restored online first. All producer and witness builds use `unshare -rn`; tracked diff empty. Locked engine SHA-256 checked `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was neither modified nor executed. The full source copy SHA is `7dccc949413bec1dc77554058347fd50285a0deb2ec4a86c759e3a8de5c88dfa`.

For independent review, copy `supporting/*.lean` into a disposable checkout, construct definitions-only baseline by cutting the copied `A1ComposedStep` before `theorem weights_step`, apply the single diff for M09, and compile `A1M09NonzeroBaselineWitness` or `A1M09NonzeroActualWitness` against each producer with `unshare -rn lake build`, observing the controls in `m09_run.log.txt`. The included `harness/run_m09.sh` is an author convenience that modifies disposable untracked files and overwrites its own diffs/logs; its overall exit code does not enforce individual results. The Lead does not execute deposited scripts. Detailed logs are under `evidence_files/`; check committed paths and `sha256sum -c SHA256SUMS` from a fresh checkout after upload.

## UNVERIFIED / OPEN

A1 remains WIP, not accepted for intake; independent review of this new M09 run and the EngineInit wave remains pending. The Lead's earlier eight-strict bar is met per DIRECTION-24, not an intake decision; do not automatically add this new result to the independently confirmed count. Reachability from engine initialization, Python/NumPy and floating-point correspondence, A3 initialization/EMA realization, heterogeneous-frequency theory, general two-index M10 feedback, all-time wrap equivalence and full component statement-pin coverage remain open. Historical targeted M10 pairing remains UNEXPLAINED. The existing zero-C M09 survivor retains its exact restricted scope. This folder is prepared for the owner to upload, not deposited by the assistant.
