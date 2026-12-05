# Wave 3 Part A inventory — HistoryBuffer.lean, WindowMax.lean

Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; predictions **NOT BLIND**. Source signatures and lines below come from `../evidence_files/wave3_extraction_2c4a460.json` and are mechanically checked against source. Explicit binders and conclusions are quoted together; section `variable` binders are not resolved by this text extractor. No Lean build or engine run.

Every entry: file-level **NONE**; search scope is all 13 fields and all 80 rows of `registry/claims.csv` at `2c4a460`, looking for exact path, basename, qualified module and theorem/lemma name with token boundaries; see the extraction JSON. This is a scoped text absence, not evidence against the proof. Proposed action for every entry: **NOTE ONLY**, a proposal not a registry edit.

## `HistoryBuffer.lean` @ `2c4a460`

### `historyTrace_index` — line 46 @ `2c4a460`

```lean
theorem historyTrace_index {A : Type u} (d : Nat) (x : Nat → A) :
    ∀ n (i : Fin (d + 1)), historyTrace d x n i = x (n + i.val - d)
```

**Says:** At each slot and time, the queue contains the trace value at the displayed truncated natural-number index.
**Does NOT say:** It does not prove Python list aliasing behavior, numeric phase evolution, or trajectory correspondence.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `historyTrace_oldest` — line 69 @ `2c4a460`

```lean
theorem historyTrace_oldest {A : Type u} (d : Nat) (x : Nat → A) (n : Nat) :
    historyTrace d x n ⟨0, Nat.zero_lt_succ d⟩ = x (n - d)
```

**Says:** At time n the oldest slot contains the trace at n minus d, with natural subtraction.
**Does NOT say:** It does not prove Python list aliasing behavior, numeric phase evolution, or trajectory correspondence.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `historyTrace_newest` — line 74 @ `2c4a460`

```lean
theorem historyTrace_newest {A : Type u} (d : Nat) (x : Nat → A) (n : Nat) :
    historyTrace d x n ⟨d, Nat.lt_succ_self d⟩ = x n
```

**Says:** At time n the newest queue slot contains the current trace value.
**Does NOT say:** It does not prove Python list aliasing behavior, numeric phase evolution, or trajectory correspondence.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.


## `WindowMax.lean` @ `2c4a460`

### `reference_link` — line 36 @ `2c4a460`

```lean
theorem reference_link (n d : ℕ) (dt b : ℝ) (hn : 1 ≤ n) (hb : 0 < b)
    (mode : Fin n → ℝ) (hm : ∑ j : Fin n, mode j = 0)
    (v : ℕ → ℝ) (i : Fin n) (k : ℕ) :
    HasDerivAt (fun t => phaseStep n d dt 0 b
      (orbitPath n dt 0 1 (fun a j => v a * mode j) t) k i)
      (next n d (dt * b) v k * mode i) 0
```

**Says:** For the stated mean-zero mode, the derivative of the referenced phase-step path is the displayed scalar window update times the mode.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `coefficient_bound` — line 55 @ `2c4a460`

```lean
theorem coefficient_bound (n : ℕ) (c : ℝ) (hn : 2 ≤ n)
    (hc : 0 ≤ c) (ht : (n : ℝ) * c ≤ 2) :
    |1 - ((n : ℝ) - 1) * c| + c ≤ 1
```

**Says:** Under the stated size and coefficient restrictions, the absolute head coefficient plus c is at most one.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `window_step` — line 65 @ `2c4a460`

```lean
theorem window_step (n d : ℕ) (c M : ℝ) (v : ℕ → ℝ)
    (hn : 2 ≤ n) (hc : 0 ≤ c) (ht : (n : ℝ) * c ≤ 2)
    (hM : 0 ≤ M) (hv : ∀ k, k ≤ d → |v k| ≤ M) :
    ∀ k, k ≤ d → |next n d c v k| ≤ M
```

**Says:** Under the stated threshold and initial slot bound, one window update stays within the bound.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `window_all_steps` — line 88 @ `2c4a460`

```lean
theorem window_all_steps (n d : ℕ) (c M : ℝ) (v : ℕ → ℝ)
    (hn : 2 ≤ n) (hc : 0 ≤ c) (ht : (n : ℝ) * c ≤ 2)
    (hM : 0 ≤ M) (hv : ∀ k, k ≤ d → |v k| ≤ M) :
    ∀ t k, k ≤ d → |iter n d c v t k| ≤ M
```

**Says:** Under the same conditions, all iterated window updates stay within the initial bound on retained slots.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `exact_growth_witness` — line 98 @ `2c4a460`

```lean
theorem exact_growth_witness (c : ℝ) (hc : (2 / 3 : ℝ) < c) (hc1 : c < 1) :
    let v : ℕ → ℝ := fun _ => 1
    |next 3 1 c v 0| = 3 * c - 1 ∧
    |next 3 1 c v 0| > 1 ∧
    ∀ k, k ≤ 1 → |v k| ≤ 1
```

**Says:** For the specified coefficient range, the constant initial two-slot window produces the displayed head growth above one.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `probe_next_values` — line 130 @ `2c4a460`

```lean
theorem probe_next_values :
    next 3 1 (1/4) (fun k => if k = 0 then 1 else 4) 0 = -1/2 ∧
      next 3 1 (1/4) (fun k => if k = 0 then 1 else 4) 1 = 1
```

**Says:** The specified three-node, delay-one example has the two displayed next-window values.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `false_window_step_no_threshold` — line 136 @ `2c4a460`

```lean
theorem false_window_step_no_threshold :
    ¬ (∀ (n d : ℕ) (c M : ℝ) (v : ℕ → ℝ) (_hn : 2 ≤ n) (_hc : 0 ≤ c) (_ht : True)
      (_hM : 0 ≤ M) (_hv : ∀ k, k ≤ d → |v k| ≤ M), ∀ k, k ≤ d → |next n d c v k| ≤ M)
```

**Says:** The universal one-step window bound fails when the stated coefficient threshold is omitted.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `false_window_all_no_threshold` — line 145 @ `2c4a460`

```lean
theorem false_window_all_no_threshold :
    ¬ (∀ (n d : ℕ) (c M : ℝ) (v : ℕ → ℝ) (_hn : 2 ≤ n) (_hc : 0 ≤ c) (_ht : True)
      (_hM : 0 ≤ M) (_hv : ∀ k, k ≤ d → |v k| ≤ M), ∀ t k, k ≤ d → |iter n d c v t k| ≤ M)
```

**Says:** The universal iterated window bound fails when the stated coefficient threshold is omitted.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

### `false_coefficient_no_size` — line 154 @ `2c4a460`

```lean
theorem false_coefficient_no_size :
    ¬ (∀ (n : ℕ) (c : ℝ) (_hn : True) (_hc : 0 ≤ c) (_ht : (n : ℝ) * c ≤ 2),
      |1 - ((n : ℝ) - 1) * c| + c ≤ 1)
```

**Says:** The proposed coefficient bound is not universal when the lower bound on node count is removed.
**Does NOT say:** It does not prove the nonlinear Python engine obeys the mean-zero linearized window hypothesis.
**Ledger:** NONE (13 fields, 80 rows, term scope above; `2c4a460`). **Proposal:** NOTE ONLY.

