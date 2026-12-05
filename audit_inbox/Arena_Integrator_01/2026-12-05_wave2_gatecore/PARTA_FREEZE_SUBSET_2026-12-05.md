# Part A — reviewed Freeze.lean subset (INCOMPLETE batch)

Subject `f1ea145`. Batch prediction **NOT BLIND (evidence partly seen before commit)**. This is a reviewed subset only: the remaining seven files require per-declaration interpretation and proposed actions. Source signatures below quote explicit binders and conclusions together; section-variable binders are not resolved by the extraction. Lean build and engine execution NOT RUN.

Ledger scope for each item: all fields of all 80 rows in `registry/claims.csv` at `f1ea145`, searched for exact full source path, `Freeze.lean`, `AIEFGateCore.Freeze`, and that declaration name, using token boundaries. These are file-level coverage labels, not endorsements of each theorem. Other source files contain identically named declarations; a bare declaration-name hit does not establish which declaration was intended. `RES-FREEZE-GATED` names `Freeze.lean` in `scope_boundary_and_caveat`; no full path hit in `supporting_artifacts` in this search. **CAVEAT ONLY.** Proposed action: **NOTE ONLY**, proposal not a ledger edit.

## upper_geom — line 40 (`f1ea145`)

```lean
lemma upper_geom (x : ℕ → ℝ) (ρ β : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hstep : ∀ n, x (n + 1) ≤ ρ * x n + β) :
    ∀ n, x n - β / (1 - ρ) ≤ ρ ^ n * (x 0 - β / (1 - ρ))
```

An upper affine recurrence obeys a geometric upper bound around its fixed point.
It does not establish the recurrence for engine trajectories.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## eventually_off — line 58 (`f1ea145`)

```lean
theorem eventually_off (x : ℕ → ℝ) (ρ β Bc : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hstep : ∀ n, x (n + 1) ≤ ρ * x n + β) (hgap : β / (1 - ρ) < Bc) :
    ∃ N, ∀ n ≥ N, x n < Bc
```

An upper affine recurrence with fixed point below the threshold is eventually below that threshold.
It does not derive the recurrence or gap from the engine.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## eventually_on — line 78 (`f1ea145`)

```lean
theorem eventually_on (x : ℕ → ℝ) (ρ β Bc : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hstep : ∀ n, ρ * x n + β ≤ x (n + 1)) (hgap : Bc < β / (1 - ρ)) :
    ∃ N, ∀ n ≥ N, Bc < x n
```

A lower affine recurrence with fixed point above the threshold is eventually above that threshold.
It does not derive the lower bound or threshold gap from the engine.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## edge_eventually_off — line 89 (`f1ea145`)

```lean
theorem edge_eventually_off (B u lam : ℕ → ℝ) (h U Bc : ℝ)
    (hh0 : 0 < h) (hh1 : h < 1) (hB0 : 0 ≤ B 0)
    (hlam0 : ∀ n, 0 ≤ lam n) (hlam1 : ∀ n, lam n ≤ 1)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 ((1 - h) * B n + h * u n))
    (hu : ∀ n, u n ≤ U) (hU0 : 0 ≤ U) (hUc : U < Bc) :
    ∃ N, ∀ n ≥ N, B n < Bc
```

A nonnegative gated clamped edge recurrence with a uniformly bounded drive below threshold is eventually below threshold.
It does not establish that an engine trajectory satisfies the drive bound.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## edge_eventually_on — line 117 (`f1ea145`)

```lean
theorem edge_eventually_on (B u lam : ℕ → ℝ) (h κ L Bc : ℝ)
    (hh0 : 0 < h) (hh1 : h < 1) (hκ0 : 0 < κ) (hκ1 : κ ≤ 1)
    (hlam : ∀ n, κ ≤ lam n)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 ((1 - h) * B n + h * u n))
    (hB0 : 0 ≤ B 0) (hu : ∀ n, L ≤ u n) (hL : 0 ≤ L)
    (hgap : Bc < κ * h * L / (1 - κ * (1 - h))) :
    ∃ N, ∀ n ≥ N, Bc < B n
```

A gated clamped edge recurrence with a positive gate floor and sufficiently large drive lower bound eventually stays above threshold.
It does not prove that the engine supplies the assumed positive gate floor or drive bound.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## edge_off — line 144 (`f1ea145`)

```lean
theorem edge_off (B d lam : ℕ → ℝ) (h V Bc : ℝ)
    (hh0 : 0 < h) (hh1 : h < 1) (hB0 : 0 ≤ B 0)
    (hlam0 : ∀ n, 0 ≤ lam n) (hlam1 : ∀ n, lam n ≤ 1)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 ((1 - h) * B n + d n))
    (hd : ∀ n, d n ≤ V) (hV0 : 0 ≤ V) (hVc : V < h * Bc) :
    ∃ N, ∀ n ≥ N, B n < Bc
```

A clamped gated recurrence with a suitably small additive drive upper bound eventually stays below threshold.
It does not prove the drive bound holds for the engine.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.

## edge_on — line 158 (`f1ea145`)

```lean
theorem edge_on (B d lam : ℕ → ℝ) (h κ M Bc : ℝ)
    (hh0 : 0 < h) (hh1 : h < 1) (hκ0 : 0 < κ) (hκ1 : κ ≤ 1)
    (hlam : ∀ n, κ ≤ lam n)
    (hrec : ∀ n, B (n + 1) = lam n * max 0 ((1 - h) * B n + d n))
    (hB0 : 0 ≤ B 0) (hd : ∀ n, M ≤ d n) (hM : 0 ≤ M)
    (hgap : Bc < κ * M / (1 - κ * (1 - h))) :
    ∃ N, ∀ n ≥ N, Bc < B n
```

A clamped gated recurrence with a positive gate floor and sufficiently large additive drive lower bound eventually stays above threshold.
It does not prove the assumed gate floor or drive bound for the engine.
Coverage **CAVEAT ONLY**; search scope and proposal **NOTE ONLY** as stated above.
