# INVENTORY — HeteroGuard (DIRECTION-03 Part A)

Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Path at pin: `lean/AIEFGateCore/AIEFGateCore/HeteroGuard.lean`.
Git blob `094af09336ec4c237cd553c4b5cea8cbe033ae61`; sha256 `e7b670d0dd16c2db6ff94b3887d8f777aa596c3238a7ec791f4d5c4f2750fb03`; 82 lines.
Counts from my own extraction (`evidence_files/d03_extraction_2c4a460.json`, d02 counting rule: comments blanked before matching; line numbers 1-based at the kind keyword).

| Quantity | Lead extraction | My extraction | Match |
|---|---:|---:|---|
| theorems | 4 | 4 | ✓ |
| lemmas | 0 | 0 | ✓ |
| private | 0 | 0 | ✓ |
| def | 0 | 0 | ✓ |
| abbrev | 0 | 0 | ✓ |
| `#print axioms` commands | 4 (lines 44–45, 78–79) | 4 | ✓ |
| lines | 82 | 82 | ✓ |

## Imports

- `import AIEFGateCore.HeteroStepRef`

## Module header (verbatim)

Lines 8-18:

```
/-!
# Gap guard implies the heterogeneous row condition (Arena D17)

Research candidate (shares the `HeteroStepRef` namespace). The exact-real gap guard `δ - tol ≤ a -
q·row_i` with `0 < q` and `dt·((a - δ + tol)/q) ≤ 1` gives the all-time window invariant of
`HeteroStepRef`; the engine default constants satisfy the cap (exact rationals). Not the float64
guard or adaptive B. `false_*` witnesses appended (SPEC §17).

Source: audit-inbox `41335f0` MERGE_MANIFEST, verdict D17, deposit sha256 `9ebe0002…`; proofs and
statements unchanged from the deposit.
-/
```

Lines 47-47:

```
/-! ### Negations used by the mutation harness (SPEC §17) -/
```

## Declarations (verbatim signatures, line at the kind keyword)

**theorem `guarded_window_all_steps:25`** — docstring:

```
/-- The guard bound implies the fixed-B model's all-time window invariant. -/
```

```
theorem guarded_window_all_steps (n d : ℕ) (dt M a q delta tol : ℝ)
    (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ)
    (hdt : 0 ≤ dt) (hB : ∀ i j, 0 ≤ B i j) (hq : 0 < q)
    (hguard : ∀ i, delta - tol ≤ a - q * row n B i)
    (hcap : dt * ((a - delta + tol) / q) ≤ 1)
    (hM : 0 ≤ M) (hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M) :
    ∀ t k, k ≤ d → ∀ i, |iterate n d dt B v t k i| ≤ M
```

**theorem `engine_constants_safe:40`** — docstring:

```
/-- Exact-rational comparison for the read default constants. -/
```

```
theorem engine_constants_safe :
    (1 / 100 : ℝ) * ((1 - 1 / 20 + 1 / 1000000000) / (3 / 2)) < 1
```

**theorem `false_guarded_no_cap:51`** — docstring:

```
/-- Dropping the cap from `guarded_window_all_steps` is false (`n = 1`, `B = 2`, `a = 2`, `q =
1`). -/
```

```
theorem false_guarded_no_cap :
    ¬ (∀ (n d : ℕ) (dt M a q delta tol : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ)
      (_hdt : 0 ≤ dt) (_hB : ∀ i j, 0 ≤ B i j) (_hq : 0 < q)
      (_hguard : ∀ i, delta - tol ≤ a - q * row n B i) (_hcap : True)
      (_hM : 0 ≤ M) (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ t k, k ≤ d → ∀ i, |iterate n d dt B v t k i| ≤ M)
```

**theorem `false_guarded_no_q:65`** — docstring:

```
/-- Dropping `0 < q` from `guarded_window_all_steps` is false (`q = 0`: the cap reads `dt·0 ≤
1`). -/
```

```
theorem false_guarded_no_q :
    ¬ (∀ (n d : ℕ) (dt M a q delta tol : ℝ) (B : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ)
      (_hdt : 0 ≤ dt) (_hB : ∀ i j, 0 ≤ B i j) (_hq : True)
      (_hguard : ∀ i, delta - tol ≤ a - q * row n B i)
      (_hcap : dt * ((a - delta + tol) / q) ≤ 1)
      (_hM : 0 ≤ M) (_hv : ∀ k, k ≤ d → ∀ i, |v k i| ≤ M),
      ∀ t k, k ≤ d → ∀ i, |iterate n d dt B v t k i| ≤ M)
```

## `#print axioms` commands (comment-blanked count; each theorem has exactly one)

- `HeteroGuard:44`: `#print axioms guarded_window_all_steps`
- `HeteroGuard:45`: `#print axioms engine_constants_safe`
- `HeteroGuard:78`: `#print axioms false_guarded_no_cap`
- `HeteroGuard:79`: `#print axioms false_guarded_no_q`

## Does NOT say (real negations)

1. `engine_constants_safe` is an exact-rational inequality over five rational literals; the engine's float64 gate comparison does not occur in this module, and the module docstring `HeteroGuard:13-14` says "Not the float64 guard or adaptive B."
2. `guarded_window_all_steps` derives the window invariant from the hypotheses `hguard` and `hcap`; whether the engine's float64 step satisfies `hguard` is not established in this module.
3. The engine capacity `(a - delta) / q` (no `+ tol`, engine `:166-169`) is not the expression compared in `engine_constants_safe`; the module's expression is the guard form `dt * ((a - delta + tol) / q)` of `hcap` at `HeteroGuard:29`.
4. `false_guarded_no_cap` and `false_guarded_no_q` refute only the two weakened forms they name (dropped cap; dropped `0 < q`); other hypothesis drops are not addressed here.

## Notes

- `HeteroGuard` shares the `AIEFGate.HeteroStepRef` namespace (docstring `HeteroGuard:11` "shares the `HeteroStepRef` namespace"), so its four theorems live under `AIEFGate.HeteroStepRef.*` despite the file name.
- `engine_constants_safe:40` writes the tolerance as `1 / 1000000000`; the direction's rendering `1/10^9` denotes the same rational.
