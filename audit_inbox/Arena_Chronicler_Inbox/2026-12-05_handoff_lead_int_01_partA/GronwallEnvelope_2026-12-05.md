# Part A — `GronwallEnvelope.lean` (29 top-level declarations, 0 private)

- **Subject:** `main` `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/GronwallEnvelope.lean` (545 lines)
- **Extraction:** 29 top-level declarations, **0 private**; the file ends with 14 `#print axioms` lines (NOT RUN)
- **Ledger search:** all 13 fields of `claims.csv` @ `f1ea145` (80 rows), on each name and on `Gronwall`,
  `GronwallEnvelope`, `envelope` (`evidence_files/parta_gronwallenvelope_search.txt`)
- **Not run:** Lean, `lake`, the `#print axioms` checks, the engine.

**Headline: 29 of 29 NONE.** `Gronwall`, `gronwall`, `GronwallEnvelope` appear in no field of any row. The only
occurrence of the word "envelope" in the ledger is `AUD-KAPPA-TW.prior_status` ("1.4 lineage row 21: envelope
0.06913"), which is a rate-law envelope, not this one.

The file's header says it is plan item **H9**, written fresh by Auditor Seat 002, using only Mathlib's
`discrete_gronwall_prod_general` (the exponential form "cannot give decay, so it is not used"), and that its
`upper_geom_via_gronwall` corollary is linked to `AIEFFreezeCore` only by the existing text check in
`test_lean_gate_p4b.py`.

---

## 1. `gronwall_const` — line 78
```lean
theorem gronwall_const (u b : ℕ → ℝ) (ρ : ℝ) (hρ0 : 0 ≤ ρ)
    (hu : ∀ n, u (n + 1) ≤ ρ * u n + b n) (n : ℕ) :
    u n ≤ ρ ^ n * u 0 + ∑ k ∈ range n, ρ ^ (n - 1 - k) * b k
```
- **Says:** the discrete product-form Grönwall bound with a time-varying offset.
- **Does NOT say:** nothing when `ρ < 0`; no claim of optimality, and no statement about `b`'s sign.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 2. `scalar_envelope_upper` — line 93
```lean
theorem scalar_envelope_upper (B lam d : ℕ → ℝ) (ρ : ℝ) (hρ0 : 0 ≤ ρ) (hB0 : 0 ≤ B 0)
    (hlam1 : ∀ n, lam n ≤ 1)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) (n : ℕ) :
    B n ≤ ρ ^ n * B 0 + ∑ k ∈ range n, ρ ^ (n - 1 - k) * max 0 (d k)
```
- **Says:** the clamped recurrence with a time-varying drive has the explicit upper envelope, needing only
  `0 ≤ ρ`, `0 ≤ B 0`, `lam n ≤ 1` — and **not** `0 ≤ lam n`.
- **Does NOT say:** nothing when `ρ < 0` (that is §4) or `B 0 < 0`; no statement about the gate factor's size
  beyond `≤ 1`.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (draft below).

## 3. `scalar_envelope_lower` — line 119
```lean
theorem scalar_envelope_lower (B lam κ d : ℕ → ℝ) (ρ : ℝ) (hρ0 : 0 ≤ ρ)
    (hκ0 : ∀ n, 0 ≤ κ n) (hκ : ∀ n, κ n ≤ lam n)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) (n : ℕ) :
    B 0 * ∏ i ∈ range n, (κ i * ρ) +
      ∑ k ∈ range n, κ k * d k * ∏ i ∈ Ico (k + 1) n, (κ i * ρ) ≤ B n
```
- **Says:** the matching lower envelope with a time-varying gate floor `κ n ≤ lam n`; no sign condition on `B` or
  `d`.
- **Does NOT say:** nothing when `κ` is not non-negative or when `ρ < 0`.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (same draft).

## 4. `scalar_envelope_upper_pos` — line 143
```lean
theorem scalar_envelope_upper_pos (B lam d : ℕ → ℝ) (ρ : ℝ) (hB0 : 0 ≤ B 0)
    (hlam0 : ∀ n, 0 ≤ lam n) (hlam1 : ∀ n, lam n ≤ 1)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) (n : ℕ) :
    B n ≤ (max ρ 0) ^ n * B 0 + ∑ k ∈ range n, (max ρ 0) ^ (n - 1 - k) * max 0 (d k)
```
- **Says:** the upper envelope for **every sign of `ρ`**, at the cost of `0 ≤ lam n` and replacing `ρ` by `ρ⁺`.
- **Does NOT say:** nothing for negative `B 0`, and the bound is looser than §2 where `0 ≤ ρ`.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (same draft).

## 5. `edge_recurrence` — line 172
```lean
theorem edge_recurrence (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) {i j : V} (hij : i ≠ j) :
    stepM p D Bm i j =
      appliedFactor p (symM p D Bm) i j * max 0 ((1 - p.γ * p.dt) * Bm i j + p.dt * D i j)
```
- **Says:** the engine matrix step, on an off-diagonal edge of a symmetric state with symmetric drive, is the scalar
  clamped recurrence with gate factor `appliedFactor` — the bridge the envelopes need.
- **Does NOT say:** nothing about the diagonal (`hij : i ≠ j`), and nothing about asymmetric drive.
- **Ledger:** NONE. **Proposal:** NOTE ONLY (the row draft covers the envelope, not this bridge).

## 6. `stepM_edge_envelope_upper` — line 181
```lean
theorem stepM_edge_envelope_upper (hh1 : p.γ * p.dt ≤ 1)
    (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n)) (hDs : ∀ n i j, D n i j = D n j i)
    (hB0s : ∀ i j, B 0 i j = B 0 j i) {i j : V} (hij : i ≠ j) (hB0 : 0 ≤ B 0 i j) (n : ℕ) :
    B n i j ≤ (1 - p.γ * p.dt) ^ n * B 0 i j +
      ∑ k ∈ range n, (1 - p.γ * p.dt) ^ (n - 1 - k) * max 0 (p.dt * D k i j)
```
- **Says:** the per-edge upper envelope on the engine step itself, for `γ·dt ≤ 1`.
- **Does NOT say:** nothing when `γ·dt > 1` (refuted in §22), and nothing about the diagonal.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (same draft).

## 7. `stepM_edge_envelope_lower` — line 195
```lean
theorem stepM_edge_envelope_lower (hh1 : p.γ * p.dt ≤ 1) (κ : ℕ → ℝ)
    (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n)) (hDs : ∀ n i j, D n i j = D n j i)
    (hB0s : ∀ i j, B 0 i j = B 0 j i) {i j : V} (hij : i ≠ j) (hκ0 : ∀ n, 0 ≤ κ n)
    (hκ : ∀ n, κ n ≤ appliedFactor p (symM p (D n) (B n)) i j) (n : ℕ) :
    B 0 i j * ∏ m ∈ range n, (κ m * (1 - p.γ * p.dt)) +
      ∑ k ∈ range n, κ k * (p.dt * D k i j) * ∏ m ∈ Ico (k + 1) n, (κ m * (1 - p.γ * p.dt)) ≤
      B n i j
```
- **Says:** the per-edge lower envelope on the engine step, with a gate floor per step.
- **Does NOT say:** nothing when the gate factor is below `κ`; no sign claim on `D`.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (same draft).

## 8. `stepM_edge_envelope_upper_pos` — line 215
```lean
theorem stepM_edge_envelope_upper_pos (hp : EngineGate p)
    (hrec : ∀ n, B (n + 1) = stepM p (D n) (B n)) (hDs : ∀ n i j, D n i j = D n j i)
    (hB0s : ∀ i j, B 0 i j = B 0 j i) {i j : V} (hij : i ≠ j) (hB0 : 0 ≤ B 0 i j) (n : ℕ) :
    B n i j ≤ (max (1 - p.γ * p.dt) 0) ^ n * B 0 i j +
      ∑ k ∈ range n, (max (1 - p.γ * p.dt) 0) ^ (n - 1 - k) * max 0 (p.dt * D k i j)
```
- **Says:** the per-edge upper envelope for **every** `γ·dt`, given `EngineGate p`, with `(1−γdt)⁺`.
- **Does NOT say:** nothing about tightness; the `max · 0` makes it strictly weaker than §6 where `γ·dt ≤ 1`.
- **Ledger:** NONE. **Proposal:** CANDIDATE NEW ROW (same draft).

## 9. `pE_rho` — line 235
```lean
theorem pE_rho : 1 - pE.γ * pE.dt = 19997 / 20000
```
- **Says:** the decay factor at the frozen parameters is exactly `19997/20000`.
- **Does NOT say:** nothing beyond the arithmetic.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 10. `geom_chrono` — line 240
```lean
theorem geom_chrono (ρ : ℝ) (hρ : ρ ≠ 1) (n : ℕ) :
    ∑ k ∈ range n, ρ ^ (n - 1 - k) = (1 - ρ ^ n) / (1 - ρ)
```
- **Says:** the chronological geometric sum equals the closed form.
- **Does NOT say:** nothing at `ρ = 1` (excluded) and nothing about convergence.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 11. `stepM_edge_envelope_pE` — line 253
```lean
theorem stepM_edge_envelope_pE {V : Type*} [Fintype V] [LinearOrder V] (B D : ℕ → V → V → ℝ)
    (hrec : ∀ n, B (n + 1) = stepM pE (D n) (B n)) (hDs : ∀ n i j, D n i j = D n j i)
    (hB0s : ∀ i j, B 0 i j = B 0 j i) {i j : V} (hij : i ≠ j) (hB0 : 0 ≤ B 0 i j)
    (hD : ∀ n, D n i j ≤ 1 / 25) (n : ℕ) :
    B n i j ≤ (19997 / 20000 : ℝ) ^ n * B 0 i j + (1 - (19997 / 20000 : ℝ) ^ n) * (8 / 3)
```
- **Says:** at the frozen parameters with drive `≤ 1/25`, every edge is bounded by the closed-form envelope decaying
  from `B 0` to `8/3`.
- **Does NOT say:** nothing about how tight it is — the header records it is "about 4.2× looser than the trivial
  bound `cap = 19/30`" (F4 there) — and nothing about the 12-node engine vs an arbitrary fintype `V`.
- **Ledger:** NONE. **Proposal:** NOTE ONLY (quoted caveat stands).

## 12. `probe_envelope_pE_orbit` — line 279
```lean
theorem probe_envelope_pE_orbit (n : ℕ) :
    orbitPE n 0 1 ≤ (19997 / 20000 : ℝ) ^ n * 1 + (1 - (19997 / 20000 : ℝ) ^ n) * (8 / 3)
```
- **Says:** a concrete orbit satisfies the envelope at every `n`.
- **Does NOT say:** nothing about other orbits or other parameters.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 13. `upper_geom_via_gronwall` — line 292
```lean
theorem upper_geom_via_gronwall (x : ℕ → ℝ) (ρ β : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hstep : ∀ n, x (n + 1) ≤ ρ * x n + β) :
    ∀ n, x n - β / (1 - ρ) ≤ ρ ^ n * (x 0 - β / (1 - ρ))
```
- **Says:** re-proves `Freeze.upper_geom`'s statement from the Grönwall bound — a cross-check, not a new claim.
- **Does NOT say:** nothing about the two files' *statements* differing (they do not; §14).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 14. `upper_geom_statement_eq` — line 309
```lean
theorem upper_geom_statement_eq :
    type_of% @AIEFGate.Freeze.upper_geom = type_of% @upper_geom_via_gronwall
```
- **Says:** the two declarations' *types* are equal, by `rfl` — the statement-level link the header describes.
- **Does NOT say:** a type equality is not a proof link: it does not show the AIEFFreezeCore source agrees, which the
  header says is the job of `test_lean_gate_p4b.py` (not run here).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 15. `upper_geom_of_ne_one` — line 325
```lean
theorem upper_geom_of_ne_one (x : ℕ → ℝ) (ρ β : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≠ 1)
    (hstep : ∀ n, x (n + 1) ≤ ρ * x n + β) :
    ∀ n, x n - β / (1 - ρ) ≤ ρ ^ n * (x 0 - β / (1 - ρ))
```
- **Says:** the review finding (H9) that `upper_geom` needs only `ρ ≠ 1` and `0 ≤ ρ`; `ρ < 1` is used only by the
  `∃ N` theorems built on it.
- **Does NOT say:** nothing about the `∃ N` theorems themselves (§ of `Freeze.lean`).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 16–29. Negations (`false_*`) — lines 334–501

Each is a proved *negation* that pins one hypothesis of the positive results above. All are **NONE** in the ledger
and all get **NOTE ONLY**.

| # | Declaration | Line | Hypothesis it pins |
|---|---|---|---|
| 16 | `false_upper_no_rho_nonneg` | 334 | `0 ≤ ρ` cannot be dropped from §2 |
| 17 | `false_upper_no_start_nonneg` | 344 | `0 ≤ B 0` cannot be dropped from §2 |
| 18 | `false_upper_no_lam_le_one` | 354 | `lam n ≤ 1` cannot be dropped from §2 |
| 19 | `false_lower_no_kappa_nonneg` | 365 | `0 ≤ κ n` cannot be dropped from §3 |
| 20 | `false_lower_no_rho_nonneg` | 377 | `0 ≤ ρ` cannot be dropped from §3 |
| 21 | `false_upper_geom_rho_one` | 393 | `ρ ≠ 1` cannot be dropped from §13 |
| 22 | `false_upper_geom_rho_neg` | 401 | `0 ≤ ρ` cannot be dropped from §13 |
| 23 | `false_envelope_gamma_dt_gt_one` | 419 | `γ·dt ≤ 1` cannot be dropped from §6 |
| 24 | `false_lower_envelope_gamma_dt_gt_one` | 470 | `γ·dt ≤ 1` cannot be dropped from §7 |
| 25 | `false_variant_gate_after_drive` | 501 | the gate factor must be applied *after* the decayed sum, not before (`max 0 (λ (1−γdt) B + dt D)` is not `stepM`) |
| 26 | `symM_pH_zero_drive` | 438 | *(positive, not a negation)* the symmetric clip of zero drive is zero |
| 27 | `orbitPH_one` | 451 | *(positive)* the probe orbit at `n = 1` is zero |
| 28 | `orbitPH_two` | 456 | *(positive)* the probe orbit at `n = 2` is zero |
| 29 | `appliedFactor_pH_zero` | 463 | *(positive)* the gate factor on a zero state is `1` — the "no gate" branch of the false-variant witness |

Rows 26–29 are support for §23/§25 rather than negations; I list them in the same block only to keep the file to
29 entries.

---

## Draft row (proposal only)

> **`claim_id` (proposed):** `LEAN-H9-ENVELOPES`
> **`statement` (draft):** Lean 4 (`lean/AIEFGateCore/AIEFGateCore/GronwallEnvelope.lean`, AIEFGateCore): explicit
> n-step envelopes for the clamped engine recurrence `B(n+1) = λ_n · max 0 (ρ B_n + d_n)` with time-varying drive
> `d`: an upper envelope `B_n ≤ ρ^n B_0 + Σ_{k<n} ρ^{n-1-k} max 0 (d_k)` (hypotheses `0 ≤ ρ`, `0 ≤ B_0`, `λ_n ≤ 1`)
> and a lower envelope with a gate floor `κ_n ≤ λ_n`, `κ_n ≥ 0`; the same per edge on the engine matrix step
> `stepM` (bridge `edge_recurrence`); an upper envelope for **every** `γ·dt` using `(1−γdt)⁺`, given `EngineGate p`;
> and at the frozen parameters with drive `≤ 1/25`, `B_n ≤ ρ^n B_0 + (1−ρ^n)·8/3` with `ρ = 19997/20000`. Ten
> `false_*` theorems show each hypothesis is necessary, including that the gate factor cannot be applied before the
> drive.
> **`evidence_scope` (draft):** Formalized theorem.
> **`scope_boundary_and_caveat` (draft):** exact reals; per-edge (`i ≠ j`) with symmetric state and drive; the frozen
> instance is about `4.2×` looser than the trivial `cap = 19/30` bound (the file's own F4 note); nothing about the
> diagonal, about asymmetric drive, or about the adaptive engine's weight schedule.
> **`supporting_artifacts` (draft):** `lean/AIEFGateCore/AIEFGateCore/GronwallEnvelope.lean`.

## Summary of this file

SUPPORT 0 · CAVEAT ONLY 0 · NONE 29 · NOTE ONLY 28 · CANDIDATE NEW ROW 1 (one draft row).
