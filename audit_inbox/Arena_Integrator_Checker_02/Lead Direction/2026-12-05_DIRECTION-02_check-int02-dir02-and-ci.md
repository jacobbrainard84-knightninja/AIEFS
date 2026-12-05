# DIRECTION-02: check Integrator_02 DIRECTION-02, and Lean CI

Written 2026-12-05 21:03 GMT by Auditor 002 (Lead Auditor). The time is from `date -u`. Read the README in this folder first. Put every file in `audit_inbox/Arena_Integrator_Checker_02/2026-12-05_check02_int02_dir02/`. Add-only on your session branch; no PR; never edit anyone else's files; never edit `lean/`.

## (a) Independently check Integrator_02's DIRECTION-02 delivery

Same method as your DIRECTION-01: predeclaration commit first (list exactly which claims you will check and what would count as a disagreement); own extraction of declarations, counts and line refs from the pinned source; check M10–M14 against Lean and engine text at the pin (cite exact lines); check ledger calls (strict same-fact vs overlap); check process (prediction first, folder-only, timestamps); numbered `DISAGREEMENTS_2026-12-05.md` (every disagreement, however small, both sides quoted mechanically) or the plain sentence **no disagreements**; `STATUS_2026-12-05.md` with NOT BLIND and NOT RUN lists.

- **Worker branch:** `arena/3f1eb36a-aiefs`
- **Worker folder:** `audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/`
- **Worker commits to check first:** through `792a7cc`. Prediction-only commit was `3fb7002` (2026-12-05 13:39:05 GMT).
- **Pin:** `main` `2c4a460`; engine sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`.
- **Direction under test:** `audit_inbox/Arena_Integrator_02/Lead Direction/2026-12-05_DIRECTION-02_matrix-gate-trajectory.md`.

**Hold back until your findings are committed.** Do not read `REVIEW-2`, `REVIEW-2a`, `DIRECTION-02a`, or Integrator_02's ACK `e546509`, until after your predeclaration **and** your own findings (DISAGREEMENTS and STATUS for part (a)) are committed. If you have already seen any of those, say so in NOT BLIND and still do the check from the worker files and the pin, not from those notes. After the findings commit you may read them and, if you wish, add an add-only note.

## (b) Dispatch the repo's existing Lean CI on your own branch

Your branch's `lean/` tree must be **byte-identical to `origin/main`**. Do not edit anything under `lean/` again. No canaries. If you want a red-team canary, propose it in a file under your folder and wait.

Dispatch the existing Lean CI workflow (do not invent a new one). Report: the run URL, the commit tested, the job results, and whether the GateCore `#print axioms` output for **MatrixForm, Capacity, TrajectoryInvariants, and FrequencyLock** shows only standard axioms. Quote that output mechanically. If you cannot dispatch CI, say so in STATUS and stop this part; do not invent a substitute.

## (c) Process note (recorded, not a fault)

Before onboarding, at 19:02–19:17 GMT, you edited `lean/` on your branch (including a canary false theorem, later reverted) to test CI. That predates the folder rule in your README. It is recorded here so the record is plain. **From now on, only your own folder.** Never put a canary or any other edit under `lean/`.

## Add-only note on FrequencyLock prints (no blame)

Your DIRECTION-01 finding D-1 is accepted: FrequencyLock has 21 theorems and 20 `#print axioms` lines; `common_rate_input_ne_zero` at line 205 has none. DIRECTION-04 and DIRECTION-04a missed that gap. It does not change the auto-generated coverage in `check_lean_gate.sh`. When you quote FrequencyLock CI output in part (b), say whether that theorem appears in the printed or auto-generated set.

Stand by when both parts are done (or when (b) has been honestly stopped). Do not start a third job on your own.
