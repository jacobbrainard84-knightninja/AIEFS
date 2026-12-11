# Wave 4 source inventory — FrequencyLock

Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. **INCOMPLETE unless individual Says and Does NOT say items are filled in.** Prediction is NOT BLIND. Verbatim signatures and lines below are from the extraction JSON; variables declared in surrounding sections are not elaborated by the text extractor. Private items are retained. Engine and Lean build NOT RUN.

Per-declaration preliminary file-level ledger verdict: **NONE** within the scoped search of all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460` for the exact path, basename, module and declaration name, token-boundary matching. This is a textual absence, not proof of absence of related prose. Proposed action for each item: **NOTE ONLY**, not a registry change.

## `input_step_of_common_increment` — line 70 @ `2c4a460`

```lean
theorem input_step_of_common_increment
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (n : ℕ) (i j : V) (hn : u n i = c n) (hd : d ≤ n) (hnd : u (n - d) j = c (n - d)) :
    coherenceInput d x0 u omega tau (n + 1) i j =
      coherenceInput d x0 u omega tau n i j * phasor (c n - c (n - d))
```

**Says:** For the specified present and delayed common increments, the input phasor changes by their phasor difference.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `coherenceInput_constant_of_periodicPairRate` — line 81 @ `2c4a460`

```lean
theorem coherenceInput_constant_of_periodicPairRate
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c n ∧ u n j = c n)
    (hper : ∀ n, N + d ≤ n → c n = c (n - d))
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

**Says:** A pair with the assumed shared delay-periodic rate has constant input after the stated startup.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `coherenceInput_constant_of_pairLock` — line 95 @ `2c4a460`

```lean
theorem coherenceInput_constant_of_pairLock
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

**Says:** A pair with the assumed constant common increment has constant input after the delay.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** Under the assumed constant pair lock the complex EMA error evolves by the displayed alpha power.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `coherenceTrace_norm_of_pairLock` — line 130 @ `2c4a460`

```lean
theorem coherenceTrace_norm_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ ‖coherenceTrace alpha C0 d x0 u omega tau (N + d + k) i j‖
```

**Says:** Under the assumed pair lock and initial norm and alpha conditions, the coherence norm has the displayed lower bound.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_of_pairLock` — line 155 @ `2c4a460`

```lean
theorem reported_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) {i j : V} (hij : i ≠ j)
    (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ reported (coherenceTrace alpha C0 d x0 u omega tau (N + d + k)) i j
```

**Says:** Under the assumed pair lock, distinct nodes and the stated alpha and initial norm bounds, reported coherence has the displayed lower bound.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_unitRate_nonzero` — line 173 @ `2c4a460`

```lean
theorem probe_unitRate_nonzero : unitRate 0 0 ≠ 0
```

**Says:** The specific unit-rate witness is nonzero.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `pairLock_nonzero_rate` — line 177 @ `2c4a460`

```lean
theorem pairLock_nonzero_rate (x0 : Fin 2 → ℝ) (omega : Fin 2 → ℝ) (tau : ℝ) :
    unitRate 0 0 ≠ 0 ∧ ∀ n, 3 ≤ n → ∀ i j : Fin 2,
      coherenceInput 3 x0 unitRate omega tau n i j =
        coherenceInput 3 x0 unitRate omega tau 3 i j
```

**Says:** The specified nonzero common-rate example has constant delayed input from step three onward.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `common_rate_input_not_constant` — line 191 @ `2c4a460`

```lean
theorem common_rate_input_not_constant (n : ℕ) (hn : 1 ≤ n) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (n + 1) 0 1 =
      - coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n 0 1
```

**Says:** For the alternating common-rate delay-one example the next input is the negative of the current input.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `common_rate_input_ne_zero` — line 205 @ `2c4a460`

```lean
theorem common_rate_input_ne_zero (n : ℕ) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n (0 : Fin 2) 1 ≠ 0
```

**Says:** The complex input of the alternating common-rate example is nonzero at every step.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `periodic_rate_input_constant` — line 214 @ `2c4a460`

```lean
theorem periodic_rate_input_constant (n : ℕ) (hn : 2 ≤ n) :
    coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 n 0 1 =
      coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 2 0 1
```

**Says:** For the alternating common-rate delay-two example the input is constant after step two.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_altU_not_constant` — line 224 @ `2c4a460`

```lean
theorem probe_altU_not_constant : altU 0 0 ≠ altU 1 0
```

**Says:** The alternating witness has different values at its first two times.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_altU_period_two` — line 229 @ `2c4a460`

```lean
theorem probe_altU_period_two : altU 2 1 = altU 0 0 ∧ altU 3 1 = altU 1 0
```

**Says:** The alternating witness has the displayed repeated values two steps apart.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_unitRate_constant` — line 233 @ `2c4a460`

```lean
theorem probe_unitRate_constant : unitRate 7 1 = unitRate 0 0
```

**Says:** The indicated entries of the unit-rate witness are equal.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_altU_values` — line 238 @ `2c4a460`

```lean
theorem probe_altU_values : altU 0 0 = Real.pi ∧ altU 1 0 = 0
```

**Says:** The alternating witness has pi at its first time and zero at its second.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `nonperiodic_rate_refuted` — line 243 @ `2c4a460`

```lean
theorem nonperiodic_rate_refuted :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 2 0 1 ≠
      coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (0 + 1) 0 1
```

**Says:** The displayed delay-one alternating witness has different input values at the two stated times.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_pairLock_one_step` — line 254 @ `2c4a460`

```lean
theorem probe_pairLock_one_step :
    coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1 = 0 ∧
    reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1)) 0 1
      = 0
```

**Says:** In the specified one-step example the directed coherence and reported value are both zero.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `pairLock_factor_two_refuted` — line 273 @ `2c4a460`

```lean
theorem pairLock_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1))
        0 1)
```

**Says:** The displayed one-step reported-coherence bound without the factor two is false for the stated example.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `pairLock_norm_factor_two_refuted` — line 281 @ `2c4a460`

```lean
theorem pairLock_norm_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      ‖coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1‖)
```

**Says:** The displayed one-step norm bound without the factor two is false for the stated example.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `half_lock_refuted` — line 291 @ `2c4a460`

```lean
theorem half_lock_refuted :
    coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 1 0 1 ≠
      coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 (0 + 0) 0 1
```

**Says:** The selected example shows a pair input can change when only one node has the proposed rate.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `delay_start_refuted` — line 311 @ `2c4a460`

```lean
theorem delay_start_refuted :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi (0 + 2) 0 1
```

**Says:** The selected example has unequal pair inputs before and after the stated delay startup.
**Does NOT say / wiring red-team:** This statement does not derive the assumed lock from Python’s closed loop or establish Python input wiring; whether an individual wrong-slot, swapped-index, or dropped-offset mutation survives this statement is UNCHECKED.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.
