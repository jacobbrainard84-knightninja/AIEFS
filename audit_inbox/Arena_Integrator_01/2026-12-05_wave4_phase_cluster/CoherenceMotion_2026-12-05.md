# Wave 4 source inventory — CoherenceMotion

Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. **INCOMPLETE unless individual Says and Does NOT say items are filled in.** Prediction is NOT BLIND. Verbatim signatures and lines below are from the extraction JSON; variables declared in surrounding sections are not elaborated by the text extractor. Private items are retained. Engine and Lean build NOT RUN.

Per-declaration preliminary file-level ledger verdict: **NONE** within the scoped search of all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460` for the exact path, basename, module and declaration name, token-boundary matching. This is a textual absence, not proof of absence of related prose. Proposed action for each item: **NOTE ONLY**, not a registry change.

## `complex_step_bounds` — line 93 @ `2c4a460`

```lean
theorem complex_step_bounds (alpha : ℝ) (C z : ℂ) (ha0 : 0 ≤ alpha)
    (ha1 : alpha ≤ 1) (hz : ‖z‖ = 1) :
    alpha * ‖C‖ - (1-alpha) ≤ ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ∧
      ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ≤ alpha * ‖C‖ + (1-alpha)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_nonneg` — line 109 @ `2c4a460`

```lean
theorem reported_nonneg (C : V → V → ℂ) (i j : V) :
    0 ≤ PhaseCoherence.reported C i j
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_step_bounds` — line 117 @ `2c4a460`

```lean
theorem reported_step_bounds (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha * PhaseCoherence.reported C i j - (1-alpha) ≤
      PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j ∧
    PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j ≤
      alpha * PhaseCoherence.reported C i j + (1-alpha)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_step_signed` — line 147 @ `2c4a460`

```lean
theorem reported_step_signed (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    -(1-alpha)*(1 + PhaseCoherence.reported C i j) ≤
      PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j -
        PhaseCoherence.reported C i j ∧
    PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j -
        PhaseCoherence.reported C i j ≤ (1-alpha)*(1 - PhaseCoherence.reported C i j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_step_abs_state_bound` — line 158 @ `2c4a460`

```lean
theorem reported_step_abs_state_bound (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j -
        PhaseCoherence.reported C i j| ≤ (1-alpha)*(1 + PhaseCoherence.reported C i j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_step_bounds` — line 174 @ `2c4a460`

```lean
theorem trace_step_bounds (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha * rTrace alpha C0 d x0 u omega tau n i j - (1-alpha) ≤
      rTrace alpha C0 d x0 u omega tau (n+1) i j ∧
    rTrace alpha C0 d x0 u omega tau (n+1) i j ≤
      alpha * rTrace alpha C0 d x0 u omega tau n i j + (1-alpha)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_step_abs_state_bound` — line 184 @ `2c4a460`

```lean
theorem trace_step_abs_state_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      (1-alpha)*(1 + rTrace alpha C0 d x0 u omega tau n i j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_step_abs_le` — line 194 @ `2c4a460`

```lean
theorem trace_step_abs_le (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      2*(1-alpha)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_step_abs_le_min` — line 207 @ `2c4a460`

```lean
theorem trace_step_abs_le_min (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      min 1 (2*(1-alpha))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_diagonal` — line 225 @ `2c4a460`

```lean
theorem trace_diagonal (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i : V) :
    rTrace alpha C0 d x0 u omega tau n i i = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_rise_bound` — line 232 @ `2c4a460`

```lean
theorem trace_rise_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 - rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 - rTrace alpha C0 d x0 u omega tau n i j
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `trace_fall_bound` — line 247 @ `2c4a460`

```lean
theorem trace_fall_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 + rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 + rTrace alpha C0 d x0 u omega tau n i j
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_phase_zero` — line 267 @ `2c4a460` — private

```lean
private theorem value_phase_zero (n : ℕ) (i : Fin 2) :
    Phase.phaseTrace valueX valueU n i = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_input` — line 276 @ `2c4a460` — private

```lean
private theorem value_input (n : ℕ) (i j : Fin 2) :
    PhaseCoherence.coherenceInput 1 valueX valueU valueOmega Real.pi n i j = -1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_first_gen` — line 288 @ `2c4a460` — private

```lean
private theorem value_first_gen (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*C i j - ((1-alpha : ℝ) : ℂ)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_first` — line 296 @ `2c4a460` — private

```lean
private theorem value_first (alpha : ℝ) (c : ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha (valueC c) 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*c - ((1-alpha : ℝ) : ℂ)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_zero` — line 301 @ `2c4a460` — private

```lean
private theorem value_zero (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 0 = C
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_half_drop` — line 308 @ `2c4a460`

```lean
theorem probe_half_drop : Rval (1/2) 1 0 = 1 ∧ Rval (1/2) 1 1 = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_half_increase` — line 312 @ `2c4a460`

```lean
theorem probe_half_increase : Rval (1/2) 0 0 = 0 ∧ Rval (1/2) 0 1 = 1/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `factor_two_attained` — line 318 @ `2c4a460`

```lean
theorem factor_two_attained (alpha : ℝ) (hh : 1 / 2 ≤ alpha) (ha1 : alpha ≤ 1) :
    |Rval alpha 1 1 - Rval alpha 1 0| = 2*(1-alpha)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `increase_factor_attained` — line 329 @ `2c4a460`

```lean
theorem increase_factor_attained (alpha : ℝ) (ha1 : alpha ≤ 1) :
    Rval alpha 0 1 - Rval alpha 0 0 = 1-alpha
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `value_second` — line 339 @ `2c4a460` — private

```lean
private theorem value_second (i j : Fin 2) :
    PhaseCoherence.coherenceTrace (3/4) (valueC 1) 1 valueX valueU valueOmega Real.pi 2 i j =
      1/8
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_two_step` — line 348 @ `2c4a460`

```lean
theorem probe_two_step : Rval (3/4) 1 0 = 1 ∧ Rval (3/4) 1 2 = 1/8
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `factor_one_refuted` — line 352 @ `2c4a460`

```lean
theorem factor_one_refuted : ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ 1-(1/2 : ℝ)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `increase_only_abs_refuted` — line 356 @ `2c4a460`

```lean
theorem increase_only_abs_refuted :
    ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ (1-(1/2 : ℝ))*(1-Rval (1/2) 1 0)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `negative_alpha_upper_refuted` — line 361 @ `2c4a460`

```lean
theorem negative_alpha_upper_refuted :
    ¬ Rval (-1) 1 1 ≤ (-1 : ℝ)*Rval (-1) 1 0 + (1-(-1 : ℝ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `alpha_gt_one_upper_refuted` — line 367 @ `2c4a460`

```lean
theorem alpha_gt_one_upper_refuted :
    ¬ Rval 2 0 1 ≤ (2 : ℝ)*Rval 2 0 0 + (1-(2 : ℝ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `nonunit_initial_refuted` — line 373 @ `2c4a460`

```lean
theorem nonunit_initial_refuted :
    ¬ |Rval (1/2) 3 1 - Rval (1/2) 3 0| ≤ 2*(1-(1/2 : ℝ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `two_step_one_allowance_refuted` — line 379 @ `2c4a460`

```lean
theorem two_step_one_allowance_refuted :
    ¬ |Rval (3/4) 1 2 - Rval (3/4) 1 0| ≤ 2*(1-(3/4 : ℝ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_diagonal_zero` — line 385 @ `2c4a460`

```lean
theorem probe_diagonal_zero :
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 0 0 0 = 0 ∧
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `diagonal_one_refuted` — line 391 @ `2c4a460`

```lean
theorem diagonal_one_refuted :
    ¬ rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `half_increase_upper_refuted` — line 396 @ `2c4a460`

```lean
theorem half_increase_upper_refuted :
    ¬ Rval (1/2) 0 1 ≤ (1/2 : ℝ)*Rval (1/2) 0 0 + (1-(1/2 : ℝ))/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_state` — line 412 @ `2c4a460`

```lean
theorem probe_asym_state : RvalA (1/2) 0 = 1/2 ∧ RvalA (1/2) 1 = 1/4
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `alphaE_exact` — line 424 @ `2c4a460`

```lean
theorem alphaE_exact : alphaE = Real.exp (-(857/1500000))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `alphaE_range` — line 428 @ `2c4a460` — private

```lean
private theorem alphaE_range : 1/2 ≤ alphaE ∧ alphaE < 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_speed_limit_value` — line 439 @ `2c4a460`

```lean
theorem engine_speed_limit_value :
    (114 : ℝ)/100000 < 2*(1-alphaE) ∧ 2*(1-alphaE) < 115/100000
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_factor_two_attained` — line 455 @ `2c4a460`

```lean
theorem engine_factor_two_attained :
    |Rval alphaE 1 1 - Rval alphaE 1 0| = 2*(1-alphaE)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_step_value` — line 468 @ `2c4a460`

```lean
theorem engine_step_value :
    (114 : ℝ)/100000 < |Rval alphaE 1 1 - Rval alphaE 1 0| ∧
      |Rval alphaE 1 1 - Rval alphaE 1 0| < 115/100000
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_factor_one_refuted` — line 474 @ `2c4a460`

```lean
theorem engine_factor_one_refuted :
    ¬ |Rval alphaE 1 1 - Rval alphaE 1 0| ≤ 1-alphaE
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_pow_1213_gt_half` — line 483 @ `2c4a460`

```lean
theorem engine_pow_1213_gt_half : (1:ℝ)/2 < alphaE ^ 1213
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_pow_1214_lt_half` — line 497 @ `2c4a460`

```lean
theorem engine_pow_1214_lt_half : alphaE ^ 1214 < (1:ℝ)/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_rise_half_not_before_1214` — line 513 @ `2c4a460`

```lean
theorem engine_rise_half_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 0) (n : ℕ) (hn : n ≤ 1213) :
    rTrace alphaE C0 d x0 u omega tau n i j < 1/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `engine_fall_zero_not_before_1214` — line 526 @ `2c4a460`

```lean
theorem engine_fall_zero_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 1) (n : ℕ) (hn : n ≤ 1213) :
    0 < rTrace alphaE C0 d x0 u omega tau n i j
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.
