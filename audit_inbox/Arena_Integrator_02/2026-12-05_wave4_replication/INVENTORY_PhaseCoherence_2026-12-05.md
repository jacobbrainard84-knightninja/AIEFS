# INVENTORY — PhaseCoherence (AIEFGate.PhaseCoherence) — Arena_Integrator_02 wave 4 replication

**Module:** `lean/AIEFGateCore/AIEFGateCore/PhaseCoherence.lean` @ `main 2c4a460` (blob `20b46f1adf83eebe5e1cd4f770271a3079b842f7`, verified; 561 lines)
**Names/lines/signatures:** `evidence_files/rep4_extraction_2c4a460_v2.json` (quotes byte-identical to the pin).
**Imports (within package):** `AIEFGateCore.MatrixForm`, `AIEFGateCore.PhaseIncrement` (opens `AIEFGate.Phase`, `AIEFGate.History`). **`variable {V : Type*}`** at :53. One `noncomputable section`.
**Counts under my rule:** `theorem` 50 · `lemma` 0 · `def` 14 · `private` 5 (`reference_zero` :287, `reference_step` :291, `reference_values` :302, `asym_input_zero` :475, `asym_input_one` :479) · `structure`/`abbrev`/`instance`/`example` 0.
**Assumed rather than derived:** unit-disk premises (`hC : ∀ i j, ‖C0 i j‖ ≤ 1`), nonneg/α premises, `h : i ≠ j`, symmetry `hB` — all hypothesis-level assumptions, quoted per row. The file's own words on the Python link: "**Transcription is hand-checked, not proved against Python.**" and "`input_engine_convention` is a source-convention statement, not a proof about the Python code or float64." Scope line: "exact reals. Not covered: the trajectory of `B` itself, phase locking, the clip/projection (`np.maximum`, symmetrisation of `B`) and `shuffle_driver`."
**Numbers in docstrings/names:** probe values (`1/2`, `3/4`, `√5/4`, `(3+√5)/8`, `π`, `π/2`, `i`) — **proved by the named theorems**; `N=12` in `phase_positiveRow_bound`'s docstring ("This does NOT sharpen the N=12 future-band hypothesis") — **(ii) prose/paper-level**; engine line refs "about lines 735-751", "790-794" — **prose pointers, verified independently in MIRRORS**; the odd token `004` in `phase_normalized_drive_bounds`'s docstring ("Normalised004drive") — **docstring artifact, UNEXPLAINED (a stray string, not a mathematical number; observation only)**; md5 `410275adc4ea837a6384cefe2d545c2d`, cycle numbers 010/011/013 — bookkeeping. `probeParams.ε = (10^12)⁻¹` — a param value in a def, not a claim.
**I did not run Lean.** Build/axiom facts: NOT RUN. **Trailing `#print`/`#eval` lines: none.**

---

### coherenceInput — `def` @ :58

```lean
def coherenceInput (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) : ℂ
```

> docstring: /-- IMPLEMENTATION: the only input accepted by this coherence component. -/

- **Says:** IMPLEMENTATION def: the only input this component accepts — it is exactly Phase.inputPhasor (exp(i·dphi), oldest-slot read, mean-of-two-ω offset).
- **Does NOT say:** Does not itself assert the engine computes it (see input_engine_convention).
- Definitional; wiring pinned by the probes below.
- **Ledger:** NONE · **Proposal:** NONE

### lateSource — `def` @ :63

```lean
def lateSource (d : ℕ) (u : ℕ → V → ℝ) (n : ℕ) (j : V) : ℝ
```

> docstring: /-- Source clock: old read changes first on transition n=D to n=D+1. -/

- **Says:** The delayed source clock: 0 for n < d, u(n−d) j for n ≥ d; docstring: 'Source clock: old read changes first on transition n=D to n=D+1'.
- **Does NOT say:** Does not couple d and tau (engine requires delay_steps·dt = τ).
- Definitional; the threshold is load-bearing (probe_late_start, delay_start_refuted in FrequencyLock).
- **Ledger:** NONE · **Proposal:** NONE

### coherenceStep — `def` @ :67

```lean
def coherenceStep (alpha : ℝ) (C : V → V → ℂ) (d : ℕ) (x0 : V → ℝ)
    (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) : ℂ
```

> docstring: /-- Complex EMA updated BEFORE reported R, B and the phase step. -/

- **Says:** One complex EMA step: α·C + (1−α)·coherenceInput at index n; docstring: 'Complex EMA updated BEFORE reported R, B and the phase step'.
- **Does NOT say:** Does not model the engine's in-place update ORDER by itself (that is a text claim here and a trace question — M6); nothing about float64.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### coherenceTrace — `def` @ :71

```lean
def coherenceTrace (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ)
    (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) : ℕ → V → V → ℂ
  | 0 => C0
  | n + 1 => coherenceStep alpha (coherenceTrace alpha C0 d x0 u omega tau n) d x0 u omega tau n

open Classical in
```

- **Says:** The EMA trace: C0 at 0, each n+1 applies coherenceStep at index n (ingesting input n).
- **Does NOT say:** Does not say C0 is zero (the engine starts its accumulator at 0 — free C0 here is a generalisation).
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### reported — `def` @ :77

```lean
def reported (C : V → V → ℂ) (i j : V) : ℝ
```

- **Says:** The reported coherence: 0 on the diagonal; off-diagonal the average of the two directed MODULI (‖C i j‖ + ‖C j i‖)/2.
- **Does NOT say:** Does not say the engine's float64 abs/symmetrise equals this exact-real value; nothing about B.
- Definitional; probes pin abs-first-then-average and zero diagonal.
- **Ledger:** NONE · **Proposal:** NONE

### sourceDrive — `def` @ :81

```lean
def sourceDrive (eta mu : ℝ) (C : V → V → ℂ) (i j : V) : ℝ
```

> docstring: /-- IMPLEMENTATION: unnormalised drive accepted by main's preM/stepM. -/

- **Says:** IMPLEMENTATION def: the unnormalised drive (η+μ)·reported − μ accepted by main's preM/stepM.
- **Does NOT say:** Nothing about the clip, the shuffle_driver, the symmetrise of B or the projection (docstring: those are 'Not covered').
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### input_engine_convention — `theorem` @ :87

```lean
theorem input_engine_convention (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceInput d x0 u omega tau n i j =
      Complex.exp (Complex.I * ((phaseTrace x0 u n i - phaseTrace x0 u (n - d) j -
        ((omega i + omega j) / 2) * tau : ℝ) : ℂ))
```

> docstring: /-- Exact source expression exp(i*dphi), with independent read-time n-D RHS.
Main has no phase state yet; this is an explicit source-convention extension,
not an assertion that an existing main phase model or Python FFI was proved. -/

- **Says:** coherenceInput equals exp(i·(θ_i(n) − θ_j(n−d) − ((ω_i+ω_j)/2)·τ)) exactly (read-time n−d RHS): the source-convention statement for the engine's dphi.
- **Does NOT say:** The file's own words: 'Main has no phase state yet; this is an explicit source-convention extension, not an assertion that an existing main phase model or Python FFI was proved.' Nothing about float64.
- Not wiring-blind: the statement pins i-current/j-delayed/mean-offset/modulus-1; a swapped-pair or dropped-offset variant would not satisfy this statement as written.
- **Ledger:** NONE · **Proposal:** NOTE ONLY — the one place the cluster states the engine input formula as a convention; seats may cite it as such, never as a proof about the code. Seats' call.

### input_norm — `theorem` @ :95

```lean
theorem input_norm (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) : ‖coherenceInput d x0 u omega tau n i j‖ = 1
```

- **Says:** ‖coherenceInput‖ = 1 for all parameters.
- **Does NOT say:** Does not constrain the wiring (it would hold for any unit-modulus input).
- WIRING-BLIND: yes — holds for ANY unit-modulus input; 'nothing about phases, delay, ω, B' (this is the class DIRECTION-04 asks about).
- **Ledger:** NONE · **Proposal:** NONE

### innovation_engine_convention — `theorem` @ :101

```lean
theorem innovation_engine_convention (alpha : ℝ) (C : V → V → ℂ)
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceStep alpha C d x0 u omega tau n i j - (alpha : ℂ) * C i j =
      ((1 - alpha : ℝ) : ℂ) * Complex.exp (Complex.I *
        ((phaseTrace x0 u n i - phaseTrace x0 u (n - d) j -
          ((omega i + omega j) / 2) * tau : ℝ) : ℂ))
```

> docstring: /-- Absolute complex innovation, not just a magnitude or arbitrary-phase bound. -/

- **Says:** The absolute complex innovation of the EMA step equals (1−α)·exp(i·dphi) with the same source-convention RHS.
- **Does NOT say:** Same disclaimer as input_engine_convention; nothing about the engine's arithmetic.
- Not wiring-blind along the dphi axes (pins the same convention); blind along the α axes.
- **Ledger:** NONE · **Proposal:** NONE

### lateSource_startup — `theorem` @ :111

```lean
theorem lateSource_startup (d : ℕ) (u : ℕ → V → ℝ) (n : ℕ) (j : V)
    (h : n < d) : lateSource d u n j = 0
```

- **Says:** For n < d the late source is 0 (startup).
- **Does NOT say:** Does not say when the first nonzero delayed increment occurs (that is n = d: delayedIncrement).
- Not wiring-blind: pins the threshold limb.
- **Ledger:** NONE · **Proposal:** NONE

### innovation_transport — `theorem` @ :115

```lean
theorem innovation_transport (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) :
    coherenceTrace alpha C0 d x0 u omega tau (n + 2) i j -
        (alpha : ℂ) * coherenceTrace alpha C0 d x0 u omega tau (n + 1) i j =
      (coherenceTrace alpha C0 d x0 u omega tau (n + 1) i j -
        (alpha : ℂ) * coherenceTrace alpha C0 d x0 u omega tau n i j) *
          phasor (u n i - lateSource d u n j)
```

> docstring: /-- Temporal transport of actual source-specific EMA innovations. -/

- **Says:** Temporal transport: successive EMA innovations are related by the ratio phasor(u n i − lateSource n j); internally proves lateSource = delayedIncrement.
- **Does NOT say:** Nothing about the engine's u; the ratio is blind to the static offset.
- Offset-blind (ratio identity); timing-critical.
- **Ledger:** NONE · **Proposal:** NONE

### coherenceTrace_unitDisk — `theorem` @ :140

```lean
theorem coherenceTrace_unitDisk (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) :
    ∀ n i j, ‖coherenceTrace alpha C0 d x0 u omega tau n i j‖ ≤ 1
```

- **Says:** Given 0 ≤ α ≤ 1 and ‖C0‖ ≤ 1 (assumed premises), every trace entry stays in the unit disk.
- **Does NOT say:** Does not hold without the assumed C0 premise (CoherenceMotion.nonunit_initial_refuted shows the boundary); nothing about the engine.
- Wiring-blind: yes — holds for any unit-modulus input sequence.
- **Ledger:** NONE · **Proposal:** NONE

### reported_bounds — `theorem` @ :161

```lean
theorem reported_bounds (C : V → V → ℂ) (hC : ∀ i j, ‖C i j‖ ≤ 1) (i j : V) :
    0 ≤ reported C i j ∧ reported C i j ≤ 1
```

- **Says:** If ‖C‖ ≤ 1 entrywise then 0 ≤ reported ≤ 1.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### phase_drive_bounds — `theorem` @ :173

```lean
theorem phase_drive_bounds (eta mu alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (heta : 0 ≤ eta) (hmu : 0 ≤ mu) (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1)
    (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (n : ℕ) (i j : V) :
    -mu ≤ sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ∧
      sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j ≤ eta
```

- **Says:** −μ ≤ sourceDrive(traj at n+1) ≤ η under the stated nonneg/α/C0 premises (assumed).
- **Does NOT say:** Does not cover the normalised drive or the B dynamics.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### phase_normalized_drive_bounds — `theorem` @ :186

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

> docstring: /-- Normalised004drive range on the actual phase-specific trajectory. -/

- **Says:** The drive over γ lies in [−μ/γ, η/γ] (γ > 0 assumed).
- **Does NOT say:** Nothing about the engine's projection.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### phase_positiveRow_bound — `theorem` @ :200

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

> docstring: /-- The old coarse degree envelope, now on the specified phase input.
This does NOT sharpen the N=12 future-band hypothesis. -/

- **Says:** The per-row sum of clipped positive normalised drives is ≤ (|V|−1)·η/γ.
- **Does NOT say:** Docstring: 'This does NOT sharpen the N=12 future-band hypothesis' — N=12 stays a paper-level claim; nothing about the gate.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### drive_eta_response — `theorem` @ :218

```lean
theorem drive_eta_response (eta mu delta : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive (eta + delta) mu C i j - sourceDrive eta mu C i j = delta * reported C i j
```

> docstring: /-- Missing eta cannot survive this exact response, even if loose bounds survive. -/

- **Says:** The drive's exact response to an η-perturbation: Δdrive = δ·reported — 'Missing eta cannot survive this exact response'.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes (pure algebra on the def).
- **Ledger:** NONE · **Proposal:** NONE

### reported_diag — `theorem` @ :224

```lean
theorem reported_diag (C : V → V → ℂ) (i : V) : reported C i i = 0
```

> docstring: /-- (N2) The reported coherence has a zero diagonal (engine `fill_diagonal(R, 0)`). -/

- **Says:** reported C i i = 0 (engine `fill_diagonal(R, 0)` noted in docstring N2).
- **Does NOT say:** Does not say the engine's diagonal zeroing equals this (float64 vs exact reals).
- Not wiring-blind: pins the zero diagonal.
- **Ledger:** NONE · **Proposal:** NONE

### reported_offdiag — `theorem` @ :228

```lean
theorem reported_offdiag (C : V → V → ℂ) {i j : V} (h : i ≠ j) :
    reported C i j = (‖C i j‖ + ‖C j i‖) / 2
```

> docstring: /-- (N1) Off the diagonal the reported value is the average of the two directed magnitudes. -/

- **Says:** Off the diagonal reported is the average of the two directed magnitudes (N1).
- **Does NOT say:** Not the modulus of the average, not a one-sided modulus.
- Not wiring-blind: pins abs-first-then-average.
- **Ledger:** NONE · **Proposal:** NONE

### reported_symm — `theorem` @ :234

```lean
theorem reported_symm (C : V → V → ℂ) (i j : V) : reported C i j = reported C j i
```

> docstring: /-- (N1) The reported coherence is symmetric (engine `0.5 * (R + R.T)`), although `C` need not
be. -/

- **Says:** reported is symmetric (engine `0.5 * (R + R.T)` noted) although C need not be.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins symmetrisation of the REPORTED value.
- **Ledger:** NONE · **Proposal:** NONE

### sourceDrive_diag — `theorem` @ :239

```lean
theorem sourceDrive_diag (eta mu : ℝ) (C : V → V → ℂ) (i : V) : sourceDrive eta mu C i i = -mu
```

- **Says:** On the diagonal the drive is −μ.
- **Does NOT say:** Nothing about the engine.
- Follows the defs.
- **Ledger:** NONE · **Proposal:** NONE

### sourceDrive_symm — `theorem` @ :242

```lean
theorem sourceDrive_symm (eta mu : ℝ) (C : V → V → ℂ) (i j : V) :
    sourceDrive eta mu C i j = sourceDrive eta mu C j i
```

- **Says:** The drive is symmetric in i,j.
- **Does NOT say:** Nothing about the engine.
- Follows the defs.
- **Ledger:** NONE · **Proposal:** NONE

### main_preM_source_formula — `theorem` @ :249

```lean
theorem main_preM_source_formula (p : AIEFGate.Params) (eta mu : ℝ)
    (C : V → V → ℂ) (B : V → V → ℝ) (i j : V) :
    AIEFGate.MatrixForm.preM p (sourceDrive eta mu C) B i j =
      B i j + p.dt * ((eta + mu) * reported C i j - mu - p.γ * B i j)
```

> docstring: /-- Actual current-main preM, not an old/private gate implementation. -/

- **Says:** Current-main preM with the source drive: B + dt·((η+μ)·reported − μ − γ·B) (by rfl).
- **Does NOT say:** Does not cover the clip at 0, symmetrisation of B, the projection, or shuffle_driver.
- Not wiring-blind: pins the drive formula limb of M7.
- **Ledger:** NONE · **Proposal:** NONE

### main_phase_preM — `theorem` @ :255

```lean
theorem main_phase_preM (p : AIEFGate.Params) (eta mu alpha : ℝ)
    (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (B : V → V → ℝ) (i j : V) :
    AIEFGate.MatrixForm.preM p
      (sourceDrive eta mu (coherenceTrace alpha C0 d x0 u omega tau (n + 1))) B i j =
      B i j + p.dt * ((eta + mu) *
        reported (coherenceTrace alpha C0 d x0 u omega tau (n + 1)) i j - mu - p.γ * B i j)
```

> docstring: /-- After-coherence main interface, with no arbitrary phase/input parameter. -/

- **Says:** The after-coherence main interface: preM reads the ALREADY-UPDATED trace (coherenceTrace (n+1)), giving B + dt·((η+μ)·reported(traj n+1) − μ − γ·B).
- **Does NOT say:** Nothing about the engine's in-place update order beyond this index convention (n+1 = after ingesting input n).
- Not wiring-blind: the n+1 index is load-bearing for M6(a) (a read of `coherenceTrace n` would be the falsifier's observation).
- **Ledger:** NONE · **Proposal:** NONE

### main_phase_stepM_eq_stepB — `theorem` @ :266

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

> docstring: /-- The phase drive satisfies the symmetry hypothesis of `main`'s `stepM_eq_stepB`: the matrix
step with the phase-specific drive equals the edge-vector step. -/

- **Says:** Under symmetry of B (assumed hB) the matrix step with the phase drive equals the edge-vector step of main.
- **Does NOT say:** Does not prove the engine's B stays symmetric, and nothing about the projection.
- Wiring-blind: yes given the symmetry hypothesis.
- **Ledger:** NONE · **Proposal:** NONE

### probeX — `def` @ :282

```lean
def probeX (_ : Fin 2) : ℝ
```

> docstring: /-! Nonzero held probes (node-uniform, `C0 = 1`), with the source phase convention in their
conclusions. -/

- **Says:** Probe initial phase 0.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probeU — `def` @ :283

```lean
def probeU (_ : ℕ) (_ : Fin 2) : ℝ
```

- **Says:** Probe increment π/2 per step (node-uniform).
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probeOmega — `def` @ :284

```lean
def probeOmega (_ : Fin 2) : ℝ
```

- **Says:** Probe ω = 1 (node-uniform).
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probeC0 — `def` @ :285

```lean
def probeC0 (_ _ : Fin 2) : ℂ
```

- **Says:** Probe initial coherence 1 everywhere.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### reference_zero — `theorem` @ :287 · **private**

```lean
private theorem reference_zero (d : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi 0 i j = -1
```

- **Says:** [private] At read time 0 with the probe data the input is −1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### reference_step — `theorem` @ :291 · **private**

```lean
private theorem reference_step (d n : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi (n + 1) i j =
      inputPhasor d probeX probeU probeOmega Real.pi n i j *
        (if n < d then Complex.I else 1)
```

- **Says:** [private] Probe input ratio at step n: multiply by I for n < d, by 1 for n ≥ d (the switch-on threshold made concrete).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the n < d threshold.
- **Ledger:** NONE · **Proposal:** NONE

### reference_values — `theorem` @ :302 · **private**

```lean
private theorem reference_values (i j : Fin 2) :
    inputPhasor 2 probeX probeU probeOmega Real.pi 0 i j = -1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 1 i j = -Complex.I ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 2 i j = 1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 3 i j = 1
```

- **Says:** [private] The probe input at read times 0..3 with d = 2: −1, −i, 1, 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_coherence_values — `theorem` @ :326

```lean
theorem probe_coherence_values (i j : Fin 2) :
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 i j = 0 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2 i j = -Complex.I/2 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 3 i j = 1/2-Complex.I/4 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 4 i j = 3/4-Complex.I/8
```

- **Says:** The EMA trace of the held probe at steps 1..4: 0, −i/2, 1/2−i/4, 3/4−i/8 (α = 1/2, C0 = 1).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_input_offset_value — `theorem` @ :337

```lean
theorem probe_input_offset_value :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 = -1
```

> docstring: /-- Value of the input at read time `0` with `ω = 1`, `τ = π` (nonzero offset
`(ω_i+ω_j)/2 · τ = π`): `exp(i (0 − 0 − π)) = −1`; with the offset dropped it would be `1`. -/

- **Says:** With ω = 1, τ = π the offset (ω_i+ω_j)/2·τ = π gives exp(−iπ) = −1; the docstring records that dropping the offset would give 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins a NONZERO offset contribution.
- **Ledger:** NONE · **Proposal:** NONE

### probe_coherence_input_asym_omega — `theorem` @ :344

```lean
theorem probe_coherence_input_asym_omega :
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 0 1 = -Complex.I ∧
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 1 0 = -Complex.I
```

> docstring: /-- (N2) Asymmetric-`ω` value of the coherence input: `ω = (1, 0)`, `τ = π`, no increments, read
time `0`; the offset is the mean `1/2 · π`, so `exp(−i π/2) = −i` for both `(0,1)` and `(1,0)`.
`ω_i` alone (`−1` at `(0,1)`), `ω_j` alone (`1`) or a node-uniform `ω` all differ. -/

- **Says:** Asymmetric-ω value probe: with ω = (1,0) the mean-offset gives −i at both (0,1) and (1,0); ω_i alone (−1), ω_j alone (1), or uniform ω all differ (docstring).
- **Does NOT say:** Nothing about the engine's twelve frequencies.
- Not wiring-blind: pins the MEAN of the two ω.
- **Ledger:** NONE · **Proposal:** NONE

### probe_late_start — `theorem` @ :352

```lean
theorem probe_late_start : lateSource 2 probeU 1 (0 : Fin 2) = 0
```

- **Says:** Value probe: lateSource 2 probeU 1 = 0 (startup limb).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins n < d ⇒ 0.
- **Ledger:** NONE · **Proposal:** NONE

### probe_reported_second — `theorem` @ :355

```lean
theorem probe_reported_second :
    reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2) 1 =
      1/2
```

- **Says:** At the held probe's step 2 the reported value at (0,1) is 1/2.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_drive_second — `theorem` @ :361

```lean
theorem probe_drive_second :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2)
      1 = 1/2
```

- **Says:** The drive of the same state at (0,1) is 1/2 (η=2, μ=1).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_three_value — `theorem` @ :370

```lean
theorem inputPhasor_delay_three_value :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 = Complex.I
```

> docstring: /-! Facts about `Phase.inputPhasor` at other `d`/`τ` (and two arithmetic comparisons), compared
with the `d = 2` input of the held probe. They are facts about the function from cycle 011, NOT
evidence that a mutated implementation of this file is caught (see the mutation check, M37 ff.). -/

- **Says:** Fact about Phase.inputPhasor at d = 3 (value = i at read time 3).
- **Does NOT say:** Docstring: facts about the cycle-011 function, NOT mutation evidence.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_one_value — `theorem` @ :383

```lean
theorem inputPhasor_delay_one_value :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 = -Complex.I
```

- **Says:** Fact about inputPhasor at d = 1 (−i at read time 2).
- **Does NOT say:** Same disclaimer.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_zero_value — `theorem` @ :393

```lean
theorem inputPhasor_delay_zero_value :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 = -1
```

- **Says:** Fact about inputPhasor at d = 0 (−1 at read time 1).
- **Does NOT say:** Same disclaimer.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_no_offset_value — `theorem` @ :398

```lean
theorem inputPhasor_no_offset_value :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 = 1
```

- **Says:** Fact about inputPhasor with τ = 0 (value 1 at read time 0).
- **Does NOT say:** Same disclaimer.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### early_start_nonzero — `theorem` @ :402

```lean
theorem early_start_nonzero : probeU 0 (0 : Fin 2) ≠ 0
```

- **Says:** The probe increment is nonzero at step 0 (probeU 0 ≠ 0).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe sanity check.
- **Ledger:** NONE · **Proposal:** NONE

### probeParams — `def` @ :407

```lean
def probeParams : AIEFGate.Params
```

> docstring: /-- Current-main parameter record for a nonzero pre-clip witness. -/

- **Says:** A Params record for a nonzero pre-clip witness (dt = π/2, γ = 1, cap = 0, ε = (10^12)⁻¹, gaps 1).
- **Does NOT say:** Not the engine's frozen config (dt = 1/100 etc.).
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probe_main_preM — `theorem` @ :416

```lean
theorem probe_main_preM :
    AIEFGate.MatrixForm.preM probeParams
      (sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2))
      (fun _ _ => 0) (0 : Fin 2) 1 = Real.pi / 4
```

- **Says:** preM of the held probe at (0,1) equals π/4 (value probe through the real interface).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_three_differs — `theorem` @ :423

```lean
theorem inputPhasor_delay_three_differs :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 3 0 1
```

- **Says:** Wrong-delay variant differs: d = 3 input ≠ the d = 2 convention input at read time 3.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe (wrong d is detectable).
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_one_differs — `theorem` @ :431

```lean
theorem inputPhasor_delay_one_differs :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 2 0 1
```

- **Says:** Wrong-delay variant differs (d = 1 vs the d = 2 convention).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_delay_zero_differs — `theorem` @ :439

```lean
theorem inputPhasor_delay_zero_differs :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 1 0 1
```

- **Says:** Wrong-delay variant differs (d = 0 vs the convention).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor_no_offset_differs — `theorem` @ :447

```lean
theorem inputPhasor_no_offset_differs :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1
```

- **Says:** Dropped-offset variant differs: τ = 0 input ≠ the τ = π convention input.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe (dropped offset is detectable).
- **Ledger:** NONE · **Proposal:** NONE

### constant_input_differs — `theorem` @ :453

```lean
theorem constant_input_differs :
    (1 / 2 : ℂ) * probeC0 0 1 + ((1 - 1/2 : ℝ) : ℂ) * Complex.exp 0 ≠
      coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 0 1
```

- **Says:** A constant (non-phasor) input differs from the probe's first trace step.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### drive_without_eta_differs — `theorem` @ :459

```lean
theorem drive_without_eta_differs :
    (1 : ℝ) * reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2)
        (0 : Fin 2) 1 - 1 ≠
      sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) 0 1
```

- **Says:** The η-less drive differs from the sourceDrive value at the probe.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe (missing η detectable).
- **Ledger:** NONE · **Proposal:** NONE

### probeU2 — `def` @ :471

```lean
def probeU2 (_ : ℕ) (i : Fin 2) : ℝ
```

> docstring: /-! (N1, N5) Asymmetric, node-dependent probe with the engine's zero initial coherence.
`D = 1`, `x0 = 0`, `ω = 0`, `τ = 0`; node 0 advances by `π/2` per step, node 1 not at all, `C0 = 0`,
`α = 1/2`. Then `C₁ = 1/2` everywhere and `C₂ 0 j = 1/4 + i/2`, `C₂ 1 j = 3/4`, so the directed
magnitudes differ and the reported value must be their average. -/

- **Says:** Asymmetric probe increments: π/2 on node 0, 0 on node 1.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probeOmega0 — `def` @ :472

```lean
def probeOmega0 (_ : Fin 2) : ℝ
```

- **Says:** Asymmetric probe ω = 0.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### probeC00 — `def` @ :473

```lean
def probeC00 (_ _ : Fin 2) : ℂ
```

- **Says:** Asymmetric probe C0 = 0 — the engine's zero initial coherence (docstring N5).
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### asym_input_zero — `theorem` @ :475 · **private**

```lean
private theorem asym_input_zero (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 0 i j = 1
```

- **Says:** [private] Asymmetric probe: input = 1 at read time 0.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### asym_input_one — `theorem` @ :479 · **private**

```lean
private theorem asym_input_one (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 1 i j = if i = 0 then Complex.I else 1
```

- **Says:** [private] Asymmetric probe: input at read time 1 is i on node 0, 1 on node 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_coherence_values — `theorem` @ :484

```lean
theorem probe_asym_coherence_values (j : Fin 2) :
    (∀ i, coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 1/2) ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 j = 1/4 + Complex.I/2 ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 j = 3/4
```

- **Says:** Asymmetric probe trace values: C₁ = 1/2 everywhere; C₂(0,j) = 1/4 + i/2; C₂(1,j) = 3/4.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe (node-dependent).
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_directed_magnitudes — `theorem` @ :494

```lean
theorem probe_asym_directed_magnitudes :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ = Real.sqrt 5 / 4 ∧
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖ = 3 / 4
```

> docstring: /-- The two directed magnitudes differ on the asymmetric probe: `√5/4` against `3/4`. -/

- **Says:** The two directed magnitudes differ: √5/4 vs 3/4.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins asymmetry of the directed moduli.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_directed_ne — `theorem` @ :510

```lean
theorem probe_asym_directed_ne :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ ≠
      ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖
```

- **Says:** The two directed magnitudes are unequal (√5 ≠ 3 argument).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe (one-sided R detectable).
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_reported — `theorem` @ :525

```lean
theorem probe_asym_reported :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 1 =
      (3 + Real.sqrt 5) / 8
```

> docstring: /-- (N1) The reported value is the symmetrised average `(3 + √5)/8`, strictly between the two
directed magnitudes; the one-sided `‖C i j‖` (`√5/4`) or `‖C j i‖` (`3/4`) is not it. Proved
directly from the definition of `reported` (not through `reported_offdiag`), so that a mutated
`reported` fails here as well. -/

- **Says:** The reported value of the asymmetric probe is (3+√5)/8 — strictly between the directed magnitudes; proved directly from the def so a mutated reported fails here.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the symmetrised average against one-sided or modulus-of-average variants.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_reported_swapped — `theorem` @ :532

```lean
theorem probe_asym_reported_swapped :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (1 : Fin 2) 0 =
      (3 + Real.sqrt 5) / 8
```

- **Says:** Swapped indices give the same reported value (symmetry probe).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins reported_symm behaviour.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_drive — `theorem` @ :539

```lean
theorem probe_asym_drive :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2)
      1 = 3 * ((3 + Real.sqrt 5) / 8) - 1
```

- **Says:** The drive of the asymmetric probe at (0,1) is 3((3+√5)/8) − 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_reported_diag — `theorem` @ :546

```lean
theorem probe_asym_reported_diag :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 0 =
      0
```

> docstring: /-- The diagonal of the same trajectory is reported as `0`, although `C₂ 0 0 = 1/4 + i/2`. -/

- **Says:** The diagonal reports 0 although C₂(0,0) ≠ 0.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the zero diagonal against a nonzero-C diagonal.
- **Ledger:** NONE · **Proposal:** NONE

### probe_alpha_quarter — `theorem` @ :554

```lean
theorem probe_alpha_quarter (i j : Fin 2) :
    coherenceTrace (1/4) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 3/4
```

> docstring: /-- `α = 1/2` is self-dual (`α = 1 - α`), so the probes above cannot see an `α ↔ 1 - α` swap;
with `α = 1/4` and `C0 = 0`, `C₁ = (1 - α) z₀ = 3/4` (a swap would give `1/4`). -/

- **Says:** α = 1/4 probe: C₁ = 3/4 — the file notes α = 1/2 is self-dual (α = 1−α) so the earlier probes cannot see an α ↔ 1−α swap.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the α vs 1−α assignment.
- **Ledger:** NONE · **Proposal:** NONE


---
**Module-level red-team note.** The `*_differs` theorems are explicit wrong-variant kills (wrong d, dropped offset, constant input, η-less drive), and `probe_asym_*` kills one-sided or modulus-of-average `reported`. The wiring-blind set is exactly the norm/bound family (`input_norm`, `coherenceTrace_unitDisk`, `reported_bounds`, `phase_drive_bounds`, `phase_normalized_drive_bounds`, `phase_positiveRow_bound`, `drive_eta_response`, `main_phase_stepM_eq_stepB`): they would hold for wrong phase wiring, and must never be cited as evidence that the wiring is right.
