# Wave 4 source inventory — PhaseCoherence

Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. **INCOMPLETE unless individual Says and Does NOT say items are filled in.** Prediction is NOT BLIND. Verbatim signatures and lines below are from the extraction JSON; variables declared in surrounding sections are not elaborated by the text extractor. Private items are retained. Engine and Lean build NOT RUN.

Per-declaration preliminary file-level ledger verdict: **NONE** within the scoped search of all 13 fields of all 80 rows of `registry/claims.csv` at `2c4a460` for the exact path, basename, module and declaration name, token-boundary matching. This is a textual absence, not proof of absence of related prose. Proposed action for each item: **NOTE ONLY**, not a registry change.

## `input_engine_convention` — line 87 @ `2c4a460`

```lean
theorem input_engine_convention (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceInput d x0 u omega tau n i j =
      Complex.exp (Complex.I * ((phaseTrace x0 u n i - phaseTrace x0 u (n - d) j -
        ((omega i + omega j) / 2) * tau : ℝ) : ℂ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `input_norm` — line 95 @ `2c4a460`

```lean
theorem input_norm (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) : ‖coherenceInput d x0 u omega tau n i j‖ = 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `innovation_engine_convention` — line 101 @ `2c4a460`

```lean
theorem innovation_engine_convention (alpha : ℝ) (C : V → V → ℂ)
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceStep alpha C d x0 u omega tau n i j - (alpha : ℂ) * C i j =
      ((1 - alpha : ℝ) : ℂ) * Complex.exp (Complex.I *
        ((phaseTrace x0 u n i - phaseTrace x0 u (n - d) j -
          ((omega i + omega j) / 2) * tau : ℝ) : ℂ))
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `lateSource_startup` — line 111 @ `2c4a460`

```lean
theorem lateSource_startup (d : ℕ) (u : ℕ → V → ℝ) (n : ℕ) (j : V)
    (h : n < d) : lateSource d u n j = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `innovation_transport` — line 115 @ `2c4a460`

```lean
theorem innovation_transport (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceTrace alpha C0 d x0 u omega tau (n + 2) i j -
        (alpha : ℂ) * coherenceTrace alpha C0 d x0 u omega tau (n + 1) i j =
      (coherenceTrace alpha C0 d x0 u omega tau (n + 1) i j -
        (alpha : ℂ) * coherenceTrace alpha C0 d x0 u omega tau n i j) *
          phasor (u n i - lateSource d u n j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `coherenceTrace_unitDisk` — line 140 @ `2c4a460`

```lean
theorem coherenceTrace_unitDisk (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) :
    ∀ n i j, ‖coherenceTrace alpha C0 d x0 u omega tau n i j‖ ≤ 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_bounds` — line 161 @ `2c4a460`

```lean
theorem reported_bounds (C : V → V → ℂ) (hC : ∀ i j, ‖C i j‖ ≤ 1) (i j : V) :
    0 ≤ reported C i j ∧ reported C i j ≤ 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `phase_drive_bounds` — line 173 @ `2c4a460`

```lean
theorem phase_drive_bounds (eta mu alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (heta : 0 ≤ eta) (hmu : 0 ≤ mu) (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1)
    (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (n : ℕ) (i j : V) :
    -mu ≤ sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ∧
      sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ≤ eta
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `phase_normalized_drive_bounds` — line 186 @ `2c4a460`

```lean
theorem phase_normalized_drive_bounds (p : AIEFGate.Params) (eta mu alpha : ℝ)
    (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (heta : 0 ≤ eta) (hmu : 0 ≤ mu)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1)
    (hg : 0 < p.γ) (n : ℕ) (i j : V) :
    -mu / p.γ ≤
        sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j / p.γ ∧
      sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j / p.γ ≤
        eta / p.γ
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `phase_positiveRow_bound` — line 200 @ `2c4a460`

```lean
theorem phase_positiveRow_bound [Fintype V] [DecidableEq V]
    (p : AIEFGate.Params) (eta mu alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (heta : 0 ≤ eta) (hmu : 0 ≤ mu) (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1)
    (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (hg : 0 < p.γ) (n : ℕ) (i : V) :
    (∑ j ∈ (Finset.univ : Finset V).erase i,
      max 0 (sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j / p.γ)) ≤
      ((Fintype.card V - 1 : ℕ) : ℝ) * (eta / p.γ)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `drive_eta_response` — line 218 @ `2c4a460`

```lean
theorem drive_eta_response (eta mu delta : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive (eta + delta) mu C i j - sourceDrive eta mu C i j = delta * reported C i j
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_diag` — line 224 @ `2c4a460`

```lean
theorem reported_diag (C : V → V → ℂ) (i : V) : reported C i i = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_offdiag` — line 228 @ `2c4a460`

```lean
theorem reported_offdiag (C : V → V → ℂ) {i j : V} (h : i ≠ j) :
    reported C i j = (‖C i j‖ + ‖C j i‖) / 2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_symm` — line 234 @ `2c4a460`

```lean
theorem reported_symm (C : V → V → ℂ) (i j : V) : reported C i j = reported C j i
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `sourceDrive_diag` — line 239 @ `2c4a460`

```lean
theorem sourceDrive_diag (eta mu : ℝ) (C : V → V → ℂ) (i : V) : sourceDrive eta mu C i i = -mu
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `sourceDrive_symm` — line 242 @ `2c4a460`

```lean
theorem sourceDrive_symm (eta mu : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive eta mu C i j = sourceDrive eta mu C j i
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `main_preM_source_formula` — line 249 @ `2c4a460`

```lean
theorem main_preM_source_formula (p : AIEFGate.Params) (eta mu : ℝ)
    (C : V → V → ℂ) (B : V → V → ℝ) (i j : V) :
    AIEFGate.MatrixForm.preM p (sourceDrive eta mu C) B i j =
      B i j + p.dt * ((eta + mu) * reported C i j - mu - p.γ * B i j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `main_phase_preM` — line 255 @ `2c4a460`

```lean
theorem main_phase_preM (p : AIEFGate.Params) (eta mu alpha : ℝ)
    (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (B : V → V → ℝ) (i j : V) :
    AIEFGate.MatrixForm.preM p
      (sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1))) B i j =
      B i j + p.dt * ((eta + mu) *
        reported (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j - mu - p.γ * B i j)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `main_phase_stepM_eq_stepB` — line 266 @ `2c4a460`

```lean
theorem main_phase_stepM_eq_stepB [Fintype V] [LinearOrder V] (p : AIEFGate.Params)
    (eta mu alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (B : V → V → ℝ) (hB : ∀ i j, B i j = B j i)
    (e : AIEFGate.MatrixForm.CE V) :
    AIEFGate.MatrixForm.stepM p
        (sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1))) B e.1.1 e.1.2 =
      AIEFGate.stepB p (AIEFGate.MatrixForm.KG V)
        (AIEFGate.MatrixForm.toEdge
          (sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1))))
        (AIEFGate.MatrixForm.toEdge B) e
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reference_zero` — line 287 @ `2c4a460` — private

```lean
private theorem reference_zero (d : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi 0 i j = -1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reference_step` — line 291 @ `2c4a460` — private

```lean
private theorem reference_step (d n : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi (n + 1) i j =
      inputPhasor d probeX probeU probeOmega Real.pi n i j *
        (if n < d then Complex.I else 1)
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `reference_values` — line 302 @ `2c4a460` — private

```lean
private theorem reference_values (i j : Fin 2) :
    inputPhasor 2 probeX probeU probeOmega Real.pi 0 i j = -1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 1 i j = -Complex.I ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 2 i j = 1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 3 i j = 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_coherence_values` — line 326 @ `2c4a460`

```lean
theorem probe_coherence_values (i j : Fin 2) :
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 i j = 0 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2 i j = -Complex.I/2 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 3 i j = 1/2-Complex.I/4 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 4 i j = 3/4-Complex.I/8
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_input_offset_value` — line 337 @ `2c4a460`

```lean
theorem probe_input_offset_value :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 = -1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_coherence_input_asym_omega` — line 344 @ `2c4a460`

```lean
theorem probe_coherence_input_asym_omega :
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 0 1 = -Complex.I ∧
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 1 0 = -Complex.I
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_late_start` — line 352 @ `2c4a460`

```lean
theorem probe_late_start : lateSource 2 probeU 1 (0 : Fin 2) = 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_reported_second` — line 355 @ `2c4a460`

```lean
theorem probe_reported_second :
    reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2) 1 =
      1/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_drive_second` — line 361 @ `2c4a460`

```lean
theorem probe_drive_second :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2)
      1 = 1/2
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_three_value` — line 370 @ `2c4a460`

```lean
theorem inputPhasor_delay_three_value :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 = Complex.I
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_one_value` — line 383 @ `2c4a460`

```lean
theorem inputPhasor_delay_one_value :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 = -Complex.I
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_zero_value` — line 393 @ `2c4a460`

```lean
theorem inputPhasor_delay_zero_value :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 = -1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_no_offset_value` — line 398 @ `2c4a460`

```lean
theorem inputPhasor_no_offset_value :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 = 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `early_start_nonzero` — line 402 @ `2c4a460`

```lean
theorem early_start_nonzero : probeU 0 (0 : Fin 2) ≠ 0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_main_preM` — line 416 @ `2c4a460`

```lean
theorem probe_main_preM :
    AIEFGate.MatrixForm.preM probeParams
      (sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2))
      (fun _ _ => 0) (0 : Fin 2) 1 = Real.pi / 4
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_three_differs` — line 423 @ `2c4a460`

```lean
theorem inputPhasor_delay_three_differs :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 3 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_one_differs` — line 431 @ `2c4a460`

```lean
theorem inputPhasor_delay_one_differs :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 2 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_delay_zero_differs` — line 439 @ `2c4a460`

```lean
theorem inputPhasor_delay_zero_differs :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 1 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `inputPhasor_no_offset_differs` — line 447 @ `2c4a460`

```lean
theorem inputPhasor_no_offset_differs :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `constant_input_differs` — line 453 @ `2c4a460`

```lean
theorem constant_input_differs :
    (1 / 2 : ℂ) * probeC0 0 1 + ((1 - 1/2 : ℝ) : ℂ) * Complex.exp 0 ≠
      coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `drive_without_eta_differs` — line 459 @ `2c4a460`

```lean
theorem drive_without_eta_differs :
    (1 : ℝ) * reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2)
        (0 : Fin 2) 1 - 1 ≠
      sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) 0 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `asym_input_zero` — line 475 @ `2c4a460` — private

```lean
private theorem asym_input_zero (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 0 i j = 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `asym_input_one` — line 479 @ `2c4a460` — private

```lean
private theorem asym_input_one (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 1 i j = if i = 0 then Complex.I else 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_coherence_values` — line 484 @ `2c4a460`

```lean
theorem probe_asym_coherence_values (j : Fin 2) :
    (∀ i, coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 1/2) ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 j = 1/4 + Complex.I/2 ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 j = 3/4
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_directed_magnitudes` — line 494 @ `2c4a460`

```lean
theorem probe_asym_directed_magnitudes :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ = Real.sqrt 5 / 4 ∧
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖ = 3 / 4
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_directed_ne` — line 510 @ `2c4a460`

```lean
theorem probe_asym_directed_ne :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ ≠
      ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_reported` — line 525 @ `2c4a460`

```lean
theorem probe_asym_reported :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 1 =
      (3 + Real.sqrt 5) / 8
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_reported_swapped` — line 532 @ `2c4a460`

```lean
theorem probe_asym_reported_swapped :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (1 : Fin 2) 0 =
      (3 + Real.sqrt 5) / 8
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_drive` — line 539 @ `2c4a460`

```lean
theorem probe_asym_drive :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2)
      1 = 3 * ((3 + Real.sqrt 5) / 8) - 1
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_asym_reported_diag` — line 546 @ `2c4a460`

```lean
theorem probe_asym_reported_diag :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 0 =
      0
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.

## `probe_alpha_quarter` — line 554 @ `2c4a460`

```lean
theorem probe_alpha_quarter (i j : Fin 2) :
    coherenceTrace (1/4) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 3/4
```

**Says:** UNREVIEWED — individual explanation NOT DONE.
**Does NOT say / wiring red-team:** UNREVIEWED — individual assessment NOT DONE.
**Ledger:** NONE within the text-search scope above (`2c4a460`). **Proposed action:** NOTE ONLY.
