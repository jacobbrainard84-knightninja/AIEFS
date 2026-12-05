# INVENTORY — FrequencyLock (AIEFGate.FrequencyLock) — Arena_Integrator_02 wave 4 replication

**Module:** `lean/AIEFGateCore/AIEFGateCore/FrequencyLock.lean` @ `main 2c4a460` (blob `a930fa9ea9bafa7e973c4a025a21b14e6564a379`, verified; 354 lines)
**Names/lines/signatures:** `evidence_files/rep4_extraction_2c4a460_v2.json` (quotes byte-identical to the pin).
**Import (within package):** `AIEFGateCore.PhaseCoherence` (opens `AIEFGate.Phase`, `AIEFGate.PhaseCoherence`). **`variable {V : Type*}`** at :64.
**Counts under my rule:** `theorem` 21 · `lemma` 0 · `def` 3 · `private` 0 · `structure`/`abbrev`/`instance`/`example` 0.
**Assumed rather than derived — the file's own words:** "The hypothesis here is a **pairwise lock** of one pair `(i, j)`: from step `N` on, nodes `i` and `j` advance by the same increment (`hlock : ∀ n ≥ N, u n i = c n ∧ u n j = c n`)" and "The lock is ASSUMED, not derived from the closed-loop dynamics; nothing about `B`, float64, or the Python code. `AUD-RATELAW stays UNEXPLAINED`." Every `hlock` hypothesis below is **assumed**, and no inventory line may imply that any engine pair locks.
**Numbers in docstrings/names:** `k = 2427` and `from k = 1214` (module docstring): **(ii) arithmetic claimed in a docstring** — no theorem here proves them. `1214` is proved in `CoherenceMotion.engine_pow_1214_lt_half` (α^1214 < 1/2) and `2427` checks out as the first k with 1 − 2α^k > 1/2 at α = alphaE — **arithmetic by the Integrator, not a Lean check** (recomputed exactly; see MIRRORS M8). `T_window ≈ 17.503`, `α ≈ 0.999429`, "average about `1.43`" are prose approximations of `CoherenceMotion.alphaE`'s exact constants (857/600 = 1.4283…). Probe constants (`1`, `2`, `π`, `π/2`) are **proved by the named probes**. md5s and cycle numbers 3/5: bookkeeping. "Researcher 001's #41": bookkeeping (mutation lesson).
**Trailing `#print`/`#eval` lines (observation only, from my JSON):** **20** `#print axioms` lines at :335–:354 (after `end AIEFGate`). NOTE: `DIRECTION-04` (read pre-prediction, NOT BLIND) says "five trailing `#print axioms` lines" — my count is 20; reported in STATUS as an error in that text.
**I did not run Lean.** Build/axiom facts: NOT RUN.

---

### input_step_of_common_increment — `theorem` @ :70

```lean
theorem input_step_of_common_increment
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (n : ℕ) (i j : V) (hn : u n i = c n) (hd : d ≤ n) (hnd : u (n - d) j = c (n - d)) :
    coherenceInput d x0 u omega tau (n + 1) i j =
      coherenceInput d x0 u omega tau n i j * phasor (c n - c (n - d))
```

> docstring: /-- With a common increment at step `n` (node `i`) and at the delayed step (node `j`), the input
rotates by the difference of the two common increments. -/

- **Says:** If node i advances by c n at step n and node j by c (n−d) at the delayed step (d ≤ n), the pair input rotates by exactly phasor(c n − c (n−d)).
- **Does NOT say:** Does not say any engine pair satisfies the hypotheses; u stays free.
- Wiring-blind along the lock axis (any pair); its meaning still depends on inputPhasor's wiring.
- **Ledger:** NONE · **Proposal:** NONE

### coherenceInput_constant_of_periodicPairRate — `theorem` @ :81

```lean
theorem coherenceInput_constant_of_periodicPairRate
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℕ → ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c n ∧ u n j = c n)
    (hper : ∀ n, N + d ≤ n → c n = c (n - d))
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

> docstring: /-- A pair locked to a common rate that repeats with period `d` has a constant input from `N + d`
on. -/

- **Says:** Under the ASSUMED pair lock hlock (both nodes advance by a common rate c from step N on) with c periodic of period d from N+d, the pair input is constant from N + d on.
- **Does NOT say:** Does not prove any engine pair locks — the docstring states 'The lock is ASSUMED, not derived from the closed-loop dynamics'; nothing about B or the gate.
- Not wiring-blind in its timing: delay_start_refuted shows the N+d offset is load-bearing (N alone is false).
- **Ledger:** NONE · **Proposal:** NOTE ONLY — conditional half of RES-FREEZE-GATED's open item O1 ('closed-loop phase-locking with a margin is OPEN'); seats' call.

### coherenceInput_constant_of_pairLock — `theorem` @ :95

```lean
theorem coherenceInput_constant_of_pairLock
    (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ) (tau : ℝ) (c : ℝ)
    (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (n : ℕ) (hn : N + d ≤ n) :
    coherenceInput d x0 u omega tau n i j = coherenceInput d x0 u omega tau (N + d) i j
```

> docstring: /-- Constant pair lock (the simplest periodic rate): the input does not change from `N + d` on. -/

- **Says:** Constant pair lock is the simplest periodic case: the input is constant from N+d on.
- **Does NOT say:** Same assumption caveat; 'constant from N+d', not from N.
- The N+d offset is load-bearing (see delay_start_refuted).
- **Ledger:** NONE · **Proposal:** NONE

### coherenceTrace_error_of_pairLock — `theorem` @ :104

```lean
theorem coherenceTrace_error_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c) (k : ℕ) :
    coherenceTrace alpha C0 d x0 u omega tau (N + d + k) i j -
        coherenceInput d x0 u omega tau (N + d) i j =
      (alpha : ℂ) ^ k * (coherenceTrace alpha C0 d x0 u omega tau (N + d) i j -
        coherenceInput d x0 u omega tau (N + d) i j)
```

> docstring: /-- Exact geometric EMA error under a pair lock. -/

- **Says:** Under a constant pair lock the EMA error against the locked input decays exactly geometrically: C(N+d+k) i j − z = α^k·(C(N+d) i j − z).
- **Does NOT say:** Nothing about pairs without the assumed lock, about B, or about convergence of the full state; it is an identity for one pair's EMA recurrence.
- Wiring-blind given the lock (any locked pair).
- **Ledger:** NONE · **Proposal:** NONE

### coherenceTrace_norm_of_pairLock — `theorem` @ :130

```lean
theorem coherenceTrace_norm_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) (i j : V) (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ ‖coherenceTrace alpha C0 d x0 u omega tau (N + d + k) i j‖
```

> docstring: /-- Under a pair lock, `‖C (N+d+k) i j‖ ≥ 1 − 2 α^k`. -/

- **Says:** Under a lock, with 0 ≤ α ≤ 1 and ‖C0‖ ≤ 1: ‖C(N+d+k) i j‖ ≥ 1 − 2α^k.
- **Does NOT say:** Does not say the factor 2 is avoidable (pairLock_factor_two_refuted refutes 1−α^k) or that the bound is attained for k > 1; nothing about the engine.
- Wiring-blind given the lock; needs the unit-disk premise.
- **Ledger:** NONE · **Proposal:** NONE

### reported_of_pairLock — `theorem` @ :155

```lean
theorem reported_of_pairLock
    (alpha : ℝ) (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ) (omega : V → ℝ)
    (tau : ℝ) (c : ℝ) (N : ℕ) {i j : V} (hij : i ≠ j)
    (hlock : ∀ n, N ≤ n → u n i = c ∧ u n j = c)
    (ha0 : 0 ≤ alpha) (ha1 : alpha ≤ 1) (hC : ∀ i j, ‖C0 i j‖ ≤ 1) (k : ℕ) :
    1 - 2 * alpha ^ k ≤ reported (coherenceTrace alpha C0 d x0 u omega tau (N + d + k)) i j
```

> docstring: /-- Under a pair lock, the reported (symmetrised) coherence of that pair is at least `1 − 2 α^k`, so
for `α < 1` it tends to `1`. -/

- **Says:** The reported (symmetrised) coherence of the locked pair is ≥ 1 − 2α^k, hence tends to 1 for α < 1.
- **Does NOT say:** Does not say any engine pair locks (docstring: 'It does not prove that any pair of the engine locks, and it says nothing about cross-cluster pairs'); reported → 1 means a constant phase difference, not equal phases.
- Wiring-blind given the lock; needs i ≠ j.
- **Ledger:** NONE · **Proposal:** NOTE ONLY — the consequence half of RES-FREEZE-GATED O1; the assumption half is hlock. Seats' call.

### unitRate — `def` @ :170

```lean
def unitRate (_ : ℕ) (_ : Fin 2) : ℝ
```

> docstring: /-- The constant rate `1` (the probe rate; not `0`, the frozen case). -/

- **Says:** Probe rate: c n = 1 at every step and node (the non-frozen witness).
- **Does NOT say:** Not the engine's ω or u; nothing about the closed loop.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### probe_unitRate_nonzero — `theorem` @ :173

```lean
theorem probe_unitRate_nonzero : unitRate 0 0 ≠ 0
```

> docstring: /-- Value probe: the witness rate is not the frozen rate `0`. -/

- **Says:** Value probe: unitRate 0 0 ≠ 0 — the witness is not the frozen case.
- **Does NOT say:** Nothing about engine rates.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### pairLock_nonzero_rate — `theorem` @ :177

```lean
theorem pairLock_nonzero_rate (x0 : Fin 2 → ℝ) (omega : Fin 2 → ℝ) (tau : ℝ) :
    unitRate 0 0 ≠ 0 ∧ ∀ n, 3 ≤ n → ∀ i j : Fin 2,
      coherenceInput 3 x0 unitRate omega tau n i j =
        coherenceInput 3 x0 unitRate omega tau 3 i j
```

> docstring: /-- The hypothesis is not only the frozen case: at the rate `unitRate = 1 ≠ 0` (delay `3`) it holds
and the input is constant from step `3` on. -/

- **Says:** At the nonzero rate 1 (delay 3) the lock hypothesis holds and the input is constant from step 3.
- **Does NOT say:** Does not derive such a rate from the closed loop.
- Not wiring-blind: witness probe.
- **Ledger:** NONE · **Proposal:** NONE

### altU — `def` @ :186

```lean
def altU (n : ℕ) (_ : Fin 2) : ℝ
```

> docstring: /-- Both nodes identical, rate alternating `π, 0, π, …`. -/

- **Says:** Probe rate: π at even steps, 0 at odd, identical at both nodes.
- **Does NOT say:** Not an engine rate.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### common_rate_input_not_constant — `theorem` @ :191

```lean
theorem common_rate_input_not_constant (n : ℕ) (hn : 1 ≤ n) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (n + 1) 0 1 =
      - coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n 0 1
```

> docstring: /-- With delay `1`, a common but time-varying rate flips the input every step: "the pair moves
together" is not enough; a shared rate that does not repeat with period `d` (modulo `2π`) can
flip it. -/

- **Says:** With delay 1 and the shared alternating rate π,0,π,… the input flips sign every step: 'the pair moves together' is not enough without period d (mod 2π).
- **Does NOT say:** Does not say any engine pair moves together; the exact condition is c n ≡ c(n−d) mod 2π (docstring), not equality.
- Not wiring-blind: pins the period condition.
- **Ledger:** NONE · **Proposal:** NONE

### common_rate_input_ne_zero — `theorem` @ :205

```lean
theorem common_rate_input_ne_zero (n : ℕ) :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 n (0 : Fin 2) 1 ≠ 0
```

- **Says:** The flipping input above is never 0 (it has modulus 1).
- **Does NOT say:** Nothing about the engine.
- Follows input_norm; phrasing-independent.
- **Ledger:** NONE · **Proposal:** NONE

### periodic_rate_input_constant — `theorem` @ :214

```lean
theorem periodic_rate_input_constant (n : ℕ) (hn : 2 ≤ n) :
    coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 n 0 1 =
      coherenceInput 2 (fun _ => 0) altU (fun _ => 0) 0 2 0 1
```

> docstring: /-- The same non-constant rate `π, 0, π, …` with delay `2` (period `2`) keeps the input constant
from step `2` on: a constant rate is not required. -/

- **Says:** The same alternating rate with delay 2 (period 2) keeps the input constant from step 2: a constant rate is not required.
- **Does NOT say:** Does not weaken the need for the period condition.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_altU_not_constant — `theorem` @ :224

```lean
theorem probe_altU_not_constant : altU 0 0 ≠ altU 1 0
```

> docstring: /-- `altU` is not a constant rate. -/

- **Says:** Value probe: altU 0 0 ≠ altU 1 0.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind.
- **Ledger:** NONE · **Proposal:** NONE

### probe_altU_period_two — `theorem` @ :229

```lean
theorem probe_altU_period_two : altU 2 1 = altU 0 0 ∧ altU 3 1 = altU 1 0
```

> docstring: /-- `altU` has period `2` and is the same at both nodes (value probe for
`periodic_rate_input_constant` and `common_rate_input_not_constant`). -/

- **Says:** Value probe: altU has period 2 and is node-uniform.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind.
- **Ledger:** NONE · **Proposal:** NONE

### probe_unitRate_constant — `theorem` @ :233

```lean
theorem probe_unitRate_constant : unitRate 7 1 = unitRate 0 0
```

> docstring: /-- `unitRate` is the same at every step and node (value probe for `pairLock_nonzero_rate`). -/

- **Says:** Value probe: unitRate is the same at every step and node.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind.
- **Ledger:** NONE · **Proposal:** NONE

### probe_altU_values — `theorem` @ :238

```lean
theorem probe_altU_values : altU 0 0 = Real.pi ∧ altU 1 0 = 0
```

> docstring: /-- The values of `altU` at steps `0` and `1` (value probe, Researcher 001's #41 note 1:
without it an `altU` with `Real.pi / 2` in place of `Real.pi` passed every probe). -/

- **Says:** Value probe: altU 0 0 = π and altU 1 0 = 0 (docstring: without it an altU with π/2 in place of π passed every probe — Researcher 001's #41 note 1).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the exact probe values.
- **Ledger:** NONE · **Proposal:** NONE

### nonperiodic_rate_refuted — `theorem` @ :243

```lean
theorem nonperiodic_rate_refuted :
    coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 2 0 1 ≠
      coherenceInput 1 (fun _ => 0) altU (fun _ => 0) 0 (0 + 1) 0 1
```

> docstring: /-- Dropping the period condition is false: delay `1`, rate `π, 0, π, …`, the input at `2` is minus
the input at `1`, so it is not constant from `N + d = 1`. -/

- **Says:** Dropping the period condition is false: with delay 1 the input at step 2 is minus the input at step 1.
- **Does NOT say:** Does not refute a claim about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### probe_pairLock_one_step — `theorem` @ :254

```lean
theorem probe_pairLock_one_step :
    coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1 = 0 ∧
    reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1)) 0 1
      = 0
```

> docstring: /-- Lock probe: rate `π/2` on both nodes (`probeU`), delay `0`, `C0 = 1`, `α = 1/2`, so the locked
input is `z = −1` and `C 1 = 1/2 − 1/2 = 0`; the bound `1 − 2 (1/2)^1 = 0` is attained. -/

- **Says:** Lock probe (rate π/2 both nodes, D = 0, C0 = 1, α = 1/2): z = −1, C₁ = 0, so the bound 1 − 2(1/2)¹ = 0 is attained.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: value probe.
- **Ledger:** NONE · **Proposal:** NONE

### pairLock_factor_two_refuted — `theorem` @ :273

```lean
theorem pairLock_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      reported (coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1))
        0 1)
```

> docstring: /-- `1 − α^k` (factor `2` dropped) is false: at the lock probe it would claim `1/2 ≤ 0`. -/

- **Says:** The weakened bound 1 − α^k is false (it would claim 1/2 ≤ 0 at the probe).
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### pairLock_norm_factor_two_refuted — `theorem` @ :281

```lean
theorem pairLock_norm_factor_two_refuted :
    ¬ (1 - (1/2 : ℝ) ^ 1 ≤
      ‖coherenceTrace (1/2) probeC0 0 probeX probeU probeOmega Real.pi (0 + 0 + 1) 0 1‖)
```

> docstring: /-- Same, for the norm form. -/

- **Says:** Same refutation for the norm form.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: refutation probe.
- **Ledger:** NONE · **Proposal:** NONE

### splitU — `def` @ :288

```lean
def splitU (_ : ℕ) (i : Fin 2) : ℝ
```

> docstring: /-- Node `0` at rate `π`, node `1` at rate `0`. -/

- **Says:** Probe rate: π on node 0, 0 on node 1 (the nodes differ).
- **Does NOT say:** Not an engine rate.
- Definitional.
- **Ledger:** NONE · **Proposal:** NONE

### half_lock_refuted — `theorem` @ :291

```lean
theorem half_lock_refuted :
    coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 1 0 1 ≠
      coherenceInput 0 (fun _ => 0) splitU (fun _ => 0) 0 (0 + 0) 0 1
```

> docstring: /-- Locking node `i` alone is not enough: with `j` at another rate the input moves (delay `0`). -/

- **Says:** Locking node i alone is not enough: with j at another rate the input moves (delay 0 probe).
- **Does NOT say:** Does not say anything about engine pairs.
- Not wiring-blind: pins that the lock must be PAIRwise.
- **Ledger:** NONE · **Proposal:** NONE

### delay_start_refuted — `theorem` @ :311

```lean
theorem delay_start_refuted :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi (0 + 2) 0 1
```

> docstring: /-- Claiming the constant input already from `N` (not `N + d`) is false: delay `2`, rate `π/2`, the
input at `0` is `−1` but at `2` it is `1`. -/

- **Says:** Claiming the constant input already from N (instead of N+d) is false: delay 2 probe gives −1 at read time 0 and 1 at read time 2.
- **Does NOT say:** Nothing about the engine.
- Not wiring-blind: pins the N+d (delay-compensated) start.
- **Ledger:** NONE · **Proposal:** NONE


---
**Module-level red-team note.** The refutation probes (`delay_start_refuted`, `half_lock_refuted`, `nonperiodic_rate_refuted`, `pairLock_*_refuted`) show the statements would FAIL for the natural wrong variants (start at N instead of N+d; one-sided lock; no period condition; factor 1 instead of 2). The assumption gap is structural: everything downstream of `hlock` is conditional mathematics, and the engine's coupling/locking is outside this module.
