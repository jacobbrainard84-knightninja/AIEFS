# Wave 4 segment: FrequencyLock per-theorem wiring checks

Written 2026-12-05T12:17:18Z GMT (`date -u`); subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Predictions **NOT BLIND**. This add-only file supersedes the 21 UNCHECKED wiring notes in `FrequencyLock_2026-12-05.md`; the prior file is unchanged.

`FrequencyLock.lean:53–54`: “The lock is ASSUMED, not derived from the closed-loop dynamics; nothing about `B`, float64, or the Python code. `AUD-RATELAW stays UNEXPLAINED`.” None of the entries establishes that an engine pair locks.

All items: ledger **NONE by file-level rule**, proposal **NOTE ONLY**. Search scope: all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460`, matching the exact full path, basename, qualified module and individual theorem name by token boundary. This scoped text search is not exhaustive semantic discovery. JSON supplies the line and verbatim signature; implicit section variables are not Lean-elaborated. Red-team outcomes are conditional reasoning about specific alterations, **not** executed mutation tests or Lean builds.

## `input_step_of_common_increment` — line 70 @ `2c4a460`

```lean
theorem input_step_of_common_increment
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (n : ℕ) (i j : V) (hn : u n i = c n) (hd : d ≤ n) (hnd : u (n - d) j = c (n - d)) :
    coherenceInput d x0 u omega tau (n + 1) i j =
      coherenceInput d x0 u omega tau n i j * phasor (c n - c (n - d))
```

**Says:** Given the stated present and delayed common increments, the next input equals the current input times the phasor of their difference.
**Does NOT say / red-team:** It does not derive the increments from Python or pin a time-independent frequency offset: removing a static offset consistently multiplies both input terms by the same constant and leaves this ratio identity possible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `coherenceInput_constant_of_periodicPairRate` — line 81 @ `2c4a460`

```lean
theorem coherenceInput_constant_of_periodicPairRate
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c n ∧ u n j = c n)
    (hper : ∀ n, N + d ≤ n → c n = c (n - d))
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

**Says:** If the pair has the assumed shared rate and that rate repeats after the delay, its input is constant from the stated time onward.
**Does NOT say / red-team:** It does not derive the lock or verify the absolute offset: deleting a time-independent offset consistently from both sides can preserve input constancy.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `coherenceInput_constant_of_pairLock` — line 95 @ `2c4a460`

```lean
theorem coherenceInput_constant_of_pairLock
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

**Says:** Under the stated constant common increment assumption, the pair input is constant from N plus the delay onward.
**Does NOT say / red-team:** It does not show an engine pair locks; deleting a static offset consistently changes the constant value but can preserve constancy.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `coherenceTrace_error_of_pairLock` — line 104 @ `2c4a460`

```lean
theorem coherenceTrace_error_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c) (k : ℕ) :
    coherenceTrace alpha C0 d x0 u omega tau (N + d + k) i j -
        coherenceInput d x0 u omega tau (N + d) i j =
      (alpha : ℂ) ^ k * (coherenceTrace alpha C0 d x0 u omega tau (N + d) i j -
        coherenceInput d x0 u omega tau (N + d) i j)
```

**Says:** With a constant pair-lock assumption, the EMA error relative to the locked input evolves as the displayed alpha power.
**Does NOT say / red-team:** It does not derive lock or validate Python wiring; if a static offset is consistently removed from the input and trace, the same constant-input EMA identity can still hold.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `coherenceTrace_norm_of_pairLock` — line 130 @ `2c4a460`

```lean
theorem coherenceTrace_norm_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ ‖coherenceTrace alpha C0 d x0 u omega tau (N + d + k) i j‖
```

**Says:** With the stated pair-lock, alpha and initial-disk hypotheses, the model coherence norm has the stated lower bound.
**Does NOT say / red-team:** It does not prove an engine pair locks; an omitted static real offset still produces a unit phasor and can preserve the conditional constant-input norm bound.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `reported_of_pairLock` — line 155 @ `2c4a460`

```lean
theorem reported_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) {i j : V} (hij : i ≠ j)
    (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ reported (coherenceTrace alpha C0 d x0 u omega tau (N + d + k)) i j
```

**Says:** For distinct locked nodes under the stated alpha and initial-norm conditions, the reported coherence has the stated lower bound.
**Does NOT say / red-team:** It does not derive a lock or establish floating-point engine equivalence; a consistently omitted static offset can preserve the conditional bound for unit inputs.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_unitRate_nonzero` — line 173 @ `2c4a460`

```lean
theorem probe_unitRate_nonzero : unitRate 0 0 ≠ 0
```

**Says:** The displayed unit-rate witness is nonzero.
**Does NOT say / red-team:** This fact only evaluates the rate definition; wrong phase indices, wrong history slots or omitted offsets elsewhere leave it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `pairLock_nonzero_rate` — line 177 @ `2c4a460`

```lean
theorem pairLock_nonzero_rate (x0 : Fin 2 → ℝ) (omega : Fin 2 → ℝ) (tau : ℝ) :
    unitRate 0 0 ≠ 0 ∧ ∀ n, 3 ≤ n → ∀ i j : Fin 2,
      coherenceInput 3 x0 unitRate omega tau n i j =
        coherenceInput 3 x0 unitRate omega tau 3 i j
```

**Says:** The selected nonzero unit-rate example has constant model input from delay three onward.
**Does NOT say / red-team:** This is a constructed witness, not evidence that Python reaches a lock; removing a static offset consistently can change its constant input value without making it nonconstant.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `common_rate_input_not_constant` — line 191 @ `2c4a460`

```lean
theorem common_rate_input_not_constant (n : ℕ) (hn : 1 ≤ n) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (n + 1) 0 1 =
      - coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n 0 1
```

**Says:** In the stated delay-one alternating-rate example, each subsequent input is the negative of the previous input.
**Does NOT say / red-team:** The example has zero frequencies and tau, so deleting its already-zero offset leaves this statement unchanged; it does not check general offset wiring.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `common_rate_input_ne_zero` — line 205 @ `2c4a460`

```lean
theorem common_rate_input_ne_zero (n : ℕ) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n (0 : Fin 2) 1 ≠ 0
```

**Says:** The input in the stated alternating-rate example is nonzero at every time.
**Does NOT say / red-team:** This nonzero claim follows from unit modulus and can survive swapping phase indices, selecting another real phase slot or dropping the offset.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `periodic_rate_input_constant` — line 214 @ `2c4a460`

```lean
theorem periodic_rate_input_constant (n : ℕ) (hn : 2 ≤ n) :
    coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 n 0 1 =
      coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 2 0 1
```

**Says:** In the selected delay-two alternating-rate example, the model input is constant from time two.
**Does NOT say / red-team:** This fixed example has zero frequency offset, so an offset-removal mutation would be invisible here; it does not establish an engine lock.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_altU_not_constant` — line 224 @ `2c4a460`

```lean
theorem probe_altU_not_constant : altU 0 0 ≠ altU 1 0
```

**Says:** The selected alternating rate has unequal values at the first two times.
**Does NOT say / red-team:** It examines the rate definition alone, so changing phase indices, history slot or frequency offset elsewhere cannot affect this proposition.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_altU_period_two` — line 229 @ `2c4a460`

```lean
theorem probe_altU_period_two : altU 2 1 = altU 0 0 ∧ altU 3 1 = altU 1 0
```

**Says:** The selected alternating rate has the two displayed period-two equalities.
**Does NOT say / red-team:** It checks selected rate values, not phase-input wiring; a wrong slot or omitted offset elsewhere leaves it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_unitRate_constant` — line 233 @ `2c4a460`

```lean
theorem probe_unitRate_constant : unitRate 7 1 = unitRate 0 0
```

**Says:** The two selected unit-rate entries are equal.
**Does NOT say / red-team:** This isolated rate equality cannot validate the phase or history wiring; swapping the phase indices elsewhere leaves it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_altU_values` — line 238 @ `2c4a460`

```lean
theorem probe_altU_values : altU 0 0 = Real.pi ∧ altU 1 0 = 0
```

**Says:** The selected alternating rate equals pi at the first time and zero at the second.
**Does NOT say / red-team:** This value probe does not use a phase-input expression, so slot and offset mutations elsewhere are invisible to it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `nonperiodic_rate_refuted` — line 243 @ `2c4a460`

```lean
theorem nonperiodic_rate_refuted :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 2 0 1 ≠
      coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (0 + 1) 0 1
```

**Says:** The stated delay-one alternating example has unequal model inputs at the two specified times.
**Does NOT say / red-team:** The example’s frequency offset is zero, so deleting that offset leaves the comparison unchanged; it is not a proof about all nonperiodic rates.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_pairLock_one_step` — line 254 @ `2c4a460`

```lean
theorem probe_pairLock_one_step :
    coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1 = 0 ∧
    reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1)) 0 1
      = 0
```

**Says:** For the specified one-step pair-lock example, the directed coherence and reported value are both zero.
**Does NOT say / red-team:** This single example does not establish general engine wiring; its node-uniform phases and rates allow an i/j swap to leave the probe unchanged, while its nonzero offset matters to its value.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `pairLock_factor_two_refuted` — line 273 @ `2c4a460`

```lean
theorem pairLock_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1))
        0 1)
```

**Says:** The selected example refutes the displayed reported-coherence inequality with the factor two removed.
**Does NOT say / red-team:** It refutes the displayed inequality at one example, not every tighter alternative; the node-uniform example can leave an i/j phase swap invisible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `pairLock_norm_factor_two_refuted` — line 281 @ `2c4a460`

```lean
theorem pairLock_norm_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      ‖coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1‖)
```

**Says:** The selected example refutes the displayed complex-norm inequality with the factor two removed.
**Does NOT say / red-team:** This is a particular witness rather than a Python mutation run; its node-uniform phase data can leave an i/j swap invisible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `half_lock_refuted` — line 291 @ `2c4a460`

```lean
theorem half_lock_refuted :
    coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 1 0 1 ≠
      coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 (0 + 0) 0 1
```

**Says:** The selected split-rate example has different model input values at the two stated times.
**Does NOT say / red-team:** It is one counterexample, not a proof that every half-locked case changes; with pi phase difference the corresponding swapped orientation also gives minus one, so this inequality can survive that swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `delay_start_refuted` — line 311 @ `2c4a460`

```lean
theorem delay_start_refuted :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi (0 + 2) 0 1
```

**Says:** The selected delay-two example has unequal input values at initial time and after startup.
**Does NOT say / red-team:** It does not validate the absolute static offset: multiplying both inputs by the same nonzero phase, including omitting the constant offset, preserves their inequality.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## Segment status

All 21 FrequencyLock entries now have individual source-level mutation-sensitivity reasoning. Earlier UNCHECKED placeholders and the original STATUS are historical snapshots, superseded for those entries by this file. No actual mutation was executed; survival means a reasoned possibility for the specific alteration described. See the separate prose-adjudication addendum for the remaining ledger rule. Engine, Lean build, axiom checks, tests and mutation harness: **NOT RUN**.
