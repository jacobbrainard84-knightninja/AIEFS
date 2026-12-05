# Part A — `DiscreteHalanay.lean` (47 top-level declarations, 0 private)

- **Subject:** `main` `f1ea145` — this file arrived on `main` with PR #62 (H13)
- **Extraction:** 47 top-level declarations, **0 private**; 26 `#print axioms` lines (NOT RUN)
- **Ledger search:** all 13 fields of `claims.csv` @ `f1ea145` (80 rows); scope shown as **(13F)** next to each
  verdict — `evidence_files/parta_discretehalanay_search.txt`
- **Not run:** Lean, `lake`, the `#print axioms` checks, the engine.

**Headline: 47 of 47 are NONE.** `DiscreteHalanay`, `Halanay`, `halanay`, `initMax`, `windowMax` appear in no field
of any of the 80 rows. The newest Lean file on `main` — the H13 deliverable — has **no ledger presence at all**.

Header note worth preserving: the file records that hypothesis `0 ≤ initMax u d` (not `u ≥ 0` everywhere) is the
weakest correct one, and that the earlier signed-sample probe was "too weak to find" the `M < 0` counterexample
(`false_bound_neg_initMax`). That is exactly the kind of correction a row would want to carry, and none does.

---

## A. Window and interval maximum (8)

### 1. `intervalMax_le` — line 95
```lean
theorem intervalMax_le (u : ℕ → ℝ) (lo hi : ℕ) (hle : lo ≤ hi) {k : ℕ}
    (hlo : lo ≤ k) (hhi : k ≤ hi) : u k ≤ intervalMax u lo hi hle
```
- **Says:** any member of the window is below the window maximum. **Does NOT say:** nothing when `lo > hi`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 2. `le_intervalMax` — line 100
```lean
theorem le_intervalMax (u : ℕ → ℝ) (lo hi : ℕ) (hle : lo ≤ hi) {m : ℝ}
    (hm : ∀ k, lo ≤ k → k ≤ hi → u k ≤ m) : intervalMax u lo hi hle ≤ m
```
- **Says:** the maximum is the least such upper bound. **Does NOT say:** nothing about attainment of the max.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 3. `initMax_le` — line 106
```lean
theorem initMax_le (u : ℕ → ℝ) (d : ℕ) {k : ℕ} (hk : k ≤ d) : u k ≤ initMax u d
```
- **Says:** the initial window `0..d` bounds each of its entries. **Does NOT say:** nothing beyond the window.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 4. `le_initMax` — line 109
```lean
theorem le_initMax (u : ℕ → ℝ) (d : ℕ) {m : ℝ}
    (hm : ∀ k, k ≤ d → u k ≤ m) : initMax u d ≤ m
```
- **Says:** `initMax` is the least upper bound on `0..d`. **Does NOT say:** nothing about sign.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 5. `windowMax_le` — line 113
```lean
theorem windowMax_le (u : ℕ → ℝ) (n d : ℕ) {k : ℕ}
    (hlo : n - d ≤ k) (hhi : k ≤ n) : u k ≤ windowMax u n d
```
- **Says:** the sliding window `n−d..n` bounds its entries (truncated subtraction at `n < d`).
- **Does NOT say:** nothing when `n < d` beyond what truncated subtraction gives.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 6. `le_windowMax` — line 117
```lean
theorem le_windowMax (u : ℕ → ℝ) (n d : ℕ) {m : ℝ}
    (hm : ∀ k, n - d ≤ k → k ≤ n → u k ≤ m) : windowMax u n d ≤ m
```
- **Says:** the sliding maximum is the least upper bound. **Does NOT say:** nothing about the window's contents.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 7. `u_le_windowMax` — line 121
```lean
theorem u_le_windowMax (u : ℕ → ℝ) (n d : ℕ) : u n ≤ windowMax u n d
```
- **Says:** the current value is inside its own window. **Does NOT say:** nothing about earlier values.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 8. `initMax_eq_windowMax` — line 124
```lean
theorem initMax_eq_windowMax (u : ℕ → ℝ) (d : ℕ) : initMax u d = windowMax u d d
```
- **Says:** the initial window is the sliding window at `n = d`. **Does NOT say:** nothing for other `n`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

## B. One-step and stability lemmas (4)

### 9. `step_le_window` — line 137
```lean
theorem step_le_window (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d)
    {n : ℕ} (hn : d ≤ n) : u (n + 1) ≤ (a + b) * windowMax u n d
```
- **Says:** the delayed step is bounded by `(a+b)` times the current window — the elementary step of the block
  induction. **Does NOT say:** nothing when `a < 0`, and nothing about `b`'s sign.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 10. `stay_nonpos` — line 151
```lean
theorem stay_nonpos (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d)
    {n₀ : ℕ} (hn : d ≤ n₀) (hW : windowMax u n₀ d ≤ 0) :
    (∀ t, windowMax u (n₀ + t) d ≤ 0) ∧ ∀ t, 1 ≤ t → u (n₀ + t) ≤ 0
```
- **Says:** once a window maximum is `≤ 0`, it stays `≤ 0` and so does the sequence (one step later).
- **Does NOT say:** nothing about the case `b < 0`, and nothing quantitative.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 11. `future_le_of_window_nonneg` — line 192
```lean
theorem future_le_of_window_nonneg (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq1 : a + b ≤ 1)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d)
    {n₀ : ℕ} (hn : d ≤ n₀) (hW : 0 ≤ windowMax u n₀ d) :
    (∀ t, windowMax u (n₀ + t) d ≤ windowMax u n₀ d) ∧
      ∀ t, 1 ≤ t → u (n₀ + t) ≤ (a + b) * windowMax u n₀ d
```
- **Says:** from a non-negative window the future maximum does not increase, and the sequence is bounded by
  `(a+b)·M`. **Does NOT say:** nothing when `a + b > 1`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 12. `block_end_succ` — line 239
```lean
theorem block_end_succ (d j : ℕ) : d + j * (d + 1) + 1 = (j + 1) * (d + 1)
```
- **Says:** the block index arithmetic used by the induction. **Does NOT say:** nothing beyond it.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

## C. The main theorem and its forms (8)

### 13. `discrete_halanay` — line 246
```lean
theorem discrete_halanay (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq : a + b < 1)
    (hM : 0 ≤ initMax u d)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d) :
    ∀ n, u n ≤ initMax u d * blockPow (a + b) n d
```
- **Says:** the discrete Halanay inequality in floor-exponent form, `u n ≤ M · q^(n/(d+1))` with
  `q = a + b`, under `0 ≤ M`.
- **Does NOT say:** nothing for `M < 0` (refuted in §40), nothing with `q ≥ 1` (§44), and nothing about *when* a
  bound is reached — `blockPow` is a decaying geometric factor, not a trajectory.
- **Ledger:** NONE (13F) · **Proposal:** CANDIDATE NEW ROW (draft below).

### 14. `discrete_halanay_of_nonneg` — line 337
```lean
theorem discrete_halanay_of_nonneg (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq : a + b < 1)
    (hnn : ∀ n, 0 ≤ u n)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d) :
    ∀ n, u n ≤ initMax u d * blockPow (a + b) n d
```
- **Says:** the corollary with the *pointwise* non-negativity hypothesis, which implies `0 ≤ M`.
- **Does NOT say:** nothing about the converse; §40 shows pointwise non-negativity is not implied.
- **Ledger:** NONE (13F) · **Proposal:** CANDIDATE NEW ROW (same draft).

### 15. `discrete_halanay_d0` — line 352
```lean
theorem discrete_halanay_d0 (u : ℕ → ℝ) (a b : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hstep : ∀ n, u (n + 1) ≤ (a + b) * u n) :
    ∀ n, u n ≤ (a + b) ^ n * u 0
```
- **Says:** the delay-free special case. **Does NOT say:** nothing about decay (`a+b` may exceed 1 here).
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 16. `windowMax_delay_zero` — line 367
```lean
theorem windowMax_delay_zero (u : ℕ → ℝ) (n : ℕ) : windowMax u n 0 = u n
```
- **Says:** with zero delay the sliding maximum is the current value. **Does NOT say:** nothing for `d > 0`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 17. `initMax_delay_zero` — line 370
```lean
theorem initMax_delay_zero (u : ℕ → ℝ) : initMax u 0 = u 0
```
- **Says:** the same for the initial window. **Does NOT say:** nothing beyond it.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 18. `discrete_halanay_d0_of_initMax` — line 376
```lean
theorem discrete_halanay_d0_of_initMax (u : ℕ → ℝ) (a b : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq : a + b < 1)
    (hM : 0 ≤ u 0)
    (hstep : ∀ n, u (n + 1) ≤ (a + b) * u n) :
    ∀ n, u n ≤ initMax u 0 * blockPow (a + b) n 0
```
- **Says:** the delay-free case as an instance of the main form. **Does NOT say:** nothing new mathematically.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 19. `discrete_halanay_decay` — line 395
```lean
theorem discrete_halanay_decay (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq_decay : a + b < 1)
    (hM : 0 ≤ initMax u d)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d) :
    ∃ ρ, 0 ≤ ρ ∧ ρ < 1 ∧ ∀ n, u n ≤ initMax u d * ρ ^ (n / (d + 1))
```
- **Says:** the killable decay control — an explicit `ρ = a + b ∈ [0,1)` with a geometric bound.
- **Does NOT say:** nothing when `a + b = 1` (§44 refutes exactly that).
- **Ledger:** NONE (13F) · **Proposal:** CANDIDATE NEW ROW (same draft).

### 20. `discrete_halanay_geom` — line 411
```lean
theorem discrete_halanay_geom (u : ℕ → ℝ) (a b : ℝ) (d : ℕ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hq0 : 0 < a + b) (hq : a + b < 1)
    (hM : 0 ≤ initMax u d)
    (hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d) :
    let q := a + b
    let ρ := Real.rpow q (1 / (d + 1 : ℝ))
    ∀ n, u n ≤ initMax u d * (ρ ^ n / ρ ^ d)
```
- **Says:** a real-rpow single-ratio spelling of the same bound.
- **Does NOT say:** it is **not** a decay control — the file's own docstring records that an earlier docstring called
  it that and was wrong (Researcher 001 audit F2), because with `a + b ≤ 1` it stays true, so it cannot separate
  `<` from `≤`.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY (the correction is the point; it belongs in a row note, not a row).

## D. Probes (3)

### 21. `probe_initMax_spike` — line 471
```lean
theorem probe_initMax_spike :
    initMax (fun k => if k = 50 then (1 : ℝ) else 0) 50 = 1
```
- **Says:** a spike at `k = 50` inside the window `0..50` gives `M = 1`; a short window would give 0 (this is the
  §42 witness). **Does NOT say:** nothing general.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 22. `probe_windowMax_values` — line 487
```lean
theorem probe_windowMax_values :
    windowMax (fun k => if k = 0 then (1 : ℝ) else 0) 1 1 = 1 ∧
      windowMax (fun k => if k = 0 then (1 : ℝ) else 0) 1 0 = 0
```
- **Says:** window boundaries on a spike. **Does NOT say:** nothing general.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

### 23. `probe_blockPow_values` — line 508
```lean
theorem probe_blockPow_values :
    blockPow (5 / 6) 50 50 = 1 ∧ blockPow (5 / 6) 51 50 = 5 / 6
```
- **Says:** at `d = 50` the floor exponent `n/(d+1)` gives `0` then `1`; the wrong `n/d` would already give `5/6`
  at `n = 50` (§41). **Does NOT say:** nothing general.
- **Ledger:** NONE (13F) · **Proposal:** NOTE ONLY.

## E. Instance data and witness sequences (16)

All are **NONE (13F)** and **NOTE ONLY**; each is either an arithmetic fact about the witness parameters or an
instance lemma for one of the witnesses below. Statements quoted in full.

| # | Declaration | Line | Statement (verbatim) |
|---|---|---|---|
| 24 | `aE_nonneg` | 530 | `theorem aE_nonneg : 0 ≤ aE` |
| 25 | `bE_nonneg` | 531 | `theorem bE_nonneg : 0 ≤ bE` |
| 26 | `qE_lt_one` | 532 | `theorem qE_lt_one : aE + bE < 1` |
| 27 | `qE_val` | 533 | `theorem qE_val : aE + bE = 5 / 6` |
| 28 | `windowMax_d1` | 569 | `theorem windowMax_d1 (u : ℕ → ℝ) (n : ℕ) (hn : 1 ≤ n) : windowMax u n 1 = max (u (n - 1)) (u n)` |
| 29 | `uHold1_step` | 578 | `theorem uHold1_step {n : ℕ} (hn : 1 ≤ n) : uHold1 (n + 1) = aE * uHold1 n + bE * windowMax uHold1 n 1` |
| 30 | `uSpike1_step` | 590 | `theorem uSpike1_step {n : ℕ} (hn : 1 ≤ n) : uSpike1 (n + 1) = aE * uSpike1 n + bE * windowMax uSpike1 n 1` |
| 31 | `uNeg_step` | 602 | `theorem uNeg_step {n : ℕ} (hn : 1 ≤ n) : uNeg (n + 1) = aE * uNeg n + bE * windowMax uNeg n 1` |
| 32 | `uNeg_two` | 614 | `theorem uNeg_two : uNeg 2 = - (5 / 6)` |
| 33 | `uNeg_three` | 618 | `theorem uNeg_three : uNeg 3 = - (25 / 36)` |
| 34 | `uNeg_initMax` | 626 | `theorem uNeg_initMax : initMax uNeg 1 = -1` |
| 35 | `uHold1_initMax` | 640 | `theorem uHold1_initMax : initMax uHold1 1 = 1` |
| 36 | `uSpike1_initMax` | 651 | `theorem uSpike1_initMax : initMax uSpike1 1 = 1` |
| 37 | `uSpike1_initMax_short` | 662 | `theorem uSpike1_initMax_short : initMax uSpike1 0 = 0` |
| 38 | `uLate_initMax` | 665 | `theorem uLate_initMax : initMax uLate 1 = 1` |
| 39 | `uLate_nonneg` | 674 | `theorem uLate_nonneg (n : ℕ) : 0 ≤ uLate n` |

## F. Negations — one per hypothesis (8)

Each is a proved negation, **NONE (13F)**, **NOTE ONLY**; together they are the reason the main theorem's
hypotheses are exactly what they are.

### 40. `false_bound_neg_initMax` — line 679
```lean
theorem false_bound_neg_initMax :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : True) (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * blockPow (a + b) n d)
```
- **Says:** `0 ≤ initMax u d` cannot be dropped: with `M = −1` the bound fails at `n = 3`
  (`−25/36 > −5/6`).
- **Does NOT say:** nothing about whether some *other* hypothesis could replace `0 ≤ M`.

### 41. `false_bound_wrong_exponent` — line 696
```lean
theorem false_bound_wrong_exponent :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * (a + b) ^ (n / d))
```
- **Says:** the exponent must be `n/(d+1)`, not `n/d`.

### 42. `false_bound_short_window` — line 714
```lean
theorem false_bound_short_window :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u (d - 1) * blockPow (a + b) n d)
```
- **Says:** the initial window must be `0..d`, not `0..d−1`.

### 43. `false_step_starts_late` — line 728
```lean
theorem false_step_starts_late :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d + 1 ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * blockPow (a + b) n d)
```
- **Says:** the delayed inequality must start at `n ≥ d`, not `n ≥ d+1`.

### 44. `false_decay_at_q_one` — line 742
```lean
theorem false_decay_at_q_one :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b ≤ 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∃ ρ, 0 ≤ ρ ∧ ρ < 1 ∧ ∀ n, u n ≤ initMax u d * ρ ^ (n / (d + 1)))
```
- **Says:** the decay statement needs `a + b < 1`; at `a + b = 1` the constant sequence refutes it.

### 45. `false_bound_no_a_nonneg` — line 762
```lean
theorem false_bound_no_a_nonneg :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : True) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * blockPow (a + b) n d)
```
- **Says:** `0 ≤ a` cannot be dropped (`u 2 = 5 > 1 = M·(−1)²`).

### 46. `false_bound_no_b_nonneg` — line 777
```lean
theorem false_bound_no_b_nonneg :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : True) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * blockPow (a + b) n d)
```
- **Says:** `0 ≤ b` cannot be dropped (`u 2 = 5 > 1/4 = M·(−1/2)²`).

### 47. `false_bound_base_a` — line 792
```lean
theorem false_bound_base_a :
    ¬ (∀ (u : ℕ → ℝ) (a b : ℝ) (d : ℕ) (_ha : 0 ≤ a) (_hb : 0 ≤ b) (_hq : a + b < 1)
      (_hM : 0 ≤ initMax u d)
      (_hstep : ∀ n, d ≤ n → u (n + 1) ≤ a * u n + b * windowMax u n d),
      ∀ n, u n ≤ initMax u d * blockPow a n d)
```
- **Says:** the base of the power must be `a + b`, not `a` (`u 1 = 1/2 > 0 = M·0¹`).

---

## Draft row (proposal only)

> **`claim_id` (proposed):** `LEAN-H13-HALANAY`
> **`statement` (draft):** Lean 4 (`lean/AIEFGateCore/AIEFGateCore/DiscreteHalanay.lean`, AIEFGateCore): for a fixed
> delay `d`, `q = a + b`, `0 ≤ a`, `0 ≤ b`, `q < 1`, `0 ≤ initMax u d` and the delayed inequality
> `u(n+1) ≤ a u(n) + b · max_{n−d..n} u`, one has `u n ≤ initMax u d · q^(n/(d+1))` (floor division); the decay form
> `∃ ρ ∈ [0,1)` and the pointwise-non-negative form are corollaries. Eight `false_*` theorems show each hypothesis is
> necessary — in particular `0 ≤ initMax` cannot be weakened to nothing (`M < 0` fails at `n = 3`), the exponent must
> be `n/(d+1)` not `n/d`, the window must be `0..d` not `0..d−1`, and `q < 1` cannot become `q ≤ 1`.
> **`evidence_scope` (draft):** Formalized theorem.
> **`scope_boundary_and_caveat` (draft):** an inequality about a scalar sequence with a sliding-window maximum; it is
> not a statement about the engine's per-edge coherence, and the earlier signed-sample probe (16/16 held) was too weak
> to find the `M < 0` counterexample — the proof is the evidence, not the sampling.
> **`supporting_artifacts` (draft):** `lean/AIEFGateCore/AIEFGateCore/DiscreteHalanay.lean`.

## Summary of this file

SUPPORT 0 · CAVEAT ONLY 0 · NONE 47 · NOTE ONLY 44 · CANDIDATE NEW ROW 3 (one draft row covering the main theorem,
the decay corollary and the pointwise form).
