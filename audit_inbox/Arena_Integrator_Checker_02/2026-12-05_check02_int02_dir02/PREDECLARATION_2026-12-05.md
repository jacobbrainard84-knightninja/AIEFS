# AIC02 predeclaration — check of Arena_Integrator_02 DIRECTION-02 (matrix / gate / trajectory)

**Agent:** Arena_Integrator_Checker_02 (AIC02).
**Date/time:** 2026-12-05; exact stamp in the commit message (`date -u`).
**Worker under check:** Arena_Integrator_02, branch `arena/3f1eb36a-aiefs`, **through commit `792a7cc`**, folder `audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/`.
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine `aief_experiment_engine_v1.py` sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`.
**This file is a predeclaration only.** No worker Wave-4-style delivery file has been opened when it is committed.

## PREDECLARATION_STANDARD block

| Field | Value |
|---|---|
| Question we ultimately care about | Does the Lean gate package actually model the locked engine's matrix/gate/trajectory dynamics, or only facts that resemble them? |
| Claim this work can establish | Whether Integrator_02's DIRECTION-02 delivery reported the three modules' declaration counts, line references and M10–M14 verdicts **accurately against the pinned source**, and whether its ledger calls survive a strict same-fact test. Nothing about scientific adequacy. |
| What we assume rather than establish | (i) `2c4a460` + the engine sha are the intended pin; (ii) `git show <pin>:<path>` is the bytes both sides should read; (iii) my own extraction is correct — if it is wrong the check is wrong the same way; (iv) I cannot compile Lean locally, so a proof pass is only ever cited from a green CI job. |
| What would count as progress on the larger question | An M10–M14 verdict that survives my own falsifier application, cited to exact Lean `file:line` and engine `file:line`, reproducible from pinned bytes. |
| Strongest sentence we may publish if this passes | "Against the pinned bytes at `2c4a460`, AIC02 found no disagreements with Integrator_02's stated DIRECTION-02 counts, line references and M10–M14 verdicts on the checks below; it did not compile Lean, run the engine, or assess scientific adequacy." |

## What I will check, and the disagreement condition

### C1 — Declaration counts
Own comment-stripped scan of `MatrixForm.lean`, `Capacity.lean`, `TrajectoryInvariants.lean` at the pin: `theorem`, `lemma`, `private`, `def`, `abbrev`, `structure`, `instance`, `example`.
**Disagreement if** any count differs from the worker's, or a `private`/`false_*`/`probe_*`/`witness_*` declaration is omitted from the inventory.

### C2 — Line references and verbatim signatures
Every `file:line` for a declaration must land on that declaration in the pinned blob; every quoted signature must match whitespace-normalised (allowing the proof term `:= by` tail to be omitted).
**Disagreement if** one line is off by one or more, or a quoted expression differs from the pinned text (including swapped `i`/`j`, dropped or sign-flipped term, wrong constant).

### C3 — Mirrors M10–M14
Apply the falsifiers (copied verbatim below) to the Lean and engine text at the pin.
**Disagreement if** a verdict differs from mine, a caveat the falsifier requires is omitted, or a cited engine/Lean line does not say what it is cited for. In particular, for M13: the worker's own DIRECTION-02 delivery reports M13 in the file `MIRRORS_2026-12-05.md`; the Lead's record says M13 was **flipped from its prediction**. I will check the *delivered* verdict only, not the prediction, and I will record any mismatch separately.

### C4 — Ledger, strict same-fact
**Disagreement if** an overlap-only call is presented as same-fact, or a retired/rejected/quarantined row is counted as support.

### C5 — Process
**Disagreement if** the first commit is not prediction-only (`3fb7002` claimed), a change falls outside `audit_inbox/Arena_Integrator_02/`, or a `date -u` claim contradicts the commit time.

## Falsifiers M10–M14, copied verbatim from DIRECTION-02

M10 (matrix step).** DIFFERS if (a) the proposal is not `B + dt·(D − γB)` entrywise with `D` the drive matrix (`:790-794`; the engine's drive is `(η+μ)R − μ`, so say whether `D` is a free symmetric matrix in the Lean and what that assumes); (b) the order is not proposal, then clip at 0, then symmetrise, then zero the diagonal (`:795-797`): in particular symmetrising before the clip is a different operator whenever the proposal is not already symmetric, because clipping and averaging do not commute; (c) the symmetrisation is not `0.5·(x + xᵀ)` (`:796`); (d) the diagonal is kept, or zeroed before symmetrising only (`:797`). State whether the Lean's symmetry hypotheses on `B` and `D` hold for the engine's actual state (`:703-705`, `:796`) and what the statement does for an asymmetric `B`.

M11 (gate on matrices).** DIFFERS if (a) the row sums for the gate test and for the scale are not the row sums of the **symmetrised, zero-diagonal** matrix (`:803`); (b) the gate test is not "the minimum over rows of `a − q·row_sum` is below `δ`" (`:804-805`), with a strict inequality; (c) the scale is not `min(1, cap/(row_sum + ε))` with `ε` added to the row sum inside the denominator (`:811`) and `cap = (a − δ)/q` (`:166-169`); (d) the projected matrix is not `x_ij·min(s_i, s_j)` with the diagonal then set to 0 (`:812-813`); (e) the matrix is scaled when the gate test is false, or left unscaled when it is true (`:808-810`). State, as qualifications and not DIFFERS by themselves: `cap` is an independent parameter in the Lean `Params` and its link to `a`, `q`, `δ` is a hypothesis (find where); exact rational versus the `float64` `capacity`; `ε > 0` is required for the guarded results.

M12 (trajectory).** DIFFERS if (a) the Lean weight step reads anything other than the drive, the old weights and the parameters of that step, while the engine's B-step reads only `state.B`, the driver `R` and the config (`:790-794`, `:803-813`; `B_previous` at `:776` is read only for the diagnostic at `:800`); (b) the drive at step `n` is not formed before the B-step from the state at step `n` (`:779-780` before `:790`); (c) the phase update does not read the **new** weights, the ones stored at `:823`, but the old ones (`:833-835` use `state.B` after `:823`); (d) weights and phase are not sequenced weight-step first, phase-step second within one step; (e) the time index of the stored weights after step `n` is not "n + 1 updates applied". Say what the Lean allows the drive and the auxiliary update to depend on (the file says: arbitrary), and that the engine's drive is a specific function of the state; a theorem proved for every drive is a statement about the engine's drive only by instantiation.

M13 (coupling and increment).** DIFFERS if (a) the coupling is not `Σ_j B_ij sin(delayed_j − θ_i)` (sign, or the roles of `i` and `j` swapped; `:833-835`); (b) the weights used are not the post-projection weights stored at `:823`; (c) the increment is not `dt·(ω_i + coupling_i)` before the wrap (`:836-837`; the wrap is `np.mod(·, 2π)`, `:836-839`); (d) the `delayed` vector is not the oldest history slot (`:831`). Say which of these the Lean takes as a parameter (for example `theta` and `delayed` as free vectors) and which it fixes. Qualification: `dt` in the Lean is per-step (`(p n).dt`); the engine's `dt` is a constant (`:64`, `:326`). If no declaration defines the coupling or increment, NOT CONNECTED.

M14 (structure, constants, guard).** DIFFERS if (a) the Lean's structural predicate is not "non-negative, symmetric, zero diagonal" as at `:387-397` (the engine's check is tolerance-based, `atol = 1e-12`, `:391-396`; the Lean is exact: state it); (b) the Lean's engine-shaped parameters are not the engine's: `dt = 1/100` (`:64`), `γ = 3/200` (`:74`), `a = 1` (`:70`), `q = 3/2` (`:71`), `δ = 1/20` (`:72`), `ε = 10⁻¹²` (`:78`, `:148`, `:338`), `cap = (a − δ)/q = 19/30` (`:166-169`); (c) a Lean "row sums are within cap" theorem is claimed for a state that the engine's post-check (`:824-828`, which raises only if the gap minimum is below `δ − 10⁻⁹`) would treat differently; (d) a theorem that needs a structural initial state is presented as covering an arbitrary initial state. State what is proved about time 0.

## My predicted results (before opening the worker's delivery)

| Item | Prediction | Would falsify |
|---|---|---|
| C1 counts | The worker matches whatever it says the Lead's counts are; I predict MatrixForm 12 theorems, Capacity 61, TrajectoryInvariants 38 (per DIRECTION-02), 6 private total | Any mismatch |
| C2 lines | 0 mismatches | One off-by-one |
| C3 M10 | MIRRORS (conditional) — proposal then clip then symmetrise then zero diagonal, order as engine `:795-797` | Symmetrise-before-clip |
| C3 M11 | MIRRORS (conditional) — row sums of the **symmetrised zero-diagonal** matrix; test `min(a − q·row_sum) < δ`; scale `min(1, cap/(row_sum+ε))`; projected `x_ij·min(s_i,s_j)` then diagonal 0 | Gate on the pre-symmetrised row sums, or `cap` used without the `+ε` |
| C3 M12 | MIRRORS (conditional) — weight step reads drive/old weights/params; drive formed before the B-step; phase reads the **new** weights | Phase reading old weights |
| C3 M13 | **This is where the Lead records a flip.** I expect the worker's delivered verdict to be MIRRORS and to match the engine's sine sign `sin(delayed_j − θ_i)` at `:833-835` | A sign flip, or a delivered verdict that does not match its own quoted Lean |
| C3 M14 | MIRRORS (conditional) on constants `dt=1/100`, `γ=3/200`, `a=1`, `q=3/2`, `δ=1/20`, `ε=1e-12`, `cap=19/30` | A wrong constant, or exact-vs-float64 conflated |
| C4 ledger | 0 file-level, 0 literal-name for the three modules; overlaps recorded separately | A SUPPORT resting on overlap |
| C5 process | `3fb7002` prediction-only; all changes in the worker's folder | A path outside it |

## NOT BLIND list (honest and complete)

Written at commit time. Everything seen before this commit:

- **My own prior work this session:** both earlier check jobs, my tools, `CAPABILITY_AND_LIMITS.md`, and the two "can we run Lean" files.
- `audit_inbox/Arena_Integrator_02/Lead Direction/2026-12-05_DIRECTION-02_matrix-gate-trajectory.md` — **read in full** (it is the direction under test, which DIRECTION-01's method requires; it states the Lead's counts and its own view of M10–M14).
- `audit_inbox/Arena_Integrator_02/Lead Direction/2026-12-05_DIRECTION-01_test-wave4-blind.md` — **not** read.
- **HELD-BACK FILES — what I have actually seen, stated precisely:**
  - **`e546509` (the ACK):** at the very start of this job, before I understood what I was looking at, I ran `git log` on the worker's branch, which printed the one-line commit subject `e546509 Integrator_02: ACK for REVIEW-2 (DIRECTION-02) — corrections N1-N5, add-only`. **I have seen that subject line only. I have not read its contents.** It also told me the ACK is "add-only, corrections N1–N5".
  - **The ACK file is physically present in my working tree** as `audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/2026-12-05_REVIEW-2_ACK_corrections.md`, because my branch base `0883fc5` is exactly the commit that lifted it. I have seen **only its filename** in a directory listing. I have **not** opened it, and will not until my findings are committed.
  - `REVIEW-2_dir02.md`, `REVIEW-2a_timestamp.md`, `DIRECTION-02a_counts-and-timestamp.md`: **filenames only** (from a directory listing). Not opened. Not read.
  - I am told by DIRECTION-02 that the ACK is "corrections N1–N5". That is second-hand and I record it as such.
- **Repo-wide:** `main`'s Lean packages, `lean.yml` (both versions), `check_lean*.sh`, `registry/claims.csv` shape, the briefing, `lean_recovery/LEAN_STATUS.md`.
- **Not seen:** every delivery file in the worker's DIRECTION-02 folder (prediction, three inventories, MIRRORS, LEDGER, PART_C, STATUS); the worker's diff; the pinned masses of `MatrixForm`, `Capacity`, `TrajectoryInvariants`; the engine lines for M10–M14.
- **Blindness caveat:** DIRECTION-02 gives the Lead's counts (12 / 61 / 38) and the Lead's own reading of M10–M14. So agreement between worker and Lead is **weak evidence in my hands**; the genuinely independent parts are my byte-level line/signature checks, my own arithmetic, and my own ledger scan.

## What I will NOT run

Lean (no local toolchain; part (b) CI is a separate, declared dispatch), the engine, any deposited script including the worker's extraction script, `research/lean_gate/` tests, `lean_mutation_check.py`, any axiom check.

## Change log
- 2026-12-05 — initial predeclaration, committed alone, before opening any worker delivery file.
