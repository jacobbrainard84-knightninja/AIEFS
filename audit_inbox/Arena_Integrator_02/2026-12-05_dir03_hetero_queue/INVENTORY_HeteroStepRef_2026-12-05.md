# INVENTORY — HeteroStepRef (DIRECTION-03 Part A)

Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Path at pin: `lean/AIEFGateCore/AIEFGateCore/HeteroStepRef.lean`.
Git blob `0408e08e65a2c3ce3223bd99cb695de8265a4a9b`; sha256 `3993695b87077e8fa820994aad874173f67626a7e0c2862ac8dd461f60a78c79`; 268 lines.
Counts from my own extraction (`evidence_files/d03_extraction_2c4a460.json`, d02 counting rule: comments blanked before matching; line numbers 1-based at the kind keyword).

| Quantity | Lead extraction | My extraction | Match |
|---|---:|---:|---|
| theorems | 13 | 13 | ✓ |
| lemmas | 0 | 0 | ✓ |
| private | 0 | 0 | ✓ |
| def | 5 | 5 | ✓ |
| abbrev | 0 | 0 | ✓ |
| `#print axioms` commands | 13 (lines 179–185, 260–265) | 13 | ✓ |
| lines | 268 | 268 | ✓ |

## Imports

- `import AIEFGateCore.EngineStepRef`

## Module header (verbatim)

Lines 8-20:

```
/-!
# Heterogeneous fixed-B phase step and its window invariant (Arena D17)

Research candidate. A fixed (unclipped) matrix `B` in the phase head, equal to the scalar
`EngineStepRef.phaseStep` for a common off-diagonal weight, its derivative `linearStep` at Ω = 0,
and an all-time window max-norm invariant when `dt ≥ 0`, `B ≥ 0` and `dt·row_i(B) ≤ 1` for every
row (uniform case `c ≤ 1/(N-1)`), for ALL perturbations; a failing row has an explicit growth
witness. Fixed B: no modulo, shuffle, B dynamics or gate. Complementary to `WindowMax`, see SPEC
§17. Value probes and `false_*` witnesses appended.

Source: audit-inbox `41335f0` MERGE_MANIFEST, verdict D17, deposit sha256 `9d16831a…`; proofs and
statements unchanged from the deposit.
-/
```

Lines 187-190:

```
/-! ### Value probes and negations used by the mutation harness (SPEC §17)

The probes evaluate `phaseHeadW`, `linearStep` and `row` at closed numbers straight from their
definitions. Each `false_*` theorem refutes a weakened `window_step`. -/
```

## Declarations (verbatim signatures, line at the kind keyword)

**def `phaseHeadW:30`** — docstring:

```
/-- Mirrors the fixed-B unwrapped phase coupling in engine lines 830–839.
    Excludes modulo, shuffle, B dynamics and the gate; B is not clipped here. -/
```

```
def phaseHeadW (n d : ℕ) (dt omega : ℝ) (B : Fin n → Fin n → ℝ)
    (x : ℕ → Fin n → ℝ) (i : Fin n) : ℝ
```

**def `phaseStepW:35`**

```
def phaseStepW (n d : ℕ) (dt omega : ℝ) (B : Fin n → Fin n → ℝ)
    (x : ℕ → Fin n → ℝ) (k : ℕ) (i : Fin n) : ℝ
```

**theorem `agrees_main:40`** — docstring:

```
/-- The new step exactly recovers main's scalar step for common off-diagonal B. -/
```

```
theorem agrees_main (n d : ℕ) (dt omega b : ℝ) (B : Fin n → Fin n → ℝ)
    (hB : ∀ i j, i ≠ j → B i j = clippedWeight b)
    (x : ℕ → Fin n → ℝ) (k : ℕ) (i : Fin n) :
    phaseStepW n d dt omega B x k i = phaseStep n d dt omega b x k i
```

**def `row:54`**

```
def row (n : ℕ) (B : Fin n → Fin n → ℝ) (i : Fin n) : ℝ
```

**def `linearStep:57`**

```
def linearStep (n d : ℕ) (dt : ℝ) (B : Fin n → Fin n → ℝ)
    (v : ℕ → Fin n → ℝ) (k : ℕ) (i : Fin n) : ℝ
```

**def `iterate:62`**

```
def iterate (n d : ℕ) (dt : ℝ) (B : Fin n → Fin n → ℝ)
    (v : ℕ → Fin n → ℝ) : ℕ → (ℕ → Fin n → ℝ)
  | 0 => v
  | t + 1 => linearStep n d dt B (iterate n d dt B v t)

/-- Weighted head derivative at the prepared rotating orbit. -/
```

**theorem `weighted_head_derivative:68`** — docstring:

```
/-- Weighted head derivative at the prepared rotating orbit. -/
```

```
theorem weighted_head_derivative (n d : ℕ) (dt omega Omega theta : ℝ)
    (B : Fin n → Fin n → ℝ) (hdiag : ∀ i, B i i = 0)
    (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => phaseHeadW n d dt omega B (orbitPath n dt Omega theta v t) i)
      ((1 - dt * row n B i * Real.cos ((d : ℝ) * dt * Omega)) * v 0 i +
        dt * Real.cos ((d : ℝ) * dt * Omega) * ∑ j, B i j * v d j) 0
```

**theorem `weighted_step_derivative:101`** — docstring:

```
/-- Full step derivative at Ω=0; retained slots use main's history derivative. -/
```

```
theorem weighted_step_derivative (n d : ℕ) (dt omega theta : ℝ)
    (B : Fin n → Fin n → ℝ) (hdiag : ∀ i, B i i = 0)
    (v : ℕ → Fin n → ℝ) (k : ℕ) (i : Fin n) :
    HasDerivAt (fun t => phaseStepW n d dt omega B (orbitPath n dt 0 theta v t) k i)
      (linearStep n d dt B v k i) 0
```

**theorem `window_step:113`** — docstring:

```
/-- One step is a convex combination of current and delayed components. -/
```

```
theorem window_step (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ)
    (v : ℕ → Fin n → ℝ) (hdt : 0 ≤ dt) (hB : ∀ i j, 0 ≤ B i j)
    (hrow : ∀ i, dt * row n B i ≤ 1) (_hM : 0 ≤ M)
    (hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M) :
    ∀ k, k ≤ d → ∀ i, |linearStep n d dt B v k i| ≤ M
```

**theorem `window_all_steps:143`**

```
theorem window_all_steps (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ)
    (v : ℕ → Fin n → ℝ) (hdt : 0 ≤ dt) (hB : ∀ i j, 0 ≤ B i j)
    (hrow : ∀ i, dt * row n B i ≤ 1) (hM : 0 ≤ M)
    (hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M) :
    ∀ t k, k ≤ d → ∀ i, |iterate n d dt B v t k i| ≤ M
```

**theorem `guard_row_bound:154`** — docstring:

```
/-- Guard algebra; valid for both gate branches on non-raising exact-real steps. -/
```

```
theorem guard_row_bound (a q delta tol r : ℝ) (hq : 0 < q)
    (hguard : delta - tol ≤ a - q * r) : r ≤ (a - delta + tol) / q
```

**theorem `growth_witness:160`** — docstring:

```
/-- For d≥1, a failing row has an exact head growth witness. -/
```

```
theorem growth_witness (n d : ℕ) (dt : ℝ) (B : Fin n → Fin n → ℝ)
    (i : Fin n) (hd : 0 < d) (hr : 1 < dt * row n B i) :
    let v : ℕ → Fin n → ℝ := fun k _ => if k = 0 then 1 else -1
    (∀ k, k ≤ d → ∀ j, |v k j| ≤ 1) ∧
    |linearStep n d dt B v 0 i| = 2 * dt * row n B i - 1 ∧
    1 < |linearStep n d dt B v 0 i|
```

**theorem `probe_linearStep_values:195`** — docstring:

```
/-- `linearStep` with `n = 1`, `d = 1`, `dt = 1/2`, `B = 1`, window `(1, 3)`: head
`(1 - 1/2)·1 + (1/2)·3 = 2`, slot 1 copies slot 0. `1 + dt·row` gives `3`, reading slot 0 in the sum
gives `1`, a row sum without the diagonal gives `5/2`, an unshifted slot 1 gives `3`. -/
```

```
theorem probe_linearStep_values :
    linearStep 1 1 (1/2) (fun _ _ => 1) (fun k _ => if k = 0 then 1 else 3) 0 0 = 2 ∧
      linearStep 1 1 (1/2) (fun _ _ => 1) (fun k _ => if k = 0 then 1 else 3) 1 0 = 1
```

**theorem `probe_phaseHeadW_value:202`** — docstring:

```
/-- Head with `dt = 2`, `ω = 1/4`, `B = 1/2` on `EngineStepRef.probeHist`: one delayed neighbour,
so `2·(1/4 + 1/2) = 3/2`. Reading the current slot of the neighbour gives `1/2`. -/
```

```
theorem probe_phaseHeadW_value :
    phaseHeadW 2 1 2 (1/4) (fun _ _ => 1/2) probeHist 0 = 3/2
```

**theorem `false_window_step_no_row:210`** — docstring:

```
/-- Dropping the row condition from `window_step` is false (`n = 1`, `B = 2`, `dt = 1`: head
`-3`). -/
```

```
theorem false_window_step_no_row :
    ¬ (∀ (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (_hdt : 0 ≤ dt)
      (_hB : ∀ i j, 0 ≤ B i j) (_hrow : True) (_hM : 0 ≤ M)
      (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ k, k ≤ d → ∀ i, |linearStep n d dt B v k i| ≤ M)
```

**theorem `false_window_step_no_nonneg:222`** — docstring:

```
/-- Dropping `0 ≤ B` from `window_step` is false (`n = 2`, `B = [[1,-1],[-1,1]]`, row sums `0`). -/
```

```
theorem false_window_step_no_nonneg :
    ¬ (∀ (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (_hdt : 0 ≤ dt)
      (_hB : True) (_hrow : ∀ i, dt * row n B i ≤ 1) (_hM : 0 ≤ M)
      (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ k, k ≤ d → ∀ i, |linearStep n d dt B v k i| ≤ M)
```

**theorem `false_window_step_no_dt:236`** — docstring:

```
/-- Dropping `0 ≤ dt` from `window_step` is false (`n = 1`, `B = 1`, `dt = -1`: head `3`). -/
```

```
theorem false_window_step_no_dt :
    ¬ (∀ (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (_hdt : True)
      (_hB : ∀ i j, 0 ≤ B i j) (_hrow : ∀ i, dt * row n B i ≤ 1) (_hM : 0 ≤ M)
      (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ k, k ≤ d → ∀ i, |linearStep n d dt B v k i| ≤ M)
```

**theorem `false_window_all_no_row:249`** — docstring:

```
/-- Dropping the row condition from `window_all_steps` is false (`n = 1`, `B = 2`, `dt = 1`,
`t = 1`: head `-3`). Audit note N5. -/
```

```
theorem false_window_all_no_row :
    ¬ (∀ (n d : ℕ) (dt M : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (_hdt : 0 ≤ dt)
      (_hB : ∀ i j, 0 ≤ B i j) (_hrow : True) (_hM : 0 ≤ M)
      (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ t k, k ≤ d → ∀ i, |iterate n d dt B v t k i| ≤ M)
```

## `#print axioms` commands (comment-blanked count; each theorem has exactly one)

- `HeteroStepRef:179`: `#print axioms agrees_main`
- `HeteroStepRef:180`: `#print axioms weighted_head_derivative`
- `HeteroStepRef:181`: `#print axioms weighted_step_derivative`
- `HeteroStepRef:182`: `#print axioms window_step`
- `HeteroStepRef:183`: `#print axioms window_all_steps`
- `HeteroStepRef:184`: `#print axioms guard_row_bound`
- `HeteroStepRef:185`: `#print axioms growth_witness`
- `HeteroStepRef:260`: `#print axioms false_window_all_no_row`
- `HeteroStepRef:261`: `#print axioms probe_linearStep_values`
- `HeteroStepRef:262`: `#print axioms probe_phaseHeadW_value`
- `HeteroStepRef:263`: `#print axioms false_window_step_no_row`
- `HeteroStepRef:264`: `#print axioms false_window_step_no_nonneg`
- `HeteroStepRef:265`: `#print axioms false_window_step_no_dt`

## Does NOT say (real negations)

1. `phaseHeadW` and `phaseStepW` model the unwrapped fixed-B head only: the modulo reduction of the engine theta update (`np.mod` at engine `:836-839`) is not mirrored here, and the module docstring `HeteroStepRef:28-29` excludes modulo, shuffle, B dynamics and the gate in its own words.
2. `agrees_main` identifies `phaseStepW` with `EngineStepRef.phaseStep` under `∀ i j, i ≠ j → B i j = clippedWeight b` (a common off-diagonal weight); matrices with unequal off-diagonal entries are outside the statement.
3. `window_step` and `window_all_steps` hold under `0 ≤ dt`, `∀ i j, 0 ≤ B i j` and `∀ i, dt * row n B i ≤ 1`; the `false_window_*` theorems refute exactly the weakened forms that drop each of these hypotheses.
4. `growth_witness` constructs one explicit failing-row growth witness for `0 < d` and `1 < dt * row n B i`; a classification of all violating rows is not part of the statement.
5. The signature of `phaseHeadW` does not constrain the diagonal of `B` (its sum erases `i`), while `weighted_head_derivative` and `weighted_step_derivative` assume `hdiag : ∀ i, B i i = 0`; `window_step` does not mention the diagonal.
6. Clipping of `B` is not modelled here; the module docstring `HeteroStepRef:29` records "B is not clipped here."

## Notes

- The window convention: slot `0` is the newest (current) value and slot `d` the oldest — `linearStep:57` maps output slot `k ≥ 1` to input slot `k-1` and the head reads `v d j`; probe docstrings `HeteroStepRef:193` ("slot 1 copies slot 0") and `HeteroStepRef:200` ("one delayed neighbour") fix the reading. This is the reverse numbering of `ReachableQueue` (there index `0` is oldest).
- `probe_linearStep_values:195` and `probe_phaseHeadW_value:202` are closed-number value probes; the `false_*` theorems are mutation-harness witnesses (module docstring reference: SPEC §17).
