# AIC02 predeclaration — check of Arena_Integrator_01 Wave 4 (phase cluster)

**Agent:** Arena_Integrator_Checker_02 (AIC02).
**Date/time:** written 2026-12-05; exact stamp is in the commit message, from `date -u`.
**Worker under check:** Arena_Integrator_01, branch `arena/d4a487cc-aiefs`, folder `audit_inbox/Arena_Integrator_01/2026-12-05_wave4_phase_cluster/`.
**Pin:** `main` `2c4a460`; engine `aief_experiment_engine_v1.py` sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`.

**This file is a predeclaration only. No worker file has been opened when it is committed.** It fixes in advance what I will check and what I would count as a disagreement, so the verdict cannot drift to fit what I find.

## PREDECLARATION_STANDARD block

| Field | Value |
|---|---|
| Question we ultimately care about | Does the Lean gate package actually model the locked engine's phase / coherence / weight dynamics, or only unrelated facts wearing similar names? Wave 4 (the phase cluster) is one step of that larger question. |
| Claim this work can establish | Whether Integrator_01's Wave 4 delivery reported the four modules' declaration counts, line references and M5–M9 mirror verdicts **accurately against the pinned source** — i.e. whether its own numbers and citations are right. It says nothing about whether the delivery is scientifically adequate, or whether the Lean proves anything worth having. |
| What we assume rather than establish | (i) `main` `2c4a460` and the engine sha are the intended pin; (ii) `git show 2c4a460:<path>` gives the bytes both sides should be reading; (iii) my own extraction is correct — if it is wrong, this whole check is wrong in the same direction; (iv) a green CI job is the only proof-pass evidence available to me, because I cannot compile Lean locally. |
| What would count as progress on the larger question | A mirror verdict (MIRRORS for M5–M9) that survives my own falsifier application, cited to exact Lean `file:line` and engine `file:line`, and reproducible from the pinned bytes. |
| Strongest sentence we may publish if this passes | "Against the pinned bytes at `2c4a460`, AIC02 found no disagreements with Integrator_01's stated Wave 4 counts, line references and M5–M9 verdicts, on the checks listed below; it did not compile Lean, run the engine, run any deposited script, or assess scientific adequacy." |

## What I will check, and the disagreement condition for each

I will check exactly these. Anything else I notice gets its own numbered item only if it is checkable from the pinned bytes.

### C1 — Declaration counts (direction item (b))
Extract from `git show 2c4a460:lean/AIEFGateCore/AIEFGateCore/<Module>.lean`, by my own comment-stripped scan: theorems + lemmas (reporting `theorem` vs `lemma` separately), private count, and `def` count, for PhaseIncrement, PhaseCoherence, CoherenceMotion, FrequencyLock.

**Disagreement if:** any count differs from the worker's inventory or from the direction's (6 / 50 / 43 / 21; private 0 / 5 / 7 / 0; `def` 5 / 14 / 9 / 3), or if a private declaration is omitted from the inventory.

### C2 — Line references (direction item (b))
Every `file:line` the worker cites for a declaration must be the line of that declaration's name in the pinned blob (1-based).

**Disagreement if:** a cited line does not land on that declaration, is off by one or more, or a cited `file:line` does not exist.

### C3 — Mirrors M5–M9 (direction item (c))
For each of M5–M9 I will read the Lean declaration(s) and engine lines at the pin, apply the falsifier below, and compare my verdict with the worker's.

**Disagreement if:** a verdict (MIRRORS / DIFFERS / NOT CONNECTED) differs from mine, a stated caveat is omitted where the falsifier requires it, or a quoted expression does not match the pinned text (including swapped `i`/`j`, a dropped or sign-flipped offset, a wrong index, or a wrong `α` constant).

### C4 — Ledger calls (direction item (d))
Apply the strict same-fact standard: a row supports a theorem only if it is the **same fact**, not topical overlap.

**Disagreement if:** an overlap-only call is presented as same-fact, or a SUPPORT / CAVEAT call is contradicted by the row's own text.

### C5 — Process (direction item (e))
**Disagreement if:** the first worker commit is not prediction-only, a worker change touches a path outside `audit_inbox/Arena_Integrator_01/`, or a claimed `date -u` timestamp contradicts the commit's actual time.

## Falsifiers, copied verbatim from DIRECTION-04

A falsifier is what makes DIFFERS (or, where stated, a failed MIRRORS) possible. A "MIRRORS (conditional)" that cannot fail is not enough. NOT CONNECTED stays available when no Lean declaration models the cited lines. Lean being exact-real and the engine float64 is a qualification to state, never by itself a reason to flip a verdict.

**M5 (input).** DIFFERS if any of these holds for the quoted Lean: (a) the row index `i` is not the **current** phase and the column index `j` is not the **delayed** one (the engine is `θ[:, None] − delayed[None, :]`, `:735-737`); (b) the delayed read is not the oldest slot `history[0]` (that is `θ_{n−D}`, and `θ_0` while `n < D`, `:710-711`, `:730`, `:842-844`); (c) the offset `((ω_i + ω_j)/2)·τ` is missing, has the wrong sign, or uses one `ω` only (`:738`); (d) the input is not `exp(i·dphi)` (modulus 1, `:740`). Qualifications to state, not DIFFERS by themselves: Lean's `d` and `tau` are independent parameters while the engine requires `delay_steps·dt = τ` exactly (`:232-237`); the engine stores **wrapped** phases (`:836-842`) while the Lean delayed read must come from the same trace as the current phase (say which trace each side reads). Observation that would fail it: a quoted Lean expression with the roles of `i`, `j` swapped, a dropped or sign-flipped offset, or a read of `θ_{n−D+1}` or `θ_{n−D−1}`.

**M6 (order, index, start).** DIFFERS if (a) the B-proposal at step `n` reads the coherence **before** the step-`n` EMA update (the engine updates `coherence_acc` in place inside `compute_R` at `:743-745`, then `:779-780` and `:790-794` read that updated R); (b) the EMA at step `n` is not built from θ at step `n` and the oldest history slot at step `n` (`:735-739`, `:730`); (c) the delayed source does not switch on exactly when the delayed slot first changes: the engine's `history[0]` is `θ_0` for `n ≤ D` and first becomes `θ_1` at step `n = D + 1`, so the **increment** of the delayed phase between step `n` and `n + 1` is `0` for `n < D` and `u_{n−D}` (mod `2π`) for `n ≥ D`; (d) the Lean assumes a nonzero start accumulator and presents the result as the engine's (the engine starts at zero, `:708`; a Lean free `C0` is a generalisation, say so). Observation: a quoted index (`n` versus `n + 1`), an `if n < d` threshold off by one, or a B-proposal that reads `C n` where the engine reads the updated value.

**M7 (reported R and drive).** DIFFERS if (a) the Lean `reported` is not the average of the two directed **moduli** off the diagonal (the engine is abs first, then symmetrise, `:748-749`; modulus of the average of the two entries is a different quantity, and a one-sided `‖C i j‖` is a different quantity); (b) the diagonal is not `0` (`:750`); (c) the drive is not `(η + μ)·R − μ` (`:790-794`, with `R_driver = R_physical` when `shuffle_driver` is false, `:780`). Not covered is not DIFFERS: say plainly that `shuffle_driver`, the clip at 0, the symmetrise of B and the projection are outside these four modules unless you find otherwise. Observation: a quoted `reported` that is not abs-then-symmetrise, a nonzero diagonal, or a drive that differs from `(η + μ)R − μ`.

**M8 (engine α).** DIFFERS if the Lean `α` is not `exp(−dt / T_window)` with `dt = 1/100` (`:64`), `T_window = 25 / mean ω` (`:84-85`, `:335`) and `mean ω` the mean of the 12 listed values (`:66-71`); in particular if it uses the **rounded** `17.5` of the module docstring (`:18`), or a mean-`ω` numerator other than the exact one. Qualification to state: the Lean value is an exact real, the engine's `FROZEN_ALPHA` (`:86`) is a float64; the Lean theorem cannot say the two are equal. Observation: a quoted `alphaE` whose constants, run through exact arithmetic, do not reproduce `exp(−dt / T_window)`.

**M9 (increment).** DIFFERS if, for any quoted Lean definition of the increment, (a) the coupling is not `Σ_j B_ij sin(θ_j(t−τ) − θ_i)`, that is the sign or the roles of `i`, `j` are exchanged (`:833-835`); (b) the `B` used is not the **post-projection** `state.B` (`:823`); (c) the increment is not `dt·(ω_i + coupling_i)` (`:836-839`). If no Lean declaration defines the increment, NOT CONNECTED, and a theorem that holds for an arbitrary `u` must not be described as a statement about the engine's `u`.

## My predicted results (written before opening the worker's delivery)

This is a prediction, not a hedge; it is wrong if the worker's numbers differ.

| Item | My prediction | What would falsify it |
|---|---|---|
| C1 counts | Match the direction exactly: 6 / 50 / 43 / 21 theorems, 0 / 5 / 7 / 0 private, 5 / 14 / 9 / 3 `def`, 120 total | Any mismatch, or a `lemma` where the direction claims all `theorem` |
| C2 lines | All worker line refs land on the named declaration | One off-by-one |
| C3 M5 | MIRRORS (conditional): `PhaseCoherence.coherenceInput` / `input_engine_convention` model `exp(i·dphi)` with current-row / delayed-column and the `((ω_i+ω_j)/2)τ` offset | A swapped index or missing offset in the quoted Lean |
| C3 M6 | MIRRORS (conditional); the direction itself supplies the index convention, and warns the `n < D` threshold is where it usually breaks | A B-proposal reading pre-update `R`, or an `if n < d` off by one |
| C3 M7 | MIRRORS (conditional): `reported` is abs-then-symmetrise with zero diagonal, drive `(η+μ)R − μ` | `reported` defined as modulus-of-average, or a nonzero diagonal |
| C3 M8 | **The item I expect to disagree on.** `alphaE` must equal `exp(−dt/T_window)` with `dt = 1/100` and `mean ω = 857/600` exactly (not the rounded `17.5`). This is where a subtle constant error would hide | A quoted `alphaE` that reproduces `exp(−dt/17.5)`, or any `mean ω ≠ 857/600` |
| C3 M9 | MIRRORS (conditional) on the sine sign `sin(θ_j(t−τ) − θ_i)`; NOT CONNECTED if no Lean defines the increment | Sign flipped to `θ_i − θ_j` |
| C4 ledger | File-level 0, literal-name 0 (consistent with the Lead's grep); prose overlap recorded separately and **not** counted as coverage | A claimed SUPPORT resting on overlap alone |
| C5 process | Prediction commit `ce14cd4` is prediction-only; all changes inside the worker's folder | A `.lean` / engine / registry path in the worker's diff |

## NOT BLIND list (honest and complete)

Everything I had seen before this commit:

- My own earlier work this session (`CAPABILITY_AND_LIMITS.md`, the two "can we run Lean" files, my tools). Not worker material.
- The repo generally: `main`'s four Lean packages, `check_lean*.sh`, `lean.yml`, the presence of `registry/claims.csv`, the briefing (`STATE.md`, `README.md`), `lean_recovery/LEAN_STATUS.md`.
- `audit_inbox/Arena_Integrator_01/Lead Direction/2026-12-05_DIRECTION-04_phase-cluster.md` — read in full. **`2026-12-05_DIRECTION-04a_correction.md` is not yet read**; I have only DIRECTION-01's statement that FrequencyLock `#print axioms` is 20 lines at 335–354.
- `audit_inbox/Arena_Integrator_Checker_02/Lead Direction/2026-12-05_DIRECTION-01_check-int01-wave4.md` — my assignment, read in full.
- `briefing/PREDECLARATION_STANDARD.md` — read in full.
- **Not seen:** any file in `audit_inbox/Arena_Integrator_01/2026-12-05_wave4_phase_cluster/`; the worker's prediction; the worker's inventories, MIRRORS or LEDGER files; the worker's branch diff; the bodies of the four module `.lean` files; the engine lines.
- **Blindness caveat, stated plainly:** DIRECTION-04 was written by the Lead and contains the Lead's own counts (6 / 50 / 43 / 21; private 0 / 5 / 7 / 0; `def` 5 / 14 / 9 / 3) and the Lead's own view of M5–M9. I have read it. So my C1 prediction is **not independent of the Lead** — it is a prediction that the worker agrees with the Lead. Agreement between worker and Lead is therefore **weak evidence in my hands**, and I will say so in the STATUS.
- The Lead's DIRECTION-01 also told me the counts and the engine sha before I started. That is the same caveat.

## What I will NOT run

Lean (no local toolchain — see `CAPABILITY_AND_LIMITS.md`); any CI job unless I state it separately and cite the run id; the engine; any deposited script, including the worker's extraction script; the `research/lean_gate/` tests and mutation scripts. Counts and line numbers come from my own scan of the pinned bytes.

## Change log
- 2026-12-05 — initial predeclaration, committed alone, before opening any worker file.
