# Part A — `WeightUpdate.lean` (**57** top-level declarations, 0 private)

- **Subject:** `main` `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean` (693 lines)
- **Extraction:** **57** declarations, **0 private**; `#print axioms` lines NOT RUN
- **Ledger search:** all 13 fields of `claims.csv` @ `f1ea145` (80 rows); scope shown as **(13F)** —
  `evidence_files/parta_weightupdate_search.txt`
- **Not run:** Lean, `lake`, the engine.

> **Count correction (found while writing this file).** The working figure of 59 for this file was **wrong**: a
> line-start `theorem` scan also matches two *docstring* lines whose text begins with the word "theorem" —
> `WeightUpdate.lean:652` ("theorem (`L = Si = Sj = 1/1000`) yet ends below `B_c`. -/") and `:669`
> ("theorem (`U = 1/25`) yet ends above `B_c`. -/"), both wrapped continuation lines of the docstrings for
> `false_on_no_gap` and `false_off_no_gap`. The real count is **57**. See the corrected totals in
> `STATUS_2026-12-05.md`.

**Headline: 2 CAVEAT ONLY, 6 CAVEAT ONLY (same rows, second route), 49 NONE.** The two rows that touch this file are
`RES-FREEZE-GATED` — whose caveat names it outright: *"Lean coverage is partial: … plus the Lemma 1 upper sandwich
of the proposal row sum and per-edge exists-N OFF/ON on that step (WeightUpdate.lean; the hypotheses on D are
infinite-tail bands the engine is not shown to meet)"* — and `LEAN-FREEZE-CORE`, whose statement uses the names
`edge_eventually_off` / `edge_eventually_on` but pins `lean/AIEFFreezeCore/.../FreezeCore.lean`, not this file.
Neither row lists the Lean file in `supporting_artifacts`, and `RES-FREEZE-GATED` is Exploratory / Conditional
theorem. So the declarations are **named in the ledger but not evidenced by it**: CAVEAT ONLY, not SUPPORT.

Nothing in any row mentions the **gate-factor floor** (`edgeFloor`, `stepM_factor_lower`), the **exact ON-certificate
threshold** `Sstar = 18999999991/90000000000`, or the `trajectory_*` invariants. Those are NONE.

---

## A. Proposal, row sandwich, gate factor (18)

### 1. `pdrive_nonneg` — line 111
```lean
theorem pdrive_nonneg (D : V → V → ℝ) (i j : V) : 0 ≤ pdrive D i j
```
- **Says:** the positive part of a drive entry is non-negative. **Does NOT say:** nothing about `D`'s sign.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 2. `pdriveRow_nonneg` — line 116
```lean
theorem pdriveRow_nonneg (D : V → V → ℝ) (i : V) : 0 ≤ pdriveRow D i
```
- **Says:** the positive-drive row sum is non-negative. **Does NOT say:** nothing about its size.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 3. `preM_eq_affine` — line 120
```lean
theorem preM_eq_affine (D Bm : V → V → ℝ) (i j : V) :
    preM p D Bm i j = (1 - p.γ * p.dt) * Bm i j + p.dt * D i j
```
- **Says:** the pre-gate map is the affine contraction. **Does NOT say:** nothing about the clip or the gate.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 4. `symM_eq_clip` — line 126
```lean
theorem symM_eq_clip (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) {i j : V} (hij : i ≠ j) :
    symM p D Bm i j = max 0 ((1 - p.γ * p.dt) * Bm i j + p.dt * D i j)
```
- **Says:** off the diagonal, on symmetric state and drive, the symmetrised proposal is the clipped affine map.
  **Does NOT say:** nothing about the diagonal, where the symmetrisation averages the two entries.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 5. `symM_eq_source_proposal` — line 139
```lean
theorem symM_eq_source_proposal (hγ : p.γ ≠ 0) (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) {i j : V} (hij : i ≠ j) :
    symM p D Bm i j =
      max 0 ((1 - p.γ * p.dt) * Bm i j + (p.γ * p.dt) * (D i j / p.γ))
```
- **Says:** the same map in the source's own notation `max 0 ((1−h)B + h·u)`, `u = D/γ`, so the Lean and paper
  forms are the same object (`γ ≠ 0` needed to write `u`).
- **Does NOT say:** nothing when `γ = 0`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 6. `symM_entry_upper` — line 148
```lean
theorem symM_entry_upper (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1)
    (hB0 : ∀ i j, 0 ≤ Bm i j) (i j : V) :
    symM p D Bm i j ≤ (1 - p.γ * p.dt) * Bm i j + p.dt * pdrive D i j
```
- **Says:** an entry-level sandwich of the clipped proposal by the affine map with the *positive part* of the drive.
- **Does NOT say:** nothing for `γ·dt > 1` (refuted in §38).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 7. `rowM_le_upper` — line 164 — **Lemma 1, upper sandwich**
```lean
theorem rowM_le_upper (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1)
    (hB0 : ∀ i j, 0 ≤ Bm i j) (i : V) :
    rowM p D Bm i ≤ (1 - p.γ * p.dt) * rowS Bm i + p.dt * pdriveRow D i
```
- **Says:** the *formal statement of Lemma 1's upper sandwich*, summed over the row.
- **Does NOT say:** nothing about the lower sandwich, and nothing about whether the engine's drive satisfies any
  bound — the row `RES-FREEZE-GATED` warns exactly that the `D` hypotheses here are infinite-tail bands.
- **Ledger:** CAVEAT ONLY — named in `RES-FREEZE-GATED.scope_boundary_and_caveat` ("the Lemma 1 upper sandwich of
  the proposal row sum … (WeightUpdate.lean)"), which is Exploratory / Conditional theorem with
  `supporting_artifacts` = `research/freezing/REPORT.md` etc., not the Lean file. · **Proposal:** see draft row.

### 8. `rowM_le_envelope` — line 176
```lean
theorem rowM_le_envelope (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1)
    (hB0 : ∀ i j, 0 ≤ Bm i j) (hf : ∀ i, rowS Bm i ≤ p.cap) (i : V) {S : ℝ}
    (hS : pdriveRow D i ≤ S) : rowM p D Bm i ≤ envelope p S := by
```
- **Says:** with a feasible state (`rowS ≤ cap`) and drive row sum `≤ S`, the proposal row sum is
  `≤ (1−γdt)·cap + dt·S` — the closed form the gate floor needs.
- **Does NOT say:** nothing about the reverse inequality, and nothing about `S` being small.
- **Ledger:** CAVEAT ONLY (same row, same caveat). · **Proposal:** see draft row.

### 9. `gateM_eq_mul_appliedFactor` — line 187
```lean
theorem gateM_eq_mul_appliedFactor (X : V → V → ℝ) (hd : ∀ i, X i i = 0) (i j : V) :
    gateM p X i j = X i j * appliedFactor p X i j
```
- **Says:** the gate multiplies each entry by one scalar factor (zero diagonal assumed).
- **Does NOT say:** nothing about `GateOn` / `pre_violation` semantics.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 10. `stepM_eq_mul_appliedFactor` — line 197
```lean
theorem stepM_eq_mul_appliedFactor (D Bm : V → V → ℝ) (i j : V) :
    stepM p D Bm i j = symM p D Bm i j * appliedFactor p (symM p D Bm) i j
```
- **Says:** the whole engine step is proposal-then-one-scalar-factor per entry.
- **Does NOT say:** nothing when `X`'s diagonal is non-zero (the `hd` hypothesis is absent here because `gateM`
  carries it).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 11. `stepM_scalar_recurrence` — line 204
```lean
theorem stepM_scalar_recurrence (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) {i j : V} (hij : i ≠ j) :
    stepM p D Bm i j =
      appliedFactor p (symM p D Bm) i j *
        max 0 ((1 - p.γ * p.dt) * Bm i j + p.dt * D i j)
```
- **Says:** one edge of the engine step obeys the scalar recurrence — the bridge every `GronwallEnvelope` and
  `Freeze` result consumes. **Does NOT say:** nothing on the diagonal, and it needs symmetry (§41 shows).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 12. `appliedFactor_le_one` — line 212
```lean
theorem appliedFactor_le_one (X : V → V → ℝ) (i j : V) : appliedFactor p X i j ≤ 1
```
- **Says:** the gate factor never exceeds 1, for any state. **Does NOT say:** nothing about it being positive.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 13. `appliedFactor_nonneg` — line 219
```lean
theorem appliedFactor_nonneg (hp : EngineGate p) {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j)
    (i j : V) : 0 ≤ appliedFactor p X i j
```
- **Says:** on a non-negative state the gate factor is non-negative (needs `EngineGate`). **Does NOT say:** nothing
  for negative states.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 14. `appliedFactor_lower` — line 231
```lean
theorem appliedFactor_lower (hp : EngineGate p) {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j)
    (i j : V) {Mi Mj : ℝ} (hi : rowS X i ≤ Mi) (hj : rowS X j ≤ Mj) :
    scale p (max Mi Mj) ≤ appliedFactor p X i j
```
- **Says:** row-sum bounds give a floor on the gate factor of the edge. **Does NOT say:** nothing without the row
  bounds (§44 refutes that).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 15. `envelope_nonneg` — line 244
```lean
theorem envelope_nonneg (hp : EngineGate p) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1) {S : ℝ}
    (hS : 0 ≤ S) : 0 ≤ envelope p S
```
- **Says:** the envelope is non-negative for non-negative drive bounds. **Does NOT say:** nothing for `S < 0`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 16. `edgeFloor_pos` — line 249
```lean
theorem edgeFloor_pos (hp : EngineGate p) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1) {Si Sj : ℝ}
    (hSi : 0 ≤ Si) : 0 < edgeFloor p Si Sj
```
- **Says:** the gate floor is strictly positive — the `κ > 0` that the ON branch needs.
- **Does NOT say:** nothing about its size.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 17. `edgeFloor_le_one` — line 256
```lean
theorem edgeFloor_le_one (Si Sj : ℝ) : edgeFloor p Si Sj ≤ 1
```
- **Says:** the floor is at most 1, so `κ ≤ λ` is automatic. **Does NOT say:** nothing about sign.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 18. `stepM_factor_lower` — line 262
```lean
theorem stepM_factor_lower (hp : EngineGate p) (hdt : 0 ≤ p.dt) (hh1 : p.γ * p.dt ≤ 1)
    (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i) (hB : ∀ i j, Bm i j = Bm j i)
    (hB0 : ∀ i j, 0 ≤ Bm i j) (hf : ∀ i, rowS Bm i ≤ p.cap) (i j : V) {Si Sj : ℝ}
    (hSi : pdriveRow D i ≤ Si) (hSj : pdriveRow D j ≤ Sj) :
    edgeFloor p Si Sj ≤ appliedFactor p (symM p D Bm) i j
```
- **Says:** the engine's own gate factor, at a feasible state, is bounded below by `edgeFloor` — the link from the
  abstract `κ` of the freezing theorem to the engine's `scale`.
- **Does NOT say:** nothing about the *upper* side, and nothing about `D`'s tails beyond the two row bounds.
- **Ledger:** NONE (13F) · **Proposal:** draft row.

## B. Trajectory invariants (6)

### 19. `good_step` — line 279
```lean
theorem good_step (hp : EngineGate p) (D Bm : V → V → ℝ) : Good p (stepM p D Bm)
```
- **Says:** one engine step from **any** state lands in `Good` (non-negative, symmetric, zero diagonal, feasible).
- **Does NOT say:** nothing about the size of the step, and nothing about `D`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 20. `trajectory_symmetric` — line 286
```lean
theorem trajectory_symmetric (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hB0 : ∀ i j, B 0 i j = B 0 j i) : ∀ n i j, B n i j = B n j i
```
- **Says:** symmetry propagates if the start is symmetric. **Does NOT say:** nothing without the start hypothesis
  (§46 refutes it).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 21. `trajectory_zero_diag` — line 294
```lean
theorem trajectory_zero_diag (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hB0 : ∀ i, B 0 i i = 0) : ∀ n i, B n i i = 0
```
- **Says:** a zero diagonal propagates. **Does NOT say:** nothing without the start hypothesis (§47).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 22. `trajectory_nonneg` — line 302
```lean
theorem trajectory_nonneg (hp : EngineGate p) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hB0 : ∀ i j, 0 ≤ B 0 i j) : ∀ n i j, 0 ≤ B n i j
```
- **Says:** non-negativity propagates. **Does NOT say:** nothing without the start hypothesis (§48).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 23. `trajectory_feasible_from_first` — line 310
```lean
theorem trajectory_feasible_from_first (hp : EngineGate p)
    (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n)) : ∀ n i, rowS (B (n + 1)) i ≤ p.cap
```
- **Says:** feasibility holds from the **first** step on, with **no** hypothesis on `B 0` — the Lean form of the
  paper's "the engine init satisfies it only at the production config" worry.
- **Does NOT say:** nothing about `B 0` itself.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 24. `trajectory_good_of_start` — line 315
```lean
theorem trajectory_good_of_start (hp : EngineGate p) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (T : ℕ) (hstart : Good p (B 0) ∨ 1 ≤ T) : ∀ n, T ≤ n → Good p (B n)
```
- **Says:** `Good` holds from `T` on if the start is `Good` **or** `T ≥ 1` — the `T ≥ 1` disjunction the paper's
  Lemma 1 and Thms 2–3 carry.
- **Does NOT say:** nothing at `T = 0` from a non-`Good` start (§49).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

## C. Per-edge freezing on the engine step (4)

### 25. `edge_eventually_off_from` — line 329
```lean
theorem edge_eventually_off_from (hp : EngineGate p) (hdt : 0 < p.dt) (hh1 : p.γ * p.dt < 1)
    (hγ : 0 < p.γ) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hDs : ∀ n i j, D n i j = D n j i) (T : ℕ) (hstart : Good p (B 0) ∨ 1 ≤ T)
    (i j : V) (hij : i ≠ j) (U Bc : ℝ) (hu : ∀ n, D (T + n) i j ≤ U) (hU0 : 0 ≤ U)
    (hUc : U < p.γ * Bc) : ∃ N, ∀ n ≥ N, B (T + n) i j < Bc
```
- **Says:** the OFF branch on the engine step, from `T`, with fixed-point margin `U/γ < B_c`.
- **Does NOT say:** nothing about `B 0` (that is the disjunction), and nothing explicit about `N`.
- **Ledger:** CAVEAT ONLY — the *name* appears in `LEAN-FREEZE-CORE.statement`, which however pins
  `lean/AIEFFreezeCore/AIEFFreezeCore/FreezeCore.lean`; and `RES-FREEZE-GATED` caveat names "per-edge exists-N
  OFF/ON on that step (WeightUpdate.lean)". Neither lists this file in `supporting_artifacts`.
- **Proposal:** NOTE ONLY (see draft row).

### 26. `edge_eventually_on_from` — line 349
```lean
theorem edge_eventually_on_from (hp : EngineGate p) (hdt : 0 < p.dt) (hh1 : p.γ * p.dt < 1)
    (hγ : 0 < p.γ) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hDs : ∀ n i j, D n i j = D n j i) (T : ℕ) (hstart : Good p (B 0) ∨ 1 ≤ T)
    (i j : V) (hij : i ≠ j) (Si Sj L Bc : ℝ)
    (hSi : ∀ n, pdriveRow (D (T + n)) i ≤ Si) (hSj : ∀ n, pdriveRow (D (T + n)) j ≤ Sj)
    (hL : ∀ n, L ≤ D (T + n) i j) (hL0 : 0 ≤ L)
    (hgap : Bc < edgeFloor p Si Sj * (p.dt * L) / (1 - edgeFloor p Si Sj * (1 - p.γ * p.dt))) :
    ∃ N, ∀ n ≥ N, Bc < B (T + n) i j
```
- **Says:** the ON branch on the engine step, with the explicit gap inequality in terms of `edgeFloor` — so the
  abstract `κ` is the engine's own gate floor, not an assumed parameter.
- **Does NOT say:** nothing when the drive rows are unbounded, and nothing about `N`.
- **Ledger:** CAVEAT ONLY (same rows, same reasoning as §25). · **Proposal:** NOTE ONLY.

### 27. `edge_eventually_off` — line 374
```lean
theorem edge_eventually_off (hp : EngineGate p) (hdt : 0 < p.dt) (hh1 : p.γ * p.dt < 1)
    (hγ : 0 < p.γ) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hDs : ∀ n i j, D n i j = D n j i)
    (i j : V) (hij : i ≠ j) (U Bc : ℝ) (hu : ∀ n, D n i j ≤ U) (hU0 : 0 ≤ U)
    (hUc : U < p.γ * Bc) : ∃ N, ∀ n ≥ N, B n i j < Bc
```
- **Says:** OFF from `n = 0`, no hypothesis on `B 0`.
- **Does NOT say:** nothing about `N`'s value.
- **Ledger:** CAVEAT ONLY (as §25). · **Proposal:** NOTE ONLY.

### 28. `edge_eventually_on` — line 387
```lean
theorem edge_eventually_on (hp : EngineGate p) (hdt : 0 < p.dt) (hh1 : p.γ * p.dt < 1)
    (hγ : 0 < p.γ) (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n))
    (hDs : ∀ n i j, D n i j = D n j i)
    (i j : V) (hij : i ≠ j) (Si Sj L Bc : ℝ)
    (hSi : ∀ n, pdriveRow (D n) i ≤ Si) (hSj : ∀ n, pdriveRow (D n) j ≤ Sj)
    (hL : ∀ n, L ≤ D n i j) (hL0 : 0 ≤ L)
    (hgap : Bc < edgeFloor p Si Sj * (p.dt * L) / (1 - edgeFloor p Si Sj * (1 - p.γ * p.dt))) :
    ∃ N, ∀ n ≥ N, Bc < B n i j
```
- **Says:** ON from `n = 0` — and, per its own docstring, **without** the source's initial-feasibility hypothesis,
  which it calls redundant.
- **Does NOT say:** nothing when the gap fails (§53/§54 show the gap is needed, not decorative).
- **Ledger:** CAVEAT ONLY (as §25). · **Proposal:** NOTE ONLY.

## D. Exact ON-certificate threshold at the frozen parameters (8)

### 29. `onGap_of_ge` — line 420
```lean
theorem onGap_of_ge (S : ℝ) (hS0 : 0 ≤ S) (hS : pE.cap ≤ envelope pE S + pE.ε) :
    onGap S = pE.cap * (pE.dt * (1 / 25)) / (pE.dt * S + pE.ε)
```
- **Says:** in the regime where the envelope stays above `cap − ε`, the ON gap takes the closed form.
- **Does NOT say:** nothing in the other regime (§30).
- **Ledger:** NONE (13F) · **Proposal:** draft row.

### 30. `onGap_of_lt` — line 438
```lean
theorem onGap_of_lt (S : ℝ) (hS0 : 0 ≤ S) (hS : envelope pE S + pE.ε < pE.cap) :
    onGap S = 8 / 3
```
- **Says:** in the other regime the gap is the saturated `8/3`. **Does NOT say:** nothing at the boundary.
- **Ledger:** NONE (13F) · **Proposal:** draft row.

### 31. `onGap_iff` — line 451
```lean
theorem onGap_iff (S : ℝ) (hS0 : 0 ≤ S) : 3 / 25 < onGap S ↔ S < Sstar
```
- **Says:** **an exact threshold** `Sstar = 18999999991/90000000000 = 0.2111…` for the ON hypothesis at the frozen
  parameters with `B_c = 3/25`, `L = 1/25`.
- **Does NOT say:** nothing about any other `B_c` or `L`, and nothing about whether the engine's drive stays under
  `Sstar`.
- **Ledger:** NONE (13F) — no row states any threshold for ON. · **Proposal:** draft row.

### 32. `onGap_N12_fails` — line 472
```lean
theorem onGap_N12_fails : ¬ 3 / 25 < onGap (11 / 25)
```
- **Says:** at `N = 12` the coarse envelope `S = 11/25` does **not** meet the ON hypothesis — a statement about the
  hypothesis only (the docstring says so explicitly).
- **Does NOT say:** nothing about ON failing on the 12-node instance.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 33. `onGap_N12_value` — line 476
```lean
theorem onGap_N12_value : 575 / 10000 < onGap (11 / 25) ∧ onGap (11 / 25) < 576 / 10000
```
- **Says:** the bracket `0.0575 < onGap(11/25) < 0.0576`. **Does NOT say:** nothing beyond the bracket.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 34. `onGap_five_neighbours` — line 481
```lean
theorem onGap_five_neighbours : 3 / 25 < onGap (5 / 25)
```
- **Says:** five maximally driven neighbours still satisfy the ON hypothesis. **Does NOT say:** nothing about ON for
  a real 5-neighbour instance.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 35. `onGap_six_neighbours_fail` — line 486
```lean
theorem onGap_six_neighbours_fail : ¬ 3 / 25 < onGap (6 / 25)
```
- **Says:** six maximally driven neighbours do not. **Does NOT say:** nothing about what happens then.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 36. `false_gap_at_threshold` — line 491
```lean
theorem false_gap_at_threshold : ¬ 3 / 25 < onGap Sstar
```
- **Says:** the strict inequality fails **at** `Sstar` — the threshold is not attained.
- **Does NOT say:** nothing about openness of the interval above it.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

## E. Witnesses and negations on `Fin 2` (21)

All **57**-file verdicts are already stated; the ledger column below is **(13F)** scoped for every row.

### 37. `pdriveRow_Xo` — line 512
`theorem pdriveRow_Xo {a : ℝ} (ha : 0 ≤ a) (i : Fin 2) : pdriveRow (Xo a) i = a`
- **Says:** the test drive's positive row sum is exactly `a`. **Does NOT say:** nothing general. NONE · NOTE ONLY.

### 38. `false_rowM_upper_no_hh1` — line 516
```lean
theorem false_rowM_upper_no_hh1 :
    ¬ rowM pH (Xo 0) (Xo 1) 0 ≤
      (1 - pH.γ * pH.dt) * rowS (Xo 1) 0 + pH.dt * pdriveRow (Xo 0) 0
```
- **Says:** `γ·dt ≤ 1` is needed for the row sandwich (here `γ·dt = 2`). NONE · NOTE ONLY.

### 39. `symM_pE_Xn` — line 526
```lean
theorem symM_pE_Xn : symM pE (Xo 0) Xn = fun i j => if i = j then 0 else 99985 / 2000000
```
- **Says:** from a non-symmetric start the symmetrised proposal is a specific constant matrix. NONE · NOTE ONLY.

### 40. `not_gateOn_symM_Xn` — line 530
`theorem not_gateOn_symM_Xn : ¬ GateOnX pE (symM pE (Xo 0) Xn)`
- **Says:** that matrix is outside the gate. NONE · NOTE ONLY.

### 41. `false_recurrence_no_symm` — line 536
```lean
theorem false_recurrence_no_symm :
    ¬ stepM pE (Xo 0) Xn 0 1 =
      appliedFactor pE (symM pE (Xo 0) Xn) 0 1 *
        max 0 ((1 - pE.γ * pE.dt) * Xn 0 1 + pE.dt * Xo 0 0 1)
```
- **Says:** the scalar recurrence (§11) genuinely needs symmetry. NONE · NOTE ONLY.

### 42. `Xr_nonneg` — line 553
`theorem Xr_nonneg (i j : Fin 2) : 0 ≤ Xr i j`
- **Says:** the witness for the row-bound negation is non-negative. NONE · NOTE ONLY.

### 43. `gateOn_Xr` — line 556
`theorem gateOn_Xr : GateOnX pE Xr`
- **Says:** it is nevertheless inside the gate (row `0` sums to `1 > cap`). NONE · NOTE ONLY.

### 44. `false_factor_lower_no_rowbound` — line 561
```lean
theorem false_factor_lower_no_rowbound :
    ¬ scale pE (max 0 0) ≤ appliedFactor pE Xr 0 1
```
- **Says:** the row bounds in §14 cannot be dropped. NONE · NOTE ONLY.

### 45. `false_factor_lower_no_drivebounds` — line 577
```lean
theorem false_factor_lower_no_drivebounds :
    ¬ edgeFloor pE 0 0 ≤ appliedFactor pE (symM pE (Xo 100) (fun _ _ => (0 : ℝ))) 0 1
```
- **Says:** the drive-row bounds in §18 cannot be dropped. NONE · NOTE ONLY.

### 46. `false_trajectory_symmetric_no_start` — line 594
`theorem false_trajectory_symmetric_no_start : ¬ orbit (fun _ => Xo 0) Xn 0 0 1 = orbit (fun _ => Xo 0) Xn 0 1 0`
- **Says:** symmetry (§20) needs its start hypothesis. NONE · NOTE ONLY.

### 47. `false_trajectory_diag_no_start` — line 600
`theorem false_trajectory_diag_no_start : ¬ orbit (fun _ => Xo 0) (fun _ _ => 1) 0 0 0 = 0`
- **Says:** the zero diagonal (§21) needs its start hypothesis. NONE · NOTE ONLY.

### 48. `false_trajectory_nonneg_no_start` — line 606
`theorem false_trajectory_nonneg_no_start : ¬ 0 ≤ orbit (fun _ => Xo 0) (fun _ _ => -1) 0 0 0`
- **Says:** non-negativity (§22) needs its start hypothesis. NONE · NOTE ONLY.

### 49. `false_good_no_start` — line 613
`theorem false_good_no_start : ¬ Good pE (orbit (fun _ => Xo 0) (Xo 1) 0)`
- **Says:** `Good` at `T = 0` needs a `Good` start (§24). NONE · NOTE ONLY.

### 50. `good_zero` — line 626
`theorem good_zero : Good pE (fun _ _ : Fin 2 => (0 : ℝ))`
- **Says:** the zero matrix is a `Good` start — non-vacuity of §24. NONE · NOTE ONLY.

### 51. `witness_on_instance` — line 635
`theorem witness_on_instance : ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Bon n 0 1`
- **Says:** **non-vacuity of `edge_eventually_on` at the frozen parameters** — every hypothesis discharged, ON
  witnessed on a concrete two-node instance.
- **Does NOT say:** nothing about the 12-node engine instance.
- NONE · **Proposal:** draft row (it is the strongest non-vacuity evidence in the file).

### 52. `witness_off_instance` — line 644
```lean
theorem witness_off_instance :
    (3 / 25 : ℝ) < Boff 0 0 1 ∧ ∃ N, ∀ n ≥ N, Boff n 0 1 < (3 / 25 : ℝ)
```
- **Says:** non-vacuity of `edge_eventually_off`, starting above `B_c` and ending below.
- **Does NOT say:** nothing about the engine instance. NONE · **Proposal:** draft row.

### 53. `false_on_no_gap` — line 653
`theorem false_on_no_gap : ¬ ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Boff n 0 1`
- **Says:** the ON claim needs its gap hypothesis (the OFF instance meets all other ON hypotheses and still ends
  below `B_c`). NONE · NOTE ONLY.

### 54. `false_on_no_gap_from` — line 660
`theorem false_on_no_gap_from : ¬ ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Boff (1 + n) 0 1`
- **Says:** the same for the `from`-form. NONE · NOTE ONLY.

### 55. `false_off_no_gap` — line 670
`theorem false_off_no_gap : ¬ ∃ N, ∀ n ≥ N, Bon n 0 1 < (3 / 25 : ℝ)`
- **Says:** the OFF claim needs its gap hypothesis (the ON instance ends above `B_c`). NONE · NOTE ONLY.

### 56. `false_off_no_gap_from` — line 677
`theorem false_off_no_gap_from : ¬ ∃ N, ∀ n ≥ N, Bon (1 + n) 0 1 < (3 / 25 : ℝ)`
- **Says:** the same for the `from`-form. NONE · NOTE ONLY.

### 57. `witness_trajectory_not_good_at_zero` — line 685
```lean
theorem witness_trajectory_not_good_at_zero :
    ¬ Good pE (orbit (fun _ => Xo 0) (Xo 1) 0) ∧ Good pE (orbit (fun _ => Xo 0) (Xo 1) 1)
```
- **Says:** a non-`Good` start becomes `Good` after one step — non-vacuity of `good_step` (§19). NONE · NOTE ONLY.

---

## Draft row (proposal only)

Two rows already *name* this file (`RES-FREEZE-GATED` in its caveat, `LEAN-FREEZE-CORE` by the theorem names it
states for a different pin), so the proposal below deliberately covers only what no row states: the gate-factor
floor and the exact ON threshold.

> **`claim_id` (proposed):** `LEAN-GATE-FLOOR-THRESHOLD`
> **`statement` (draft):** Lean 4 (`lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean`, AIEFGateCore): for the engine
> step `B⁺ = gateM (symM ((1−γdt)B + dt·D))`, (i) the proposal row sum obeys the Lemma 1 sandwich
> `rowM ≤ (1−γdt)·rowS B + dt·pdriveRow D` and the envelope form `≤ (1−γdt)·cap + dt·S` on a feasible symmetric
> non-negative state with `0 ≤ dt`, `γdt ≤ 1`; (ii) the gate factor of edge `(i,j)` is bounded below by
> `edgeFloor p Si Sj = scale (max (envelope Si) (envelope Sj))`, which is positive and `≤ 1`, so the abstract `κ` of
> the freezing theorem is the engine's own floor; (iii) at the frozen parameters `pE`, `B_c = 3/25`, maximal drive
> `L = 1/25`, the ON hypothesis holds **iff** the drive-row bound `S < Sstar = 18999999991/90000000000`
> (`onGap_iff`), with `onGap(11/25) ∈ (0.0575, 0.0576)` and the strict inequality failing at `Sstar` exactly; and
> (iv) both ON and OFF are witnessed on a two-node instance (`witness_on_instance`, `witness_off_instance`), with
> five `false_*` theorems showing each remaining hypothesis is needed.
> **`evidence_scope` (draft):** Formalized theorem.
> **`scope_boundary_and_caveat` (draft):** exact reals, two-node instances for the witnesses; the `D` hypotheses are
> infinite-tail bands and **the engine is not shown to meet them** (the wording `RES-FREEZE-GATED` already uses);
> nothing about a 12-node instance — `onGap_N12_fails` is a statement about the *hypothesis*, not about ON failing.
> **`supporting_artifacts` (draft):** `lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean`.

## Summary of this file

SUPPORT 0 · CAVEAT ONLY 6 · NONE 51 · NOTE ONLY 49 · CANDIDATE NEW ROW 8 (one draft row) · Count: **57** declarations (corrected from 59).
