# Wave 4 segment: PhaseCoherence core

Written 2026-12-05T11:44:08Z GMT (`date -u`). Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; predictions **NOT BLIND**. This add-only segment supersedes only the UNREVIEWED explanations for the 19 entries below in `PhaseCoherence_2026-12-05.md`; it does not edit that earlier deposit. Remaining parts of Wave 4 are not complete.

For every result: ledger **NONE by the file-level rule** and proposed action **NOTE ONLY**. Search scope is all 13 fields of all 80 `registry/claims.csv` data rows at `2c4a460`, token-boundary matching the full source path, basename, module name and declaration name; this is not a semantic absence. Prose-described adjudication is not complete. Quoted signatures and line numbers come from the Integrator JSON; implicit section `variable` binders are not resolved by text extraction. The semantics and red-team notes are source-reading judgments, not execution of mutants or proofs.

## `input_engine_convention` — line 87 @ `2c4a460`

```lean
theorem input_engine_convention (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceInput d x0 u omega tau n i j =
      Complex.exp (Complex.I * ((phaseTrace x0 u n i - phaseTrace x0 u (n - d) j -
        ((omega i + omega j) / 2) * tau : ℝ) : ℂ))
```

**Says:** The coherence input is the complex exponential of the stated current-row, delayed-column and mean-frequency-offset expression.
**Does NOT say / red-team:** This is a Lean source identity, not an equivalence with Python; swapping indices, changing the slot or dropping the offset generally changes its displayed right-hand side.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `input_norm` — line 95 @ `2c4a460`

```lean
theorem input_norm (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) : ‖coherenceInput d x0 u omega tau n i j‖ = 1
```

**Says:** The model coherence input has complex norm one for every stated input.
**Does NOT say / red-team:** This norm assertion does not pin the phase wiring: swapped indices, a wrong slot or a dropped real offset still give a unit-modulus exponential.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** The new complex EMA value minus alpha times the previous value is the stated input phasor weighted by one minus alpha.
**Does NOT say / red-team:** It does not prove Python executes this update; swapped roles, wrong delayed slot or a dropped offset generally change the explicit right-hand side.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `lateSource_startup` — line 111 @ `2c4a460`

```lean
theorem lateSource_startup (d : ℕ) (u : ℕ → V → ℝ) (n : ℕ) (j : V)
    (h : n < d) : lateSource d u n j = 0
```

**Says:** Before the delay, the model delayed-source increment is zero.
**Does NOT say / red-team:** This statement does not check the phasor wiring; a swapped row and column or omitted offset elsewhere leaves it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** Successive model EMA innovations are related by the phasor of the current increment minus the delayed-source increment.
**Does NOT say / red-team:** It does not identify the absolute static frequency offset: a time-independent offset can be dropped while this successive-innovation ratio remains unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `coherenceTrace_unitDisk` — line 140 @ `2c4a460`

```lean
theorem coherenceTrace_unitDisk (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) :
    ∀ n i j, ‖coherenceTrace alpha C0 d x0 u omega tau n i j‖ ≤ 1
```

**Says:** For alpha in the stated range and an initial unit-disk accumulator, every entry of the model coherence trace remains in the unit disk.
**Does NOT say / red-team:** The bound uses the unit-modulus input property rather than the particular phase wiring, so a swapped index, wrong history slot or omitted real offset can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_bounds` — line 161 @ `2c4a460`

```lean
theorem reported_bounds (C : V → V → ℂ) (hC : ∀ i j, ‖C i j‖ ≤ 1) (i j : V) :
    0 ≤ reported C i j ∧ reported C i j ≤ 1
```

**Says:** When all complex entries have norm at most one, every reported value lies between zero and one.
**Does NOT say / red-team:** It is a bound on an arbitrary complex matrix, so it does not check input wiring and survives any change upstream that still supplies a unit-disk matrix.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `phase_drive_bounds` — line 173 @ `2c4a460`

```lean
theorem phase_drive_bounds (eta mu alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (heta : 0 ≤ eta) (hmu : 0 ≤ mu) (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1)
    (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (n : ℕ) (i j : V) :
    -mu ≤ sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ∧
      sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ≤ eta
```

**Says:** With nonnegative eta and mu, alpha in range and unit-disk initial coherence, the stated updated drive lies between minus mu and eta.
**Does NOT say / red-team:** The bound follows from the unit-input and reported-value bounds, not correct input wiring, and can survive swapped indices, a wrong slot or omitted offset.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** Under the stated drive and positive-gamma hypotheses, dividing the updated drive by gamma gives the quoted upper and lower bounds.
**Does NOT say / red-team:** It does not establish correct input wiring; the same bound can hold under a wrong phase expression that still yields unit-modulus inputs.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** Under the stated hypotheses, the sum of positive normalized drive over the other nodes is at most the displayed cardinality-times-eta bound.
**Does NOT say / red-team:** This is a unit-input-based row bound, not a check of phase wiring; swapped indices or an omitted offset can still satisfy it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `drive_eta_response` — line 218 @ `2c4a460`

```lean
theorem drive_eta_response (eta mu delta : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive (eta + delta) mu C i j - sourceDrive eta mu C i j = delta * reported C i j
```

**Says:** Increasing eta by delta changes the source drive by delta times the reported value.
**Does NOT say / red-team:** This algebraic identity is about an arbitrary accumulator and does not inspect any phase wiring; it survives a wrong delayed slot upstream.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_diag` — line 224 @ `2c4a460`

```lean
theorem reported_diag (C : V → V → ℂ) (i : V) : reported C i i = 0
```

**Says:** The model reported-coherence diagonal is zero.
**Does NOT say / red-team:** It does not check how the accumulator was produced, so swapped phase indices or an omitted offset upstream leave this definition-level fact intact.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_offdiag` — line 228 @ `2c4a460`

```lean
theorem reported_offdiag (C : V → V → ℂ) {i j : V} (h : i ≠ j) :
    reported C i j = (‖C i j‖ + ‖C j i‖) / 2
```

**Says:** For distinct nodes the reported value is the average of the two directed complex magnitudes.
**Does NOT say / red-team:** It does not verify the accumulator input wiring; a wrong history slot upstream can still satisfy the same reporting identity.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `reported_symm` — line 234 @ `2c4a460`

```lean
theorem reported_symm (C : V → V → ℂ) (i j : V) : reported C i j = reported C j i
```

**Says:** The reported coherence is symmetric even if its complex accumulator need not be symmetric.
**Does NOT say / red-team:** Symmetry of this reporting operation does not verify phase wiring and can survive swapped inputs or an incorrect delayed slot.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `sourceDrive_diag` — line 239 @ `2c4a460`

```lean
theorem sourceDrive_diag (eta mu : ℝ) (C : V → V → ℂ) (i : V) : sourceDrive eta mu C i i = -mu
```

**Says:** On the diagonal the model source drive equals minus mu.
**Does NOT say / red-team:** It does not verify the current or delayed phase used to compute the accumulator; upstream wiring changes leave this diagonal identity intact.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `sourceDrive_symm` — line 242 @ `2c4a460`

```lean
theorem sourceDrive_symm (eta mu : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive eta mu C i j = sourceDrive eta mu C j i
```

**Says:** The model source drive is symmetric in its two node indices.
**Does NOT say / red-team:** This follows from the reporting definition and does not check phase wiring; upstream wrong-slot variants can still yield a symmetric drive.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## `main_preM_source_formula` — line 249 @ `2c4a460`

```lean
theorem main_preM_source_formula (p : AIEFGate.Params) (eta mu : ℝ)
    (C : V → V → ℂ) (B : V → V → ℝ) (i j : V) :
    AIEFGate.MatrixForm.preM p (sourceDrive eta mu C) B i j =
      B i j + p.dt * ((eta + mu) * reported C i j - mu - p.γ * B i j)
```

**Says:** The matrix pre-proposal applied to the source drive equals the displayed affine formula.
**Does NOT say / red-team:** This is an algebraic identity for an arbitrary accumulator and cannot detect wrong phase wiring used to produce that accumulator.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** The matrix pre-proposal driven by the updated model coherence trace has the displayed affine formula.
**Does NOT say / red-team:** This identity does not prove the trace is Python’s trajectory; changing coherence-input wiring can leave the same algebraic identity true because both sides use the same trace.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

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

**Says:** For a symmetric input matrix, the phase-driven matrix step agrees on the selected edge with the corresponding edge-vector step.
**Does NOT say / red-team:** It does not verify Python phase wiring or the trajectory of B; a consistently changed upstream phase input can leave the matrix-to-edge identity true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposed action:** NOTE ONLY.

## Remaining at this segment

At `2c4a460`, the 31 remaining PhaseCoherence theorem interpretations and all 43 CoherenceMotion interpretations are still UNREVIEWED: **74** in total. FrequencyLock’s 21 descriptions exist, but per-item mutation-survival checks remain UNCHECKED. Prose-level ledger adjudication is UNREVIEWED. `STATUS_2026-12-05.md` is a historical snapshot; this section is the updated status. Engine execution, Lean builds, axiom checks, tests and mutation harness remain **NOT RUN**.
