# INVENTORY — PhaseIncrement (AIEFGate.Phase) — Arena_Integrator_02 wave 4 replication

**Module:** `lean/AIEFGateCore/AIEFGateCore/PhaseIncrement.lean` @ `main 2c4a460` (blob `35e442fe9d3469ee3ad374934c10e91b357330ad`, verified against the pin; 167 lines)
**Names/lines/signatures:** `evidence_files/rep4_extraction_2c4a460_v2.json` (my own extraction; every quote below is the JSON's verbatim slice, byte-identical to the pinned blob by construction and re-verified whitespace-normalised).
**Imports (within package):** `AIEFGateCore.HistoryBuffer` (+ Mathlib Trigonometric.Bounds, Archimedean.Real.Basic, Ring, FieldSimp, NormNum, Linarith). **`variable {ι : Type*}`** at :43 applies to all statements.
**Counts under my rule (comment-blanked, line-start declarations):** `theorem` 6 · `lemma` 0 · `def` 5 · `private` 0 · `structure`/`abbrev`/`instance`/`example` 0.
**Assumed rather than derived:** nothing is hypothesised here; `u` is **free data** in every statement (no statement derives the increment from B, ω or the coupling — see M9).
**Numbers in docstrings/names:** `cycle 011`, md5 `b26f225f…` (bookkeeping); `π/2`, `2`, `1` in probes are **proved by the named theorems** (labels below). The docstring's own summary ('the first live delayed increment is n=D') is prose restating `delayedIncrement`'s def (both).
**I did not run Lean.** All build/axiom facts: NOT RUN. Lines from my JSON only.

---

### phasor — `def` @ :45

```lean
noncomputable def phasor (t : ℝ) : ℂ
```

- **Says:** Maps a real angle t to the unit-modulus complex exponential exp(i t).
- **Does NOT say:** Nothing about delay, offsets, phases or the engine; it does not claim exp is the only unit-modulus map.
- Wiring-blind: yes — pure definition, no i/j/d/τ/ω wiring involved.
- **Ledger:** NONE · **Proposal:** NONE

### wrapPhase — `def` @ :47

```lean
noncomputable def wrapPhase (t : ℝ) : ℝ
```

- **Says:** Wraps a real angle into [0, 2π) by subtracting floor(t/(2π))·2π.
- **Does NOT say:** Does not say the engine wraps the same way (the engine uses np.mod, `aief_experiment_engine_v1.py:836-839`); negative-input behaviour is not compared here.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### phaseTrace — `def` @ :50

```lean
noncomputable def phaseTrace (x0 : ι → ℝ) (u : ℕ → ι → ℝ) : ℕ → ι → ℝ
  | 0 => x0
  | n + 1 => fun i => wrapPhase (phaseTrace x0 u n i + u n i)
```

- **Says:** The wrapped phase trace of node i under increments u: x0 at step 0, each step adds u n i then re-wraps.
- **Does NOT say:** Nothing about where u comes from (u is free data) and nothing about B, ω, delay or the gate.
- Wiring-blind: definitional; the probes below pin what matters.
- **Ledger:** NONE · **Proposal:** NONE

### inputPhasor — `def` @ :54

```lean
noncomputable def inputPhasor (d : ℕ) (x0 : ι → ℝ) (u : ℕ → ι → ℝ)
    (omega : ι → ℝ) (tau : ℝ) (n : ℕ) (i j : ι) : ℂ
```

- **Says:** The coherence input z_n(i,j) = phasor(θ_i(n) − h_n(j) − ((ω_i+ω_j)/2)·τ), with h_n the OLDEST slot of the history trace of the same wrapped phase trace: row index i is the current phase, column index j the delayed one.
- **Does NOT say:** Does not assert the engine computes this (that is PhaseCoherence.input_engine_convention's source-convention claim); says nothing about float64 or wrapped-vs-stored differences.
- Wiring-blind: definitional — value probes pin oldest-slot read, i-current/j-delayed roles, and the mean-of-two-ω offset.
- **Ledger:** NONE · **Proposal:** NONE

### delayedIncrement — `def` @ :60

```lean
noncomputable def delayedIncrement (d : ℕ) (u : ℕ → ι → ℝ) (n : ℕ) (j : ι) : ℝ
```

- **Says:** L_n(j) = 0 for n < d, u(n−d) j for n ≥ d: the delayed phase's increment, first live at n = d.
- **Does NOT say:** Does not say the engine's integer delay and its τ are coupled (the engine requires delay_steps·dt = τ exactly, `aief_experiment_engine_v1.py:232-237`).
- Wiring-blind: definitional; the probe pins the threshold.
- **Ledger:** NONE · **Proposal:** NONE

### phasor_wrap — `theorem` @ :64

```lean
theorem phasor_wrap (t : ℝ) : phasor (wrapPhase t) = phasor t
```

> docstring: /-- Floor-based wrapping changes an angle only by an integer period. -/

- **Says:** Floor-based wrapping changes an angle only by an integer multiple of 2π: phasor(wrapPhase t) = phasor t.
- **Does NOT say:** Nothing about delay, the offset, or the engine's wrapping routine.
- Wiring-blind: yes — no wiring appears; would hold for any definition of the input.
- **Ledger:** NONE · **Proposal:** NONE

### delayed_input_step — `theorem` @ :71

```lean
theorem delayed_input_step (d : ℕ) (x0 : ι → ℝ) (u : ℕ → ι → ℝ)
    (omega : ι → ℝ) (tau : ℝ) (n : ℕ) (i j : ι) :
    inputPhasor d x0 u omega tau (n + 1) i j =
      inputPhasor d x0 u omega tau n i j *
        phasor (u n i - delayedIncrement d u n j)
```

> docstring: /-- Startup has zero delayed increment; the first live delayed increment is n=D. -/

- **Says:** The input phasor advances from n to n+1 by the ratio exp(i(u_n i − L_n j)); the docstring records 'Startup has zero delayed increment; the first live delayed increment is n=D'.
- **Does NOT say:** Nothing about the static offset ((ω_i+ω_j)/2)·τ: the file says 'these three theorems say nothing about the offset (dropping it survives in this file; PhaseCoherence.input_engine_convention pins it)'.
- Offset-blind: would still hold with the offset dropped (the step is a ratio). A wrong-slot read would restate the identity with a different L_n; the probes, not this theorem, pin the slot.
- **Ledger:** NONE · **Proposal:** NONE

### delayed_input_chord_bound — `theorem` @ :97

```lean
theorem delayed_input_chord_bound (d : ℕ) (x0 : ι → ℝ) (u : ℕ → ι → ℝ)
    (omega : ι → ℝ) (tau : ℝ) (n : ℕ) (i j : ι) :
    ‖inputPhasor d x0 u omega tau (n + 1) i j - inputPhasor d x0 u omega tau n i j‖ ≤
      |u n i - delayedIncrement d u n j|
```

> docstring: /-- Circular chord bound, NOT a Euclidean difference of stored representatives. -/

- **Says:** The circular chord bound ‖z_{n+1} − z_n‖ ≤ |u_n i − L_n j|.
- **Does NOT say:** Not a bound on the Euclidean difference of stored wrapped representatives (its own docstring), and nothing about the engine's u.
- Wiring-blind: yes — a generic norm inequality given the step identity.
- **Ledger:** NONE · **Proposal:** NONE

### probe_delayed_increment_values — `theorem` @ :119

```lean
theorem probe_delayed_increment_values :
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 0 () = 0 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 1 () = 0 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 2 () = 1 ∧
    delayedIncrement 2 (fun (n : ℕ) (_ : Unit) => (n : ℝ) + 1) 3 () = 2
```

> docstring: /-- `delayedIncrement 2` of the increment sequence `u n = n + 1`: `0, 0, u 0, u 1`. -/

- **Says:** Value probe: delayedIncrement 2 of u_n = n+1 is 0, 0, 1, 2 at n = 0..3.
- **Does NOT say:** Nothing about the engine's increment sequence.
- Not wiring-blind: a wrong threshold (e.g. `if d < n`) changes one of the four values.
- **Ledger:** NONE · **Proposal:** NONE

### probe_input_delay_values — `theorem` @ :128

```lean
theorem probe_input_delay_values :
    inputPhasor 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ i => if i = 0 then Real.pi / 2 else 0)
      (fun _ => (0 : ℝ)) 0 1 0 0 = Complex.I
```

> docstring: /-- One-step value of the input phasor with delay `D = 1`: node 0 advances by `π/2`, so
`z₁ 0 0 = exp(i (θ₁ 0 − θ₀ 0)) = i`; reading the newest slot would give `1`. -/

- **Says:** Value probe: with D = 1 and node 0 advancing π/2 at step 0, z_1(0,0) = i; the docstring records that reading the NEWEST slot would give 1.
- **Does NOT say:** Nothing about ω or τ (both zero here).
- Not wiring-blind: pins the oldest-slot read.
- **Ledger:** NONE · **Proposal:** NONE

### probe_input_asym_omega_value — `theorem` @ :150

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

> docstring: /-- (N2) Asymmetric-`ω` value probe of the static offset `(ω_i + ω_j)/2 · τ`: `D = 1`, `x0 = 0`, no
increments, `τ = π`, `ω = (1, 0)` (the two nodes differ). The offset is the MEAN of the two natural
frequencies, so the input is `exp(−i π) = −1` for `(0,0)`, `exp(−i π/2) = −i` for both `(0,1)`
and `(1,0)`, and `1` for `(1,1)`. Using `ω_i` only, `ω_j` only, a node-uniform `ω`, or no offset
changes at least one of the four values. -/

- **Says:** Value probe: with ω = (1,0), τ = π, no increments, the four (i,j) values (−1, −i, −i, 1) pin the MEAN of the two natural frequencies as the offset.
- **Does NOT say:** Nothing about the engine's twelve frequencies or float64.
- Not wiring-blind: ω_i-only, ω_j-only, node-uniform ω, or a dropped offset changes at least one value (docstring N2).
- **Ledger:** NONE · **Proposal:** NONE


---
**Module-level red-team note.** The file itself states the decisive blind spot: the ratio theorems survive a dropped offset, so any mirror verdict about the offset must rest on `inputPhasor`'s definition and the value probes (`probe_input_asym_omega_value`, `probe_input_delay_values`), not on `delayed_input_step`. **Trailing `#print`/`#eval` lines: none.**
