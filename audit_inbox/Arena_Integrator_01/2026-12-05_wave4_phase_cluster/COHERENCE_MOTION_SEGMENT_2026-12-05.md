# Wave 4 segment: CoherenceMotion results, witnesses and negations

Written 2026-12-05T12:15:53Z GMT (`date -u`). Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Predictions **NOT BLIND**. This add-only file supplies all 43 previously UNREVIEWED individual interpretations for `CoherenceMotion.lean`; its seven private helpers are labelled. The original inventory is unchanged.

For each item: ledger **NONE by file-level rule**, proposal **NOTE ONLY**. Search scope: all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460`, token-boundary matching full source path, basename, qualified module and theorem name. This is not an exhaustive semantic prose search. Signatures and lines are from the JSON and checked against the Git blob; section-variable binders are not elaborated. Red-team statements are source reasoning and were not tested by mutation runs.

The file’s own N1 at lines 43–47 says the speed bounds use any unit input and do not use phase structure, delay, omega, B or the gate. A preserved general bound is not evidence that a wrong-wiring mutation has passed a Lean or Python test.

## `complex_step_bounds` — line 93 @ `2c4a460`

```lean
theorem complex_step_bounds (alpha : ℝ) (C z : ℂ) (ha0 : 0 ≤ alpha)
    (ha1 : alpha ≤ 1) (hz : ‖z‖ = 1) :
    alpha * ‖C‖ - (1-alpha) ≤ ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ∧
      ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ≤ alpha * ‖C‖ + (1-alpha)
```

**Says:** With alpha in [0,1] and an arbitrary unit-modulus complex input, the next complex norm lies between the stated affine bounds.
**Does NOT say / red-team:** This bound does not depend on phases, delay, frequencies, B or the gate; a swapped phase index, wrong history slot or omitted real offset still gives unit-modulus input and can satisfy it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `reported_nonneg` — line 109 @ `2c4a460`

```lean
theorem reported_nonneg (C : V → V → ℂ) (i j : V) :
    0 ≤ PhaseCoherence.reported C i j
```

**Says:** The reported value of any complex accumulator is nonnegative.
**Does NOT say / red-team:** This is a property of reporting an arbitrary matrix and does not check how phase inputs were wired; upstream slot or offset changes leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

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

**Says:** For alpha in [0,1], one reported-coherence step lies between the displayed affine lower and upper bounds.
**Does NOT say / red-team:** The bound follows from unit-modulus inputs, not their correct wiring; a wrong slot, index swap or omitted real offset can leave it valid.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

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

**Says:** The signed change in one reported-coherence step lies between the displayed state-dependent bounds.
**Does NOT say / red-team:** These are general unit-input bounds rather than evidence of the phase wiring; unit phasors from swapped indices or a missing offset can still satisfy them.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `reported_step_abs_state_bound` — line 158 @ `2c4a460`

```lean
theorem reported_step_abs_state_bound (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j -
        PhaseCoherence.reported C i j| ≤ (1-alpha)*(1 + PhaseCoherence.reported C i j)
```

**Says:** The absolute change in reported coherence is at most the displayed bound depending on the current reported value.
**Does NOT say / red-team:** This is a unit-input bound and does not determine which phase or history slot produced the input; wiring mutations preserving unit modulus can survive.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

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

**Says:** Each successive reported trace value satisfies the displayed affine one-step sandwich.
**Does NOT say / red-team:** This trace bound relies on the unit-input property, not correct phase wiring; a wrong-slot unit phasor can still satisfy it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_step_abs_state_bound` — line 184 @ `2c4a460`

```lean
theorem trace_step_abs_state_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      (1-alpha)*(1 + rTrace alpha C0 d x0 u omega tau n i j)
```

**Says:** The absolute change between consecutive reported trace values is bounded by the displayed current-state expression.
**Does NOT say / red-team:** A unit-modulus phasor made with swapped phases or a dropped offset can obey the same bound, so it does not validate wiring.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_step_abs_le` — line 194 @ `2c4a460`

```lean
theorem trace_step_abs_le (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      2*(1-alpha)
```

**Says:** With alpha in range and unit-disk initial coherence, each step changes the reported value by at most twice one minus alpha.
**Does NOT say / red-team:** It does not say phase locking occurs or that input wiring is correct; the same bound applies to arbitrary unit inputs.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_step_abs_le_min` — line 207 @ `2c4a460`

```lean
theorem trace_step_abs_le_min (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      min 1 (2*(1-alpha))
```

**Says:** With the stated alpha and initial-coherence assumptions, the step change is bounded by the minimum of one and twice one minus alpha.
**Does NOT say / red-team:** It is a general unit-input speed limit, not a closed-loop dynamics or wiring proof; swapped indices, wrong slots and omitted offsets can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_diagonal` — line 225 @ `2c4a460`

```lean
theorem trace_diagonal (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i : V) :
    rTrace alpha C0 d x0 u omega tau n i i = 0
```

**Says:** The diagonal of the reported coherence trace is zero at every time.
**Does NOT say / red-team:** This follows from the reporting definition and can survive arbitrary phase-input wiring changes; it does not establish engine trajectory equivalence.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_rise_bound` — line 232 @ `2c4a460`

```lean
theorem trace_rise_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 - rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 - rTrace alpha C0 d x0 u omega tau n i j
```

**Says:** For alpha in range, the gap from one is bounded below by alpha to the nth power times the initial gap.
**Does NOT say / red-team:** This is a general unit-input envelope rather than a claim of convergence or correct phase wiring; a different unit-phasor input can also satisfy it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `trace_fall_bound` — line 247 @ `2c4a460`

```lean
theorem trace_fall_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 + rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 + rTrace alpha C0 d x0 u omega tau n i j
```

**Says:** For alpha in range, one plus the reported trace is bounded below by alpha to the nth power times its initial value.
**Does NOT say / red-team:** This unit-input envelope does not prove a particular engine decay or phase wiring; wrong-slot unit inputs can still satisfy it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_phase_zero` — line 267 @ `2c4a460` — private

```lean
private theorem value_phase_zero (n : ℕ) (i : Fin 2) :
    Phase.phaseTrace valueX valueU n i = 0
```

**Says:** For the specified zero-initial, zero-increment witness, the model phase is zero at every time and node.
**Does NOT say / red-team:** This private helper does not check the engine increment; because the witness is uniform and static, swapped node or delay indices can leave it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_input` — line 276 @ `2c4a460` — private

```lean
private theorem value_input (n : ℕ) (i j : Fin 2) :
    PhaseCoherence.coherenceInput 1 valueX valueU valueOmega Real.pi n i j = -1
```

**Says:** The specified zero-phase, unit-frequency and pi-offset witness has coherence input minus one for every time and pair.
**Does NOT say / red-team:** This private helper is not a general wiring proof; swapping the nodes or history slots in this static uniform witness can leave its value unchanged, while removing its nonzero offset changes the value.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_first_gen` — line 288 @ `2c4a460` — private

```lean
private theorem value_first_gen (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*C i j - ((1-alpha : ℝ) : ℂ)
```

**Says:** For the specified phase witness and an arbitrary initial complex matrix, the first coherence step has the displayed affine value.
**Does NOT say / red-team:** This private helper is a one-step exact-real identity for a witness, not a Python trajectory; its static uniform phase input can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_first` — line 296 @ `2c4a460` — private

```lean
private theorem value_first (alpha : ℝ) (c : ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha (valueC c) 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*c - ((1-alpha : ℝ) : ℂ)
```

**Says:** For a constant complex initial witness, the first coherence step has the displayed value.
**Does NOT say / red-team:** This private fixed-witness identity does not establish engine wiring; its uniform phase inputs can hide swapped nodes or history slots.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_zero` — line 301 @ `2c4a460` — private

```lean
private theorem value_zero (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 0 = C
```

**Says:** For the specified witness, the coherence trace at time zero is its supplied initial matrix.
**Does NOT say / red-team:** This private start-value identity precedes the first input and therefore survives changes to phase wiring, including a wrong slot or omitted offset.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_half_drop` — line 308 @ `2c4a460`

```lean
theorem probe_half_drop : Rval (1/2) 1 0 = 1 ∧ Rval (1/2) 1 1 = 0
```

**Says:** In the stated alpha-one-half witness, reported coherence falls from one to zero in one step.
**Does NOT say / red-team:** This is one exact-real witness, not a claim about every engine trajectory; its static uniform phase input can hide a node-index swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_half_increase` — line 312 @ `2c4a460`

```lean
theorem probe_half_increase : Rval (1/2) 0 0 = 0 ∧ Rval (1/2) 0 1 = 1/2
```

**Says:** In the stated alpha-one-half witness, reported coherence increases from zero to one-half in one step.
**Does NOT say / red-team:** This one witness does not establish the engine drives the same input; static uniform phases can hide swapped indices or history slots.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `factor_two_attained` — line 318 @ `2c4a460`

```lean
theorem factor_two_attained (alpha : ℝ) (hh : 1 / 2 ≤ alpha) (ha1 : alpha ≤ 1) :
    |Rval alpha 1 1 - Rval alpha 1 0| = 2*(1-alpha)
```

**Says:** For the specified witness and alpha in the stated range, the absolute one-step change equals twice one minus alpha.
**Does NOT say / red-team:** It shows attainability in one specified step, not sustained equality or engine evolution; swapping uniform phase nodes can preserve the witness.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `increase_factor_attained` — line 329 @ `2c4a460`

```lean
theorem increase_factor_attained (alpha : ℝ) (ha1 : alpha ≤ 1) :
    Rval alpha 0 1 - Rval alpha 0 0 = 1-alpha
```

**Says:** For the specified zero-start witness and stated alpha upper bound, the one-step increase equals one minus alpha.
**Does NOT say / red-team:** This is an exact-real witness, not a general increase law; its uniform phase data can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `value_second` — line 339 @ `2c4a460` — private

```lean
private theorem value_second (i j : Fin 2) :
    PhaseCoherence.coherenceTrace (3/4) (valueC 1) 1 valueX valueU valueOmega Real.pi 2 i j =
      1/8
```

**Says:** For the specified alpha-three-quarters constant witness, the complex coherence at time two is one-eighth.
**Does NOT say / red-team:** This private two-step result does not verify engine wiring; swapping nodes in the static uniform input can preserve the stated value.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_two_step` — line 348 @ `2c4a460`

```lean
theorem probe_two_step : Rval (3/4) 1 0 = 1 ∧ Rval (3/4) 1 2 = 1/8
```

**Says:** For the specified alpha-three-quarters witness, reported coherence is one at time zero and one-eighth at time two.
**Does NOT say / red-team:** It is a particular two-step probe, not an engine rollout; a row/column swap can remain invisible in its uniform input.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `factor_one_refuted` — line 352 @ `2c4a460`

```lean
theorem factor_one_refuted : ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ 1-(1/2 : ℝ)
```

**Says:** The stated one-step alpha-one-half witness violates the proposed absolute bound of one minus alpha.
**Does NOT say / red-team:** It refutes that displayed bound for the witness, not every possible tighter bound; the uniform probe can survive a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `increase_only_abs_refuted` — line 356 @ `2c4a460`

```lean
theorem increase_only_abs_refuted :
    ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ (1-(1/2 : ℝ))*(1-Rval (1/2) 1 0)
```

**Says:** The stated witness violates applying the displayed increase-only expression as an absolute-change bound.
**Does NOT say / red-team:** It does not refute the signed increase inequality under its full assumptions; its uniform input can hide swapped nodes.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `negative_alpha_upper_refuted` — line 361 @ `2c4a460`

```lean
theorem negative_alpha_upper_refuted :
    ¬ Rval (-1) 1 1 ≤ (-1 : ℝ)*Rval (-1) 1 0 + (1-(-1 : ℝ))
```

**Says:** The selected negative-alpha witness violates the displayed affine upper bound.
**Does NOT say / red-team:** It does not refute the bound under its stated nonnegative-alpha hypothesis; swapping uniform probe nodes can preserve this counterexample.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `alpha_gt_one_upper_refuted` — line 367 @ `2c4a460`

```lean
theorem alpha_gt_one_upper_refuted :
    ¬ Rval 2 0 1 ≤ (2 : ℝ)*Rval 2 0 0 + (1-(2 : ℝ))
```

**Says:** The selected alpha-two witness violates the displayed affine upper bound.
**Does NOT say / red-team:** It does not refute the bound when alpha is within [0,1]; the static uniform witness can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `nonunit_initial_refuted` — line 373 @ `2c4a460`

```lean
theorem nonunit_initial_refuted :
    ¬ |Rval (1/2) 3 1 - Rval (1/2) 3 0| ≤ 2*(1-(1/2 : ℝ))
```

**Says:** The specified initial accumulator outside the unit disk violates the displayed two-times-one-minus-alpha change bound.
**Does NOT say / red-team:** It does not refute the theorem with its unit-disk initial hypothesis; its uniform phase witness can hide swapped nodes.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `two_step_one_allowance_refuted` — line 379 @ `2c4a460`

```lean
theorem two_step_one_allowance_refuted :
    ¬ |Rval (3/4) 1 2 - Rval (3/4) 1 0| ≤ 2*(1-(3/4 : ℝ))
```

**Says:** The specified two-step change violates using a single one-step allowance for the entire interval.
**Does NOT say / red-team:** It does not refute the separate one-step bound applied to each step; uniform witness data can hide node-index swaps.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_diagonal_zero` — line 385 @ `2c4a460`

```lean
theorem probe_diagonal_zero :
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 0 0 0 = 0 ∧
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 0
```

**Says:** The two displayed diagonal reported-trace values in the witness are zero.
**Does NOT say / red-team:** This reporting-diagonal property does not pin phase input wiring; a swapped index, wrong slot or omitted offset can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `diagonal_one_refuted` — line 391 @ `2c4a460`

```lean
theorem diagonal_one_refuted :
    ¬ rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 1
```

**Says:** The specified diagonal reported value is not one.
**Does NOT say / red-team:** This is about the reporting diagonal rather than phase-input correctness; wrong-slot or omitted-offset variants can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `half_increase_upper_refuted` — line 396 @ `2c4a460`

```lean
theorem half_increase_upper_refuted :
    ¬ Rval (1/2) 0 1 ≤ (1/2 : ℝ)*Rval (1/2) 0 0 + (1-(1/2 : ℝ))/2
```

**Says:** The specified witness violates the proposed upper bound with the input allowance halved.
**Does NOT say / red-team:** It refutes the particular altered inequality, not the stated full bound; the uniform phase witness can hide swapped nodes.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_state` — line 412 @ `2c4a460`

```lean
theorem probe_asym_state : RvalA (1/2) 0 = 1/2 ∧ RvalA (1/2) 1 = 1/4
```

**Says:** The asymmetric initial-accumulator witness has the two displayed reported values at times zero and one.
**Does NOT say / red-team:** This tests a particular asymmetric state, not all phase-input wiring; the phase increments and frequencies used in this probe are node-uniform, so swapping those phase indices can remain invisible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `alphaE_exact` — line 424 @ `2c4a460`

```lean
theorem alphaE_exact : alphaE = Real.exp (-(857/1500000))
```

**Says:** The defined exact-real alpha equals the exponential with exponent minus 857 over 1500000.
**Does NOT say / red-team:** It does not prove equality to a float64 runtime value or validate phase wiring; changing phase indices or history slots leaves this pure alpha identity untouched.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `alphaE_range` — line 428 @ `2c4a460` — private

```lean
private theorem alphaE_range : 1/2 ≤ alphaE ∧ alphaE < 1
```

**Says:** The defined exact-real alpha is at least one-half and strictly less than one.
**Does NOT say / red-team:** This private numerical fact does not check the engine computation or phase wiring; a wrong phase slot cannot affect its statement.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_speed_limit_value` — line 439 @ `2c4a460`

```lean
theorem engine_speed_limit_value :
    (114 : ℝ)/100000 < 2*(1-alphaE) ∧ 2*(1-alphaE) < 115/100000
```

**Says:** The exact-real value twice one minus alphaE lies strictly between the displayed rational bounds.
**Does NOT say / red-team:** This numerical fact does not establish actual engine speed or float64 equality; any phase-wiring change leaves the alpha-only statement untouched.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_factor_two_attained` — line 455 @ `2c4a460`

```lean
theorem engine_factor_two_attained :
    |Rval alphaE 1 1 - Rval alphaE 1 0| = 2*(1-alphaE)
```

**Says:** For the specified witness at exact-real alphaE, the absolute one-step change equals twice one minus alphaE.
**Does NOT say / red-team:** It is a single exact-real witness, not a sustained engine-rate result; swapping uniformly defined phase inputs can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_step_value` — line 468 @ `2c4a460`

```lean
theorem engine_step_value :
    (114 : ℝ)/100000 < |Rval alphaE 1 1 - Rval alphaE 1 0| ∧
      |Rval alphaE 1 1 - Rval alphaE 1 0| < 115/100000
```

**Says:** The displayed one-step change in the alphaE witness lies strictly between the stated rational bounds.
**Does NOT say / red-team:** It is an exact-real witness and does not prove a float64 trajectory or sustained rate; its uniform phase input can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_factor_one_refuted` — line 474 @ `2c4a460`

```lean
theorem engine_factor_one_refuted :
    ¬ |Rval alphaE 1 1 - Rval alphaE 1 0| ≤ 1-alphaE
```

**Says:** The alphaE witness violates the proposed one-minus-alpha absolute-change bound.
**Does NOT say / red-team:** This refutes only the displayed bound at the stated witness, not every stronger bound; its uniform phase inputs can hide swapped indices.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_pow_1213_gt_half` — line 483 @ `2c4a460`

```lean
theorem engine_pow_1213_gt_half : (1:ℝ)/2 < alphaE ^ 1213
```

**Says:** The exact-real alphaE raised to 1213 is strictly greater than one-half.
**Does NOT say / red-team:** This is a numerical inequality, not a phase-wiring or runtime trajectory check; wrong-slot changes leave it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_pow_1214_lt_half` — line 497 @ `2c4a460`

```lean
theorem engine_pow_1214_lt_half : alphaE ^ 1214 < (1:ℝ)/2
```

**Says:** The exact-real alphaE raised to 1214 is strictly less than one-half.
**Does NOT say / red-team:** It does not establish the engine’s float64 power or phase input; phase-index mutations leave this alpha-only statement unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_rise_half_not_before_1214` — line 513 @ `2c4a460`

```lean
theorem engine_rise_half_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 0) (n : ℕ) (hn : n ≤ 1213) :
    rTrace alphaE C0 d x0 u omega tau n i j < 1/2
```

**Says:** At exact-real alphaE, a trace starting with reported value zero remains strictly below one-half through all stated times up to 1213.
**Does NOT say / red-team:** It does not establish that an engine starts in or follows this exact trace; this unit-input bound can survive swapped indices, a wrong slot or omitted real offset.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `engine_fall_zero_not_before_1214` — line 526 @ `2c4a460`

```lean
theorem engine_fall_zero_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 1) (n : ℕ) (hn : n ≤ 1213) :
    0 < rTrace alphaE C0 d x0 u omega tau n i j
```

**Says:** At exact-real alphaE, a trace starting with reported value one stays strictly above zero through all stated times up to 1213.
**Does NOT say / red-team:** It does not establish engine trajectory equality or phase locking; the bound can survive wiring changes that continue to produce unit inputs.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## Updated remaining work

At `2c4a460`, the 43 CoherenceMotion interpretations are now supplied here; the 50 PhaseCoherence interpretations are in the two preceding segments and the six PhaseIncrement interpretations in the original inventory. The 21 FrequencyLock explanations still need individual mutation-survival checks, and prose-level ledger adjudication remains UNREVIEWED. Earlier STATUS files are historical snapshots. Engine, Lean build, axiom checks, tests, and mutation harness: **NOT RUN**.
