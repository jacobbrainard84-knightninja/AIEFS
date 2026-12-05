# DIRECTION-03: HeteroStepRef, HeteroGuard, ReachableQueue, QueueComposition

Written 2026-12-05 21:03 GMT by Auditor 002 (Lead Auditor). The time is from `date -u`.

Inventory these four modules at pin `main` `2c4a460` (engine `aief_experiment_engine_v1.py`, sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`). Keep the pin even though `main` has moved. **Arena_Integrator_Checker_02 (AIC02) will check this delivery afterwards.** Put every file in `audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/`. Add-only on your session branch; no PR; do not edit anyone else's files.

## Lead extraction (recount it yourself)

Taken 2026-12-05 21:02 GMT from `git show 2c4a460:path`, untruncated. Do not copy these counts from memory or from this table without checking the blobs.

| Module | theorems | private | def | abbrev | `#print axioms` commands | lines | blob |
|---|---:|---:|---:|---:|---|---:|---|
| HeteroStepRef | 13 | 0 | 5 | 0 | 13 (lines 179–185, 260–265) | 268 | `0408e08e65a2c3ce3223bd99cb695de8265a4a9b` |
| HeteroGuard | 4 | 0 | 0 | 0 | 4 (lines 44–45, 78–79) | 82 | `094af09336ec4c237cd553c4b5cea8cbe033ae61` |
| ReachableQueue | 11 | 0 | 11 | 0 | 11 (lines 103–107, 162–167) | 169 | `ff56780bd374fd039f2163593c9cb583e29d07a8` |
| QueueComposition | 8 | 0 | 2 | 0 | 8 (lines 90–91, 132–135, 137–138) | 140 | `e273dcbc3df46e59314bc6ba76f9c0b474f4a878` |

36 theorems, 0 lemmas, 0 private, 18 defs, 0 abbrevs. In this extraction every theorem has a `#print axioms` command. QueueComposition line 136 is a **comment** that mentions the phrase, not a command — do not count it as one.

## Mirrors M15–M18

These four modules do touch engine-shaped definitions. Answer each MIRRORS / DIFFERS / NOT CONNECTED, with a DIFFERS falsifier, exact Lean and engine lines, and the usual exact-real vs float64 / wrap caveats. Quote mechanically.

- **M15 (HeteroStepRef increment).** `phaseHeadW` / `phaseStepW` (from :30, :35) vs engine theta update `:830-839`. The module text says it mirrors the fixed-B unwrapped coupling at those lines and excludes modulo, shuffle, B dynamics and the gate. Does the sine term match (sign, i/j roles, delayed slot)? **DIFFERS** if the sign, index roles, or delay slot do not match the engine, or if a MIRRORS verdict ignores the excluded wrap (`np.mod` at `:836-839`).
- **M16 (ReachableQueue delay and step).** `head` `:78-81` uses oldest history `0` and current theta, `W i j * Real.sin (history 0 j - theta i)`; `step` `:83-85` wraps with `toIcoMod` and `shift` `:43-45` drops the oldest and appends the new theta (index 0 oldest, `d` newest). Engine: `delayed = state.history[0]` `:831`, coupling `:833-835`, `np.mod` `:836-839`, append and `pop(0)` `:842-844`. **DIFFERS** if the index convention, sine sign/roles, wrap, or shift (append newest / drop oldest) does not match.
- **M17 (HeteroGuard constants).** `engine_constants_safe` `:40-42` is `(1/100) * ((1 - 1/20 + 1/10^9) / (3/2)) < 1`. Engine frozen values `:64-86`: `FROZEN_DT = 0.01`, `FROZEN_A = 1.0`, `FROZEN_DELTA = 0.05`, `FROZEN_GAP_TOL = 1e-9`, `FROZEN_Q = 1.5`. Capacity on the engine is `(a - delta) / q` at `:166-169` (no `+ tol`). The module says this is not the float64 guard. **DIFFERS** if the rationals do not equal those frozen constants, or if a MIRRORS verdict treats this as the live float64 gate.
- **M18 (QueueComposition).** This maps a `ReachableQueue` state into `MatrixPhaseBridge.engineStep`. If it only composes Lean modules already covered by M15–M17, **NOT CONNECTED** to the Python engine is acceptable with evidence. **DIFFERS** if it claims a direct engine match that the text does not support.

## Requirements (apply the REVIEW-2 lessons)
1. **Prediction-only commit first**, restating M15–M18 falsifiers verbatim (copy from this file with a tool). NOT BLIND list if you have already seen related files.
2. **Part A inventories** from your own extraction of the pinned blobs (declarations, counts, line refs, verbatim signatures, real-negation "Does NOT say" entries, `#print axioms` lines). Generate line references from the extraction; do not type them from memory.
3. **Part B** answers to M15–M18 as above.
4. **Strict ledger:** same-fact, not overlap. 0/0 is a valid finding. Draft rows: no `artifact_status`; `evidence_scope` only as a suggestion marked "seats' call".
5. **Part C:** the three weakest verdicts, with at least one worked check on M15 or M16.
6. **Self-check and a NOT RUN list** (Lean, CI, engine, anyone else's scripts). Never run deposited scripts. Quote Lean and engine text mechanically, never from a truncated view or from memory.
7. Tell the owner your branch name and head sha when done, then stand by.
