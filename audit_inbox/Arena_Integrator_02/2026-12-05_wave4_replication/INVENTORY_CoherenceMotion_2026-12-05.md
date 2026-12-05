# INVENTORY — CoherenceMotion (AIEFGate.CoherenceMotion) — Arena_Integrator_02 wave 4 replication

**Module:** `lean/AIEFGateCore/AIEFGateCore/CoherenceMotion.lean` @ `main 2c4a460` (blob `420f2c70dfbac2e332a7bd27e6050ad34c08f841`, verified; 541 lines)
**Names/lines/signatures:** `evidence_files/rep4_extraction_2c4a460_v2.json` (quotes byte-identical to the pin).
**Imports:** `Mathlib.Analysis.Complex.ExponentialBounds`, `AIEFGateCore.PhaseCoherence`. **`variable {V : Type*}`** at :88. Namespaces `AIEFGate.CoherenceMotion` (with one anonymous `end`).
**Counts under my rule:** `theorem` 43 · `lemma` 0 · `def` 9 · `private` 7 (`value_phase_zero` :267, `value_input` :276, `value_first_gen` :288, `value_first` :296, `value_zero` :301, `value_second` :339, `alphaE_range` :428) · `structure`/`abbrev`/`instance`/`example` 0.
**Assumed rather than derived:** `ha0/ha1` (0 ≤ α ≤ 1), `hC0` (unit-disk C0) are premises wherever stated; everything about the ENGINE is convention/mapping (docstring names FROZEN_DT/T_WINDOW/MEAN_OMEGA/ALPHA). The docstring's own limit: "It is a *speed limit*, not dynamics… It does not say `R` converges, locks, or stays near any value; it does not involve `B`, the clip/projection, or the gate."
**Numbers in docstrings/names — labelled:**
- `875.4`, i.e. **`876`**: **(ii) docstring arithmetic** derived from the proved bracket (no theorem states 876). My recomputation: 1/(2(1−α)) = 875.396 → 876 — *arithmetic by the Integrator, not a Lean check*.
- **`1213` / `1214`**: **(i)+(iii) proved** (`engine_pow_1213_gt_half`, `engine_pow_1214_lt_half`, `engine_rise_half_not_before_1214`, `engine_fall_zero_not_before_1214`).
- **`4031`**: **(ii)** — the docstring itself says "exact arithmetic, checked in `test_lean_gate_c016.py`, not by a Lean theorem". My recomputation: ln 10/(857/1500000) = 4030.196 → ≥ 4031 — *arithmetic by the Integrator*.
- **`0.00114`**: **(iii) both** — proved as 114/100000 < 2(1−α) < 115/100000 (`engine_speed_limit_value`).
- **`857/600`, `857/1500000`**: **(i) proved** as `alphaE`/`alphaE_exact` constants; independently checked against the engine's twelve frequencies (mean = 857/600 exactly — *arithmetic by the Integrator*).
- `0.9994288298464774`, `17.502917152858814`, `17.5`, `1.43`, `2427`, `1214` in prose elsewhere: engine displays/approximations (see MIRRORS M8 and the FrequencyLock inventory).
**I did not run Lean.** Build/axiom facts: NOT RUN. **Trailing `#print`/`#eval` lines: none** (the docstring records they were removed; `check_lean_gate.sh` step 7 audits every declaration — NOT RUN here).

---

### complex_step_bounds — `theorem` @ :93

```lean
theorem complex_step_bounds (alpha : ℝ) (C z : ℂ) (ha0 : 0 ≤ alpha)
    (ha1 : alpha ≤ 1) (hz : ‖z‖ = 1) :
    alpha * ‖C‖ - (1-alpha) ≤ ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ∧
      ‖(alpha : ℂ)*C + ((1-alpha : ℝ) : ℂ)*z‖ ≤ alpha * ‖C‖ + (1-alpha)
```

> docstring: /-- Pure norm inequality, not a replacement coherence/model definition. -/

- **Says:** Pure norm inequality for α·C + (1−α)·z with ‖z‖ = 1: α‖C‖ − (1−α) ≤ ‖·‖ ≤ α‖C‖ + (1−α).
- **Does NOT say:** Docstring N1: 'not a replacement coherence/model definition'; it uses no phase structure, delay, ω or B — the same bound holds for ANY unit input.
- WIRING-BLIND: yes — would still hold if the phase wiring were wrong (swap i/j, wrong slot, wrong constant).
- **Ledger:** NONE · **Proposal:** NONE

### reported_nonneg — `theorem` @ :109

```lean
theorem reported_nonneg (C : V → V → ℂ) (i j : V) :
    0 ≤ PhaseCoherence.reported C i j
```

- **Says:** reported is ≥ 0.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### reported_step_bounds — `theorem` @ :117

```lean
theorem reported_step_bounds (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha * PhaseCoherence.reported C i j - (1-alpha) ≤
      PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j ∧
    PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j ≤
      alpha * PhaseCoherence.reported C i j + (1-alpha)
```

> docstring: /-- Derived one-step envelope for the actual P5coherenceStep, not an assumed Rband.
No initial-unit-disk premise is needed for this state-dependent statement. -/

- **Says:** One-step envelope for the actual coherenceStep: α·reported − (1−α) ≤ reported' ≤ α·reported + (1−α) (no initial-unit-disk premise needed).
- **Does NOT say:** Not a statement about R's trajectory or the engine.
- Wiring-blind: yes (holds for any unit-modulus input; derived through input_norm).
- **Ledger:** NONE · **Proposal:** NONE

### reported_step_signed — `theorem` @ :147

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

> docstring: /-- Increase and decrease are not governed by the same smaller coefficient. -/

- **Says:** Signed one-step bound: −(1−α)(1+R) ≤ R' − R ≤ (1−α)(1−R) — 'increase and decrease are not governed by the same smaller coefficient'.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### reported_step_abs_state_bound — `theorem` @ :158

```lean
theorem reported_step_abs_state_bound (alpha : ℝ) (C : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |PhaseCoherence.reported (PhaseCoherence.coherenceStep alpha C d x0 u omega tau n) i j -
        PhaseCoherence.reported C i j| ≤ (1-alpha)*(1 + PhaseCoherence.reported C i j)
```

- **Says:** |R' − R| ≤ (1−α)(1+R) statewise.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### rTrace — `def` @ :170

```lean
def rTrace (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ)
    (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i j : V) : ℝ
```

> docstring: /-- Observable wrapper only; no new state or new coherence recurrence. -/

- **Says:** Observable wrapper: rTrace = reported ∘ coherenceTrace ('no new state or new coherence recurrence').
- **Does NOT say:** Not a new model.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### trace_step_bounds — `theorem` @ :174

```lean
theorem trace_step_bounds (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha * rTrace alpha C0 d x0 u omega tau n i j - (1-alpha) ≤
      rTrace alpha C0 d x0 u omega tau (n+1) i j ∧
    rTrace alpha C0 d x0 u omega tau (n+1) i j ≤
      alpha * rTrace alpha C0 d x0 u omega tau n i j + (1-alpha)
```

- **Says:** trace form of the one-step envelope.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### trace_step_abs_state_bound — `theorem` @ :184

```lean
theorem trace_step_abs_state_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      (1-alpha)*(1 + rTrace alpha C0 d x0 u omega tau n i j)
```

- **Says:** trace form of the statewise absolute bound.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### trace_step_abs_le — `theorem` @ :194

```lean
theorem trace_step_abs_le (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      2*(1-alpha)
```

> docstring: /-- Current unit-disk range is inherited from C0, not postulated as a future band. -/

- **Says:** With ‖C0‖ ≤ 1 (assumed): |R_{n+1} − R_n| ≤ 2(1−α) — 'Current unit-disk range is inherited from C0, not postulated as a future band'.
- **Does NOT say:** Does not cover non-unit C0 (nonunit_initial_refuted).
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### trace_step_abs_le_min — `theorem` @ :207

```lean
theorem trace_step_abs_le_min (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC0 : ∀ i j, ‖C0 i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    |rTrace alpha C0 d x0 u omega tau (n+1) i j - rTrace alpha C0 d x0 u omega tau n i j| ≤
      min 1 (2*(1-alpha))
```

- **Says:** |R_{n+1} − R_n| ≤ min 1 (2(1−α)) under the same premises.
- **Does NOT say:** For α < 1/2 the min is just 1 (docstring: 'trivial because R ∈ [0,1]'); nothing about the engine.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### trace_diagonal — `theorem` @ :225

```lean
theorem trace_diagonal (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (n : ℕ) (i : V) :
    rTrace alpha C0 d x0 u omega tau n i i = 0
```

- **Says:** rTrace's diagonal is 0 at every read.
- **Does NOT say:** Nothing about the engine.
- Wiring-blind along phase axes (follows reported_diag).
- **Ledger:** NONE · **Proposal:** NONE

### trace_rise_bound — `theorem` @ :232

```lean
theorem trace_rise_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 - rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 - rTrace alpha C0 d x0 u omega tau n i j
```

> docstring: /-- The upper envelope of `trace_step_bounds` iterated gives
`1 - R_n ≥ α^n (1 - R_0)`. In particular for `0 < α` and `R_0 < 1`, `R` is below `1` at every
finite step. -/

- **Says:** Iterated upper envelope: α^n(1 − R_0) ≤ 1 − R_n — R is below 1 at every finite step for 0 < α, R_0 < 1.
- **Does NOT say:** Does not say R converges to 1 or locks (docstring N1: 'It does not say R converges, locks, or stays near any value').
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### trace_fall_bound — `theorem` @ :247

```lean
theorem trace_fall_bound (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (n : ℕ) (i j : V) :
    alpha ^ n * (1 + rTrace alpha C0 d x0 u omega tau 0 i j) ≤
      1 + rTrace alpha C0 d x0 u omega tau n i j
```

> docstring: /-- The mirror of `trace_rise_bound`: the lower envelope of `trace_step_bounds` iterated gives
`1 + R_n ≥ α^n (1 + R_0)`. -/

- **Says:** Mirror: α^n(1 + R_0) ≤ 1 + R_n.
- **Does NOT say:** Same limits.
- Wiring-blind: yes.
- **Ledger:** NONE · **Proposal:** NONE

### valueX — `def` @ :262

```lean
def valueX (_ : Fin 2) : ℝ
```

- **Says:** Probe initial phase 0.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### valueU — `def` @ :263

```lean
def valueU (_ : ℕ) (_ : Fin 2) : ℝ
```

- **Says:** Probe increment 0 (frozen probe).
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### valueOmega — `def` @ :264

```lean
def valueOmega (_ : Fin 2) : ℝ
```

- **Says:** Probe ω = 1.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### valueC — `def` @ :265

```lean
def valueC (c : ℂ) (_ _ : Fin 2) : ℂ
```

- **Says:** Constant probe state c everywhere.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### value_phase_zero — `theorem` @ :267 · **private**

```lean
private theorem value_phase_zero (n : ℕ) (i : Fin 2) :
    Phase.phaseTrace valueX valueU n i = 0
```

- **Says:** [private] The probe's phase trace is identically 0.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe helper.
- **Ledger:** NONE · **Proposal:** NONE

### value_input — `theorem` @ :276 · **private**

```lean
private theorem value_input (n : ℕ) (i j : Fin 2) :
    PhaseCoherence.coherenceInput 1 valueX valueU valueOmega Real.pi n i j = -1
```

- **Says:** [private] The probe input is −1 at every step (τ = π offset).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe helper (pins the offset!).
- **Ledger:** NONE · **Proposal:** NONE

### value_first_gen — `theorem` @ :288 · **private**

```lean
private theorem value_first_gen (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*C i j - ((1-alpha : ℝ) : ℂ)
```

> docstring: /-- One EMA step from any state `C` with the probe input `-1`: `C₁ = α C - (1 - α)`. -/

- **Says:** [private] One EMA step from any C with input −1: C₁ = α·C − (1−α).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe helper.
- **Ledger:** NONE · **Proposal:** NONE

### value_first — `theorem` @ :296 · **private**

```lean
private theorem value_first (alpha : ℝ) (c : ℂ) (i j : Fin 2) :
    PhaseCoherence.coherenceTrace alpha (valueC c) 1 valueX valueU valueOmega Real.pi 1 i j =
      (alpha : ℂ)*c - ((1-alpha : ℝ) : ℂ)
```

- **Says:** [private] Same for the constant state c.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe helper.
- **Ledger:** NONE · **Proposal:** NONE

### value_zero — `theorem` @ :301 · **private**

```lean
private theorem value_zero (alpha : ℝ) (C : Fin 2 → Fin 2 → ℂ) :
    PhaseCoherence.coherenceTrace alpha C 1 valueX valueU valueOmega Real.pi 0 = C
```

- **Says:** [private] Trace at 0 is C0.
- **Does NOT say:** —
- Not wiring-blind: probe helper.
- **Ledger:** NONE · **Proposal:** NONE

### Rval — `def` @ :305

```lean
def Rval (alpha : ℝ) (c : ℂ) (n : ℕ) : ℝ
```

> docstring: /-- Probe shorthand only, not a new coherence/state model. -/

- **Says:** Probe shorthand for rTrace on the constant probes.
- **Does NOT say:** Not a model.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### probe_half_drop — `theorem` @ :308

```lean
theorem probe_half_drop : Rval (1/2) 1 0 = 1 ∧ Rval (1/2) 1 1 = 0
```

- **Says:** Rval(1/2) 1 = 1 at step 0 and 0 at step 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_half_increase — `theorem` @ :312

```lean
theorem probe_half_increase : Rval (1/2) 0 0 = 0 ∧ Rval (1/2) 0 1 = 1/2
```

- **Says:** Rval(1/2) 0 = 0 then 1/2.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### factor_two_attained — `theorem` @ :318

```lean
theorem factor_two_attained (alpha : ℝ) (hh : 1 / 2 ≤ alpha) (ha1 : alpha ≤ 1) :
    |Rval alpha 1 1 - Rval alpha 1 0| = 2*(1-alpha)
```

> docstring: /-- The factor2 is attained for alpha>=1/2; not a claim of global optimality for
all alpha or production zero-initialised trajectories. -/

- **Says:** The factor 2 is attained for α ≥ 1/2: one step moves R by exactly 2(1−α); docstring warns this is 'not a claim of global optimality'.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### increase_factor_attained — `theorem` @ :329

```lean
theorem increase_factor_attained (alpha : ℝ) (ha1 : alpha ≤ 1) :
    Rval alpha 0 1 - Rval alpha 0 0 = 1-alpha
```

- **Says:** The increase side attains (1−α) exactly.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### value_second — `theorem` @ :339 · **private**

```lean
private theorem value_second (i j : Fin 2) :
    PhaseCoherence.coherenceTrace (3/4) (valueC 1) 1 valueX valueU valueOmega Real.pi 2 i j =
      1/8
```

- **Says:** [private] Two-step probe value 1/8 (α = 3/4).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: probe helper.
- **Ledger:** NONE · **Proposal:** NONE

### probe_two_step — `theorem` @ :348

```lean
theorem probe_two_step : Rval (3/4) 1 0 = 1 ∧ Rval (3/4) 1 2 = 1/8
```

- **Says:** Two-step probe: 1 then 1/8.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### factor_one_refuted — `theorem` @ :352

```lean
theorem factor_one_refuted : ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ 1-(1/2 : ℝ)
```

- **Says:** The weaker factor-1 bound is false.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### increase_only_abs_refuted — `theorem` @ :356

```lean
theorem increase_only_abs_refuted :
    ¬ |Rval (1/2) 1 1 - Rval (1/2) 1 0| ≤ (1-(1/2 : ℝ))*(1-Rval (1/2) 1 0)
```

- **Says:** The increase-only absolute envelope is false.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### negative_alpha_upper_refuted — `theorem` @ :361

```lean
theorem negative_alpha_upper_refuted :
    ¬ Rval (-1) 1 1 ≤ (-1 : ℝ)*Rval (-1) 1 0 + (1-(-1 : ℝ))
```

- **Says:** The upper envelope fails for α = −1 (premises are load-bearing).
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### alpha_gt_one_upper_refuted — `theorem` @ :367

```lean
theorem alpha_gt_one_upper_refuted :
    ¬ Rval 2 0 1 ≤ (2 : ℝ)*Rval 2 0 0 + (1-(2 : ℝ))
```

- **Says:** The upper envelope fails for α = 2.
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### nonunit_initial_refuted — `theorem` @ :373

```lean
theorem nonunit_initial_refuted :
    ¬ |Rval (1/2) 3 1 - Rval (1/2) 3 0| ≤ 2*(1-(1/2 : ℝ))
```

- **Says:** With non-unit C0 the 2(1−α) allowance is false.
- **Does NOT say:** —
- Not wiring-blind: pins the unit-disk premise.
- **Ledger:** NONE · **Proposal:** NONE

### two_step_one_allowance_refuted — `theorem` @ :379

```lean
theorem two_step_one_allowance_refuted :
    ¬ |Rval (3/4) 1 2 - Rval (3/4) 1 0| ≤ 2*(1-(3/4 : ℝ))
```

- **Says:** One 2(1−α) allowance does not cover two steps.
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_diagonal_zero — `theorem` @ :385

```lean
theorem probe_diagonal_zero :
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 0 0 0 = 0 ∧
    rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 0
```

> docstring: /-- Diagonal probe: the diagonal of `R` is `0` at every read, also when `C0` has diagonal `1`. -/

- **Says:** The diagonal reads 0 even when C0 has diagonal 1.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### diagonal_one_refuted — `theorem` @ :391

```lean
theorem diagonal_one_refuted :
    ¬ rTrace (1/2) (valueC 1) 1 valueX valueU valueOmega Real.pi 1 1 1 = 1
```

- **Says:** A diagonal of 1 is refuted.
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### half_increase_upper_refuted — `theorem` @ :396

```lean
theorem half_increase_upper_refuted :
    ¬ Rval (1/2) 0 1 ≤ (1/2 : ℝ)*Rval (1/2) 0 0 + (1-(1/2 : ℝ))/2
```

- **Says:** A halved upper envelope is refuted.
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### valueCA — `def` @ :406

```lean
def valueCA (i j : Fin 2) : ℂ
```

> docstring: /-! (N2) Asymmetric-state probe. `C0 0 1 = 1` and every other entry `0`, so `‖C0 0 1‖ = 1` and
`‖C0 1 0‖ = 0`. With `α = 1/2` and input `-1`: `R_0 = (1 + 0)/2 = 1/2`, and
`C_1 0 1 = 1/2 - 1/2 = 0`, `C_1 1 0 = -1/2`, so `R_1 = (0 + 1/2)/2 = 1/4`. A one-sided `R`
(`‖C 0 1‖` only) would read `1` and `0`. -/

- **Says:** Asymmetric probe state: C0 0 1 = 1, others 0.
- **Does NOT say:** —
- Definitional probe data.
- **Ledger:** NONE · **Proposal:** NONE

### RvalA — `def` @ :409

```lean
def RvalA (alpha : ℝ) (n : ℕ) : ℝ
```

> docstring: /-- Probe shorthand only, not a new coherence/state model. -/

- **Says:** Probe shorthand on the asymmetric state.
- **Does NOT say:** —
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### probe_asym_state — `theorem` @ :412

```lean
theorem probe_asym_state : RvalA (1/2) 0 = 1/2 ∧ RvalA (1/2) 1 = 1/4
```

- **Says:** Asymmetric-state probe: R = 1/2 then 1/4; the docstring records a one-sided R would read 1 then 0 (N2).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the symmetrisation against one-sided variants.
- **Ledger:** NONE · **Proposal:** NONE

### alphaE — `def` @ :421

```lean
def alphaE : ℝ
```

> docstring: /-! The engine `α` as an exact real: `α = exp (-dt / T_window)` with `dt = 1/100`,
`T_window = 25 / mean ω` and `mean ω = 857/600` (`FROZEN_DT`, `FROZEN_T_WINDOW`,
`FROZEN_MEAN_OMEGA` of `aief_experiment_engine_v1.py`; `FROZEN_ALPHA = 0.9994288298464774` in
float64). `2 (1 - α) = 0.00114234…`. Exact reals; the engine's float64 `α` is not this real. -/

- **Says:** The engine α as an EXACT real: exp(−(1/100)/(25/(857/600))) — dt = 1/100, T_window = 25/(mean ω), mean ω = 857/600 (docstring maps to FROZEN_DT/T_WINDOW/MEAN_OMEGA).
- **Does NOT say:** Does not say the engine's float64 FROZEN_ALPHA equals this real (docstring: 'the engine's float64 α is not this real').
- Not wiring-blind: pins the exact constants (not the rounded 17.5).
- **Ledger:** NONE · **Proposal:** NONE

### alphaE_exact — `theorem` @ :424

```lean
theorem alphaE_exact : alphaE = Real.exp (-(857/1500000))
```

> docstring: /-- Exact pin of the engine `α`: any other mean `ω` numerator (`856`, `858`, …) breaks it. -/

- **Says:** Exact pin: alphaE = exp(−857/1500000) — docstring: any other mean-ω numerator (856, 858, …) breaks it.
- **Does NOT say:** Nothing about float64 equality.
- Not wiring-blind: the pin is the falsifier's arithmetic limb.
- **Ledger:** NONE · **Proposal:** NOTE ONLY — the anchor for any ledger row citing the EMA rate α (AUD-SLOWPOLE, S14 mention alpha_EMA); seats' call.

### alphaE_range — `theorem` @ :428 · **private**

```lean
private theorem alphaE_range : 1/2 ≤ alphaE ∧ alphaE < 1
```

- **Says:** [private] 1/2 ≤ alphaE < 1.
- **Does NOT say:** —
- Not wiring-blind: support lemma.
- **Ledger:** NONE · **Proposal:** NONE

### engine_speed_limit_value — `theorem` @ :439

```lean
theorem engine_speed_limit_value :
    (114 : ℝ)/100000 < 2*(1-alphaE) ∧ 2*(1-alphaE) < 115/100000
```

> docstring: /-- Closed-number probe at the engine `α`: `0.00114 < 2 (1 - α) < 0.00115`. -/

- **Says:** Closed numbers at the engine α: 114/100000 < 2(1−alphaE) < 115/100000 (docstring: 0.00114 < 2(1−α) < 0.00115).
- **Does NOT say:** Nothing about float64.
- Not wiring-blind: unfolds alphaE directly so a mutated alphaE fails here.
- **Ledger:** NONE · **Proposal:** NONE

### engine_factor_two_attained — `theorem` @ :455

```lean
theorem engine_factor_two_attained :
    |Rval alphaE 1 1 - Rval alphaE 1 0| = 2*(1-alphaE)
```

> docstring: /-- At the engine `α` the factor 2 is attained: one step moves `R` by exactly `2 (1 - α)`. -/

- **Says:** At the engine α the factor 2 is attained in one step.
- **Does NOT say:** Nothing about the engine's trajectory.
- Not wiring-blind: value probe at alphaE.
- **Ledger:** NONE · **Proposal:** NONE

### engine_step_value — `theorem` @ :468

```lean
theorem engine_step_value :
    (114 : ℝ)/100000 < |Rval alphaE 1 1 - Rval alphaE 1 0| ∧
      |Rval alphaE 1 1 - Rval alphaE 1 0| < 115/100000
```

> docstring: /-- The per-step movement of `R` at the engine `α` is `0.00114…`, not `0.5`. -/

- **Says:** The per-step movement of R at the engine α is 0.00114…, not 0.5.
- **Does NOT say:** Nothing about the engine's float64 behaviour.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### engine_factor_one_refuted — `theorem` @ :474

```lean
theorem engine_factor_one_refuted :
    ¬ |Rval alphaE 1 1 - Rval alphaE 1 0| ≤ 1-alphaE
```

- **Says:** At the engine α the factor-1 bound is refuted.
- **Does NOT say:** —
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### engine_pow_1213_gt_half — `theorem` @ :483

```lean
theorem engine_pow_1213_gt_half : (1:ℝ)/2 < alphaE ^ 1213
```

> docstring: /-- Closed number at the engine `α`: `α^1213 > 1/2`. With the next theorem it pins the mean `ω`
numerator `857` between `856` and `858`. Like `engine_speed_limit_value` it unfolds `alphaE`
itself (it does not go through `alphaE_exact`, so a mutated `alphaE` fails here directly). -/

- **Says:** Closed number: α^1213 > 1/2; with the next theorem it pins the mean-ω numerator 857 between 856 and 858; unfolds alphaE directly.
- **Does NOT say:** Not a statement about the engine's R trajectory (it bounds the envelope only).
- Not wiring-blind: arithmetic pin at alphaE.
- **Ledger:** NONE · **Proposal:** NONE

### engine_pow_1214_lt_half — `theorem` @ :497

```lean
theorem engine_pow_1214_lt_half : alphaE ^ 1214 < (1:ℝ)/2
```

> docstring: /-- Closed number at the engine `α`: `α^1214 < 1/2`. -/

- **Says:** Closed number: α^1214 < 1/2.
- **Does NOT say:** Same.
- Not wiring-blind: arithmetic pin.
- **Ledger:** NONE · **Proposal:** NONE

### engine_rise_half_not_before_1214 — `theorem` @ :513

```lean
theorem engine_rise_half_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 0) (n : ℕ) (hn : n ≤ 1213) :
    rTrace alphaE C0 d x0 u omega tau n i j < 1/2
```

> docstring: /-- From `R_0 = 0`, at the engine `α`, `R` is still below `1/2` after `1213` steps or fewer:
a rise needs at least `1214` steps to reach `1/2`. (More than the `876` steps that the per-step
bound alone gives for a change of size `1`.) -/

- **Says:** From R_0 = 0 at the engine α, R is still below 1/2 after ≤ 1213 steps (a rise to 1/2 needs ≥ 1214 steps); docstring notes this beats the 876-step per-step-bound estimate.
- **Does NOT say:** Docstring: 'the 1214 figures are proved for these start values and thresholds only'; nothing about the engine's float64 R.
- Wiring-blind along phase axes (envelope argument).
- **Ledger:** NONE · **Proposal:** NONE

### engine_fall_zero_not_before_1214 — `theorem` @ :526

```lean
theorem engine_fall_zero_not_before_1214 (C0 : V → V → ℂ) (d : ℕ)
    (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (i j : V)
    (hR0 : rTrace alphaE C0 d x0 u omega tau 0 i j = 1) (n : ℕ) (hn : n ≤ 1213) :
    0 < rTrace alphaE C0 d x0 u omega tau n i j
```

> docstring: /-- From `R_0 = 1`, at the engine `α`, `R` is still above `0` after `1213` steps or fewer. -/

- **Says:** From R_0 = 1, R stays above 0 through 1213 steps.
- **Does NOT say:** Same scoping.
- Wiring-blind along phase axes.
- **Ledger:** NONE · **Proposal:** NONE


---
**Module-level red-team note.** The file says it outright (N1): the bound family would still hold if the phase wiring were wrong — swap i/j, drop the offset, read the wrong slot, and `complex_step_bounds` and its corollaries are untouched. The wiring-sensitive content is confined to the value probes and to `alphaE`'s constants. Any ledger sentence citing "the speed limit" as evidence about the engine's phases is overreach.
