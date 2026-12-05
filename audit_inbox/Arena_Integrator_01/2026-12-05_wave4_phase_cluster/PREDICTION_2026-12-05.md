# PREDECLARATION_STANDARD — Wave 4 phase cluster

| Field | Predeclaration |
|---|---|
| Question we ultimately care about | How faithfully does the Lean phase-and-coherence model describe the locked engine's coupled dynamics? |
| Claim this work can establish | Source-level inventories of the four named modules and conditional comparisons of five specified Lean and engine expressions at `2c4a460`, not verified whole-engine equivalence. |
| What we assume rather than establish | The locked engine and pinned revision are the reference; identifying Lean indices, parameters, states and real arithmetic with Python inputs and floats requires stated correspondences or assumptions. Reading Lean source is not a Lean build. |
| What would count as progress | An independently checked connection from the actual closed-loop engine states and numerics to the Lean hypotheses, or a concrete discrepancy in a named expression. |
| Strongest sentence we may publish if this passes | At `2c4a460`, the four-module inventory and five specific source comparisons have the reported results and limitations; neither closed-loop phase locking nor float64 or whole-engine equivalence was established. |

**Written:** 2026-12-05T11:23:35Z GMT (`date -u`). Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. This is a supporting source audit, not an answer to the larger question.

## Frozen falsifiers — verbatim from DIRECTION-04

**M5 (input).** DIFFERS if any of these holds for the quoted Lean: (a) the row index `i` is not the **current** phase and the column index `j` is not the **delayed** one (the engine is `θ[:, None] − delayed[None, :]`, `:735-737`); (b) the delayed read is not the oldest slot `history[0]` (that is `θ_{n−D}`, and `θ_0` while `n < D`, `:710-711`, `:730`, `:842-844`); (c) the offset `((ω_i + ω_j)/2)·τ` is missing, has the wrong sign, or uses one `ω` only (`:738`); (d) the input is not `exp(i·dphi)` (modulus 1, `:740`). Qualifications to state, not DIFFERS by themselves: Lean's `d` and `tau` are independent parameters while the engine requires `delay_steps·dt = τ` exactly (`:232-237`); the engine stores **wrapped** phases (`:836-842`) while the Lean delayed read must come from the same trace as the current phase (say which trace each side reads). Observation that would fail it: a quoted Lean expression with the roles of `i`, `j` swapped, a dropped or sign-flipped offset, or a read of `θ_{n−D+1}` or `θ_{n−D−1}`.

**M6 (order, index, start).** DIFFERS if (a) the B-proposal at step `n` reads the coherence **before** the step-`n` EMA update (the engine updates `coherence_acc` in place inside `compute_R` at `:743-745`, then `:779-780` and `:790-794` read that updated R); (b) the EMA at step `n` is not built from θ at step `n` and the oldest history slot at step `n` (`:735-739`, `:730`); (c) the delayed source does not switch on exactly when the delayed slot first changes: the engine's `history[0]` is `θ_0` for `n ≤ D` and first becomes `θ_1` at step `n = D + 1`, so the **increment** of the delayed phase between step `n` and `n + 1` is `0` for `n < D` and `u_{n−D}` (mod `2π`) for `n ≥ D`; (d) the Lean assumes a nonzero start accumulator and presents the result as the engine's (the engine starts at zero, `:708`; a Lean free `C0` is a generalisation, say so). Observation: a quoted index (`n` versus `n + 1`), an `if n < d` threshold off by one, or a B-proposal that reads `C n` where the engine reads the updated value.

**M7 (reported R and drive).** DIFFERS if (a) the Lean `reported` is not the average of the two directed **moduli** off the diagonal (the engine is abs first, then symmetrise, `:748-749`; modulus of the average of the two entries is a different quantity, and a one-sided `‖C i j‖` is a different quantity); (b) the diagonal is not `0` (`:750`); (c) the drive is not `(η + μ)·R − μ` (`:790-794`, with `R_driver = R_physical` when `shuffle_driver` is false, `:780`). Not covered is not DIFFERS: say plainly that `shuffle_driver`, the clip at 0, the symmetrise of B and the projection are outside these four modules unless you find otherwise. Observation: a quoted `reported` that is not abs-then-symmetrise, a nonzero diagonal, or a drive that differs from `(η + μ)R − μ`.

**M8 (engine α).** DIFFERS if the Lean `α` is not `exp(−dt / T_window)` with `dt = 1/100` (`:64`), `T_window = 25 / mean ω` (`:84-85`, `:335`) and `mean ω` the mean of the 12 listed values (`:66-71`); in particular if it uses the **rounded** `17.5` of the module docstring (`:18`), or a mean-`ω` numerator other than the exact one. Qualification to state: the Lean value is an exact real, the engine's `FROZEN_ALPHA` (`:86`) is a float64; the Lean theorem cannot say the two are equal. Observation: a quoted `alphaE` whose constants, run through exact arithmetic, do not reproduce `exp(−dt / T_window)`.

**M9 (increment).** DIFFERS if, for any quoted Lean definition of the increment, (a) the coupling is not `Σ_j B_ij sin(θ_j(t−τ) − θ_i)`, that is the sign or the roles of `i`, `j` are exchanged (`:833-835`); (b) the `B` used is not the **post-projection** `state.B` (`:823`); (c) the increment is not `dt·(ω_i + coupling_i)` (`:836-839`). If no Lean declaration defines the increment, NOT CONNECTED, and a theorem that holds for an arbitrary `u` must not be described as a statement about the engine's `u`.

## Predictions and kill/survive rules — NOT BLIND

These are expectations, not independently checked results. The Lead supplied module names and sizes, 12 private counts, blob IDs, engine line numbers, orientation facts and no-hit quick-grep expectation; the direction also supplies the falsifiers and names candidate declarations. Earlier Wave 3 work already read portions of `PhaseCoherence.lean` and `PhaseIncrement.lean`, including `coherenceStep`, `coherenceTrace`, `wrapPhase` and `phaseTrace`, and read engine update/EMA/history excerpts. These previous observations also make the relevant predictions NOT BLIND. For Wave 4 I have not reopened the four modules, ledger or engine before this commit.

| Question | Predicted verdict | KILL / SURVIVE observation |
|---|---|---|
| M5 input | MIRRORS conditionally | KILL if the cited input has wrong current/delayed indices, offset, slot or phasor; SURVIVE only if those expressions match with representation and numeric qualifications. |
| M6 order | MIRRORS conditionally | KILL if a claimed integrated step feeds stale coherence to B or uses wrong source-switch index/start; SURVIVE only to the extent the quoted connections model the order. |
| M7 reported R/drive | MIRRORS conditionally | KILL if a quoted default-path expression averages complex values before modulus, has nonzero diagonal, or has the wrong drive; SURVIVE with unmodelled branches clearly delimited. |
| M8 alpha | MIRRORS conditionally | KILL if a purported fixed alpha uses a different mean, time window or rounded 17.5; SURVIVE if exact rational arithmetic matches, while separating real and float64. |
| M9 increment | NOT CONNECTED | KILL this prediction if a declaration defines the actual coupling-dependent phase increment and links it to the post-projection B state; SURVIVE if the quoted phase model takes u as an external input and no such linkage is found in the stated search scope. |

Counts predicted at `2c4a460` (from the Lead, not independently counted):

| Module | theorems/lemmas including private | private | def |
|---|---:|---:|---:|
| PhaseIncrement | 6 | 0 | 5 |
| PhaseCoherence | 50 | 5 | 14 |
| CoherenceMotion | 43 | 7 | 9 |
| FrequencyLock | 21 | 0 | 3 |
| Total @ `2c4a460` | 120 | 12 | 31 |

Inventory KILL: a comment-stripped, source-checked count or kind/modifier differs from any table cell, or the mechanically quoted statements fail to match the pinned blobs. SURVIVE: independent extraction and source comparisons match; neither outcome is a Lean build.

Ledger predictions at `2c4a460`: file-level **0 SUPPORT / 0 CAVEAT / 120 NONE**; literal theorem-name rule **0 / 0 / 120**; prose-described **0 / 0 / 120**, low confidence because indirect descriptions can overlap without citations. The Lead supplied the quick-grep expectation and candidate rows. Search all fields of all rows, state exact terms and keep collisions and ambiguous prose separate. Each prediction is **NOT BLIND**.

No engine execution, Lean build, axiom check, deposited script, CI log or test execution; all are **NOT RUN**. Unexplained observations are **UNEXPLAINED**. No registry edits, new theorems, research or PR. Stop after Parts A and B.
