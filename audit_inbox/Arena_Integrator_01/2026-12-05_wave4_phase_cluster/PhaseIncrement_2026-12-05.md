# Wave 4 source inventory — PhaseIncrement

Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. **INCOMPLETE unless individual Says and Does NOT say items are filled in.** Prediction is NOT BLIND. Verbatim signatures and lines below are from the extraction JSON; variables declared in surrounding sections are not elaborated by the text extractor. Private items are retained. Engine and Lean build NOT RUN.

Per-declaration preliminary file-level ledger verdict: **NONE** within the scoped search of all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460` for the exact path, basename, module and declaration name, token-boundary matching. This is a textual absence, not proof of absence of related prose. Proposed action for each item: **NOTE ONLY**, not a registry change.

## `phasor_wrap` — line 64 @ `2c4a460`

```lean
theorem phasor_wrap (t : ℝ) : phasor (wrapPhase t) = phasor t
```

**Says:** The phasor of a wrapped real angle equals the phasor of the original angle.
**Does NOT say / wiring red-team:** This identity does not check any phase-input wiring and would still hold if the delayed slot or frequency offset were wrong.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `delayed_input_step` — line 71 @ `2c4a460`

```lean
theorem delayed_input_step (d : ℕ) (x0 : ι → ℝ) (u : ℕ → ι → ℝ)
    (omega : ι → ℝ) (tau : ℝ) (n : ℕ) (i j : ι) :
    inputPhasor d x0 u omega tau (n + 1) i j =
      inputPhasor d x0 u omega tau n i j *
        phasor (u n i - delayedIncrement d u n j)
```

**Says:** The next input phasor is the current one multiplied by the phasor of the current-minus-delayed increment.
**Does NOT say / wiring red-team:** This ratio identity does not pin the static frequency offset: dropping a time-independent offset can still leave the ratio identity true.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `delayed_input_chord_bound` — line 97 @ `2c4a460`

```lean
theorem delayed_input_chord_bound (d : ℕ) (x0 : ι → ℝ) (u : ℕ → ι → ℝ)
    (omega : ι → ℝ) (tau : ℝ) (n : ℕ) (i j : ι) :
    ‖inputPhasor d x0 u omega tau (n + 1) i j - inputPhasor d x0 u omega tau n i j‖ ≤
      |u n i - delayedIncrement d u n j|
```

**Says:** The change in the input phasor is bounded by the absolute current-minus-delayed increment.
**Does NOT say / wiring red-team:** This bound does not by itself pin the static frequency offset and can survive deleting it.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_delayed_increment_values` — line 119 @ `2c4a460`

```lean
theorem probe_delayed_increment_values :
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 0 () = 0 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 1 () = 0 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 2 () = 1 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 3 () = 2
```

**Says:** For the stated delay-two sequence the delayed increments at the first four times are zero, zero, one, and two.
**Does NOT say / wiring red-team:** This probe tests the delay-index switch but does not check phase-index roles or frequency-offset wiring.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_input_delay_values` — line 128 @ `2c4a460`

```lean
theorem probe_input_delay_values :
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ i => if i = 0 then Real.pi / 2 else 0)
      (fun _ => (0 : ℝ)) 0 1 0 0 = Complex.I
```

**Says:** For the stated two-node delay-one phase input, the chosen entry is the imaginary unit.
**Does NOT say / wiring red-team:** This single input example does not by itself establish the full engine trajectory or every offset and index case.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_input_asym_omega_value` — line 150 @ `2c4a460`

```lean
theorem probe_input_asym_omega_value :
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 0 0 = -1 ∧
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 0 1 = -Complex.I ∧
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 1 0 = -Complex.I ∧
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 1 1 = 1
```

**Says:** For the stated asymmetric-frequency two-node example the four listed input values are minus one, minus i, minus i, and one.
**Does NOT say / wiring red-team:** This example tests the offset values but does not prove closed-loop engine agreement for arbitrary states; its symmetric off-diagonal values alone do not distinguish swapping row and column.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.
