# PART A — INVENTORY: TrajectoryInvariants (DIRECTION-02)

Written 2026-12-05 (`date -u`). Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; module blob `a4f3bb6301f499337592346c111ddc9fd5cd952a`; sha256 of the pinned file text `26c5aa41d9076b00b9c3504990ce018c870ba57709861c7e241759f2ac2bde87`.
Every `Module:NNN` line number is generated from `evidence_files/d02_extraction_2c4a460.json` and checked by `evidence_files/d02_check_refs.py`. Verbatim quotations are raw slices of the pinned blob, whitespace-diffed by the extractor. Not a parser: binders/conclusion are comment-blanked verbatim slices split at the last top-level `:` (bracket heuristic); the signature block is the record.

## Counting rule
1. Pinned blob only. 2. Comments blanked in place before matching. 3. Declarations = line-start `theorem|lemma|def|abbrev|structure|instance|example` (optional `@[...]`/modifiers); `private` by modifier token. 4. Signature to first top-level `:=`/`where`, else next declaration. 5. Lines 1-based at the kind keyword.

## Counts (my extraction): 38 theorem / 0 lemma / 26 def / 2 abbrev / 0 structure / 0 instance / 0 example; private declarations 6 (wide_pre, wide_sym_zero, wide_sym_one, tight_pre, tight_sym_three, tight_gate_entry). Total declarations 66. Module total lines 494.

Imports: import AIEFGateCore.Capacity, import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

`#print axioms` lines: my count from the JSON is 32 (first at line 443, last at 494) — I did NOT run them; the lines are recorded in the extraction JSON `print_eval_lines`.

## Assumed, not derived (quoted)
- Header: "Port of cycle 014 of Researcher 040282 (handle only; `TrajectoryInvariants.lean`, supplied by the owner on 2026-11-10, md5 `c6914623bfcc3002cb1ab0a47e848698`; Auditor review `2026-11-10_audit_040282_c014.md`, verdict ADOPT AS SMALL BUILDING BLOCK; that note is not in this repository). Statements and proofs are kept as deposited apart from line wrapping, this header and the block \"Value probes for the mutation check\" (...), which is new and not part of the deposit." — provenance assumed; the source deposit and the auditor note are not in this repository and were not checked here.
- Header caveat: "in `pWide = ⟨1, 1, 2, 1, 2, 1, 0⟩` the update fully resets `B` to the gated drive, so `feedback_two_cycle`, `feedback_not_eventually_constant` and `feedback_threshold_switches` show only that a full-reset step can oscillate under a flipping drive. They are NOT statements about the AIEFS engine's parameters and must not be cited as such. `Counterfactual.*` are deliberately wrong operators used only to show each ingredient (clip, symmetrise, zero diagonal, gate) is needed."
- `feedbackStep` docstring: "Drive is allowed to read the old auxiliary state AND old B. New B is computed before the auxiliary update, which can use both old and new B (as the phase does). No restriction, invariant, symmetry or future-tail premise is imposed on F/U." — F and U are assumed arbitrary; the engine's specific drive (R at :778-780) and phase update (:833-839) are instances, not modelled.
- `phaseIncrement` docstring: "Source-shaped phase increment; this is not a definition of the whole phase loop."
- `Structural` is an exact-real predicate; the engine's tolerance-based check (`validate_B_matrix`, :387-397, atol = 1e-12 at :391-396) is not modelled.
- The probe block cites `research/lean_gate/lean_mutation_check.py` (definition mutants M74-M78): those scripts were NOT run by me (standing NOT-RUN rule).

## Docstring numbers (labelled) and my own recompute
- Header on `pWide`: "the update fully resets `B` to the gated drive" — **proved** (`wide_pre`: `preM pWide D B = D`, since γ·dt = 1). Arithmetic by the Integrator, not a Lean check: γ·dt = 1·1 = 1 ⇒ B + dt(D − γB) = B + (D − B) = D ✓.
- `probe_gate_scales_row` docstring: "scales the over-capacity row 3 to `cap · 3 / (3 + ε) = 3/4`" — **both** (proved by the probe; the closed number is in the statement). Arithmetic by the Integrator, not a Lean check: at pTight (cap = 1, ε = 1): 1·3/(3+1) = 3/4 ✓.
- `probe_aux_reads_old_and_new` docstring: "(`-1 + 10 · 0`; old-only gives `-11`, new-only gives `0`)" — **both** for the proved −1; the counterfactual values −11 and 0 are **arith**. Arithmetic by the Integrator, not a Lean check: dirtyB 0 0 = −1, new X 1 diagonal 0 ⇒ −1 + 10·0 = −1 ✓; old-only −1 + 10·(−1) = −11 ✓; new-only 0 + 10·0 = 0 ✓.
- `probe_aux_time_and_new_entry` docstring: "(`0 + 10 · 3/4 = 15/2`; the raw drive gives `30`, time `n + 1` gives `17/2`)" — **both** for 15/2; **arith** for 30 and 17/2. Arithmetic by the Integrator, not a Lean check: 10·(3/4) = 15/2 ✓; 10·3 = 30 ✓; 1 + 15/2 = 17/2 ✓.
- Witness tuples pWide/pTight/pQuarter are definitional (**proved** by rfl); all three have γ·dt = 1 (arith by the Integrator: 1·1 = 1), which is why the reset theorems apply to them and not to the engine's γ = 3/200, dt = 1/100 (γ·dt = 3/20000).

## Declarations

### abbrev `Weights` — line 46 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
abbrev Weights (V : Type*)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `abbrev Weights (V : Type*)`
- **Says:** Notation for a weight matrix: V → V → ℝ.
- **Does NOT say:** No structural property attaches to the abbreviation (use Structural for that).
- Ledger coverage (13-field claims.csv): none

### def `noClip` — line 53 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def noClip (p : Params) (D B : Weights V) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : Params); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- Docstring (verbatim): /-- Deliberately omit clipping; NOT the implementation used by trajectory. -/
- **Says:** Counterfactual.noClip — deliberately wrong operator omitting the clip: gateM of the symmetrised raw proposal (docstring: 'Deliberately omit clipping; NOT the implementation used by trajectory').
- **Does NOT say:** It is not claimed to model any engine code path; the engine clips at :795 before symmetrising.
- Ledger coverage (13-field claims.csv): none

### def `noSym` — line 57 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def noSym (p : Params) (D B : Weights V) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : Params); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- Docstring (verbatim): /-- Deliberately omit symmetrisation. -/
- **Says:** Counterfactual.noSym — deliberately wrong operator omitting symmetrisation (gateM of the clipped matrix).
- **Does NOT say:** Not an engine code path.
- Ledger coverage (13-field claims.csv): none

### def `noDiag` — line 61 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def noDiag (p : Params) (D B : Weights V) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : Params); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- Docstring (verbatim): /-- Deliberately retain the diagonal. -/
- **Says:** Counterfactual.noDiag — deliberately wrong operator retaining the diagonal.
- **Does NOT say:** Not an engine code path.
- Ledger coverage (13-field claims.csv): none

### def `noGate` — line 65 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def noGate (p : Params) (D B : Weights V) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : Params); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- Docstring (verbatim): /-- Deliberately bypass the capacity gate. -/
- **Says:** Counterfactual.noGate — deliberately wrong operator bypassing the capacity gate (bare symM).
- **Does NOT say:** Not an engine code path.
- Ledger coverage (13-field claims.csv): none

### def `weightUpdate` — line 71 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def weightUpdate (p : Params) (D B : Weights V) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : Params); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- Docstring (verbatim): /-- IMPLEMENTATION: real matrix operator from current main. -/
- **Says:** The weight step, aliased to MatrixForm.stepM (docstring: 'IMPLEMENTATION: real matrix operator from current main').
- **Does NOT say:** The alias does not establish that the engine's Python step realises stepM (that is the M10–M12 mirror question); 'current main' is a pointer, not a derivation.
- Ledger coverage (13-field claims.csv): none

### def `Structural` — line 73 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def Structural (B : Weights V) : Prop
```
- Binders (heuristic split, verbatim substrings): (B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Prop`
- **Says:** The structural predicate: non-negative ∧ symmetric ∧ zero diagonal.
- **Does NOT say:** Structural is not claimed identical to the engine's validate_B_matrix (engine :387-397), which is tolerance-based (atol = 1e-12) and also checks shape/finiteness; no tolerance exists here (exact reals).
- Ledger coverage (13-field claims.csv): none

### def `feedbackStep` — line 79 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def feedbackStep (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (n : ℕ)
    (state : S × Weights V) : S × Weights V
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (n : ℕ); (state : S × Weights V)
- Conclusion (heuristic split, verbatim substring): `S × Weights V`
- Docstring (verbatim): /-- Drive is allowed to read the old auxiliary state AND old B. New B is computed
before the auxiliary update, which can use both old and new B (as the phase does).
No restriction, invariant, symmetry or future-tail premise is imposed on F/U. -/
- **Says:** One feedback step of the trajectory model: Bnew := weightUpdate (p n) (F n aux B) B, then the auxiliary update U n aux B Bnew (docstring: 'Drive is allowed to read the old auxiliary state AND old B. New B is computed before the auxiliary update, which can use both old and new B (as the phase does). No restriction, invariant, symmetry or future-tail premise is imposed on F/U.').
- **Does NOT say:** The model does not define the engine's history buffer, coherence R or EMA; F and U are arbitrary, so the engine's specific drive and phase update enter only by instantiation; nothing here says the engine's phase reads the old B (the engine's coupling reads the new stored B at :833-835 after :823).
- Ledger coverage (13-field claims.csv): none

### def `trajectory` — line 85 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def trajectory (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V) :
    ℕ → S × Weights V
  | 0 => initial
  | n + 1 => feedbackStep p F U n (trajectory p F U initial n)
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V)
- Conclusion (heuristic split, verbatim substring): `ℕ → S × Weights V
  | 0 => initial
  | n + 1 => feedbackStep p F U n (trajectory p F U initial n)`
- **Says:** The trajectory by iteration of feedbackStep from an initial state.
- **Does NOT say:** No convergence, eventual-constancy or freezing claim attaches (see feedback_not_eventually_constant for a refutation of the last).
- Ledger coverage (13-field claims.csv): none

### def `weightsTrace` — line 91 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def weightsTrace (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V)
    (n : ℕ) : Weights V
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ)
- Conclusion (heuristic split, verbatim substring): `Weights V`
- **Says:** The weight component of the trajectory.
- **Does NOT say:** No claim about the auxiliary component.
- Ledger coverage (13-field claims.csv): none

### theorem `weightsTrace_succ` — line 95 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem weightsTrace_succ (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V) (n : ℕ) :
    weightsTrace p F U initial (n + 1) =
      weightUpdate (p n) (F n (trajectory p F U initial n).1 (weightsTrace p F U initial n))
        (weightsTrace p F U initial n)
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ)
- Conclusion (heuristic split, verbatim substring): `weightsTrace p F U initial (n + 1) =
      weightUpdate (p n) (F n (trajectory p F U initial n).1 (weightsTrace p F U initial n))
        (weightsTrace p F U initial n)`
- **Says:** Unfolding: the weights at n+1 are weightUpdate applied at step n to the drive F and the old weights (proved by rfl).
- **Does NOT say:** It does not constrain F or U.
- Ledger coverage (13-field claims.csv): none

### theorem `weightUpdate_structural` — line 103 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem weightUpdate_structural (p : Params) (hc : 0 ≤ p.cap) (he : 0 ≤ p.ε)
    (D B : Weights V) : Structural (weightUpdate p D B)
```
- Binders (heuristic split, verbatim substrings): (p : Params); (hc : 0 ≤ p.cap); (he : 0 ≤ p.ε); (D B : Weights V)
- Conclusion (heuristic split, verbatim substring): `Structural (weightUpdate p D B)`
- Docstring (verbatim): /-- Reuse one-step main facts; structural safety needs only cap,epsilon>=0.
No structural/feasibility/symmetry premise on D or B, no gamma/dt stability guard. -/
- **Says:** One-step structural safety: Structural (weightUpdate p D B) for 0 ≤ cap, 0 ≤ ε of that step — no premise on D or B (docstring: 'No structural/feasibility/symmetry premise on D or B, no gamma/dt stability guard').
- **Does NOT say:** Not claimed for negative cap or ε; not a capacity statement (see post_capacity).
- Ledger coverage (13-field claims.csv): none

### theorem `positive_time_structural` — line 115 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem positive_time_structural (p : ℕ → Params)
    (F : ℕ → S → Weights V → Weights V) (U : ℕ → S → Weights V → Weights V → S)
    (initial : S × Weights V) (n : ℕ) (hc : 0 ≤ (p n).cap) (he : 0 ≤ (p n).ε) :
    Structural (weightsTrace p F U initial (n + 1))
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ)
- Conclusion (heuristic split, verbatim substring): `Structural (weightsTrace p F U initial (n + 1))`
- Docstring (verbatim): /-- Every positive-time state is repaired by its most recent step. Only that
step's sign hypotheses are needed; no assumptions about earlier steps or B0. -/
- **Says:** Every positive-time state is repaired by its most recent step (needs only that step's cap, ε ≥ 0).
- **Does NOT say:** Time 0 is not covered (see all_times_structural and initial_time_refuted).
- Ledger coverage (13-field claims.csv): none

### theorem `all_times_structural` — line 123 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem all_times_structural (p : ℕ → Params)
    (F : ℕ → S → Weights V → Weights V) (U : ℕ → S → Weights V → Weights V → S)
    (initial : S × Weights V) (hc : ∀ n, 0 ≤ (p n).cap) (he : ∀ n, 0 ≤ (p n).ε)
    (hInit : Structural initial.2) : ∀ n, Structural (weightsTrace p F U initial n)
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (hInit : Structural initial.2)
- Conclusion (heuristic split, verbatim substring): `∀ n, Structural (weightsTrace p F U initial n)`
- Docstring (verbatim): /-- Including time zero correctly requires the initial structural invariant. -/
- **Says:** All-times structural safety given cap, ε ≥ 0 at every step and a structural initial state.
- **Does NOT say:** The initial-structure hypothesis is needed (initial_time_refuted refutes the arbitrary-initial version at time 0).
- Ledger coverage (13-field claims.csv): none (wiring: initial_time_refuted pins hInit)

### theorem `post_capacity` — line 134 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem post_capacity (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V)
    (n : ℕ) (hp : EngineGate (p n)) (i : V) :
    Capacity.rowS (weightsTrace p F U initial (n + 1)) i ≤ (p n).cap
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ); (i : V)
- Conclusion (heuristic split, verbatim substring): `Capacity.rowS (weightsTrace p F U initial (n + 1)) i ≤ (p n).cap`
- Docstring (verbatim): /-- Capacity is tied to the parameters USED in this transition, not p_(n+1).
No initial feasibility and no restriction on the state-dependent drive. -/
- **Says:** Post-step capacity: rowS of the weights at n+1 is ≤ the cap of the parameters USED in step n (docstring: 'Capacity is tied to the parameters USED in this transition, not p_(n+1)'). No initial feasibility; drive unrestricted.
- **Does NOT say:** Not claimed for a future step's cap (capacity_clock_refuted refutes that) and not without EngineGate of the step (broken_link_refuted).
- Ledger coverage (13-field claims.csv): overlap: RES-FREEZE-GATED (its freezing claim uses row-sum ≤ c conditions; different fact)

### theorem `fixed_parameter_capacity` — line 141 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem fixed_parameter_capacity (p : Params) (hp : EngineGate p)
    (F : ℕ → S → Weights V → Weights V) (U : ℕ → S → Weights V → Weights V → S)
    (initial : S × Weights V) (n : ℕ) (i : V) :
    Capacity.rowS (weightsTrace (fun _ => p) F U initial (n + 1)) i ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): (p : Params); (hp : EngineGate p); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ); (i : V)
- Conclusion (heuristic split, verbatim substring): `Capacity.rowS (weightsTrace (fun _ => p) F U initial (n + 1)) i ≤ p.cap`
- **Says:** Fixed-parameter version of post_capacity.
- **Does NOT say:** As above.
- Ledger coverage (13-field claims.csv): none

### theorem `entry_envelope` — line 149 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem entry_envelope (B : Weights V) (c : ℝ) (hn : ∀ i j, 0 ≤ B i j)
    (hr : ∀ i, Capacity.rowS B i ≤ c) (i j : V) : 0 ≤ B i j ∧ B i j ≤ c
```
- Binders (heuristic split, verbatim substrings): (B : Weights V); (c : ℝ); (hn : ∀ i j, 0 ≤ B i j); (hr : ∀ i, Capacity.rowS B i ≤ c); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ B i j ∧ B i j ≤ c`
- Docstring (verbatim): /-- A row envelope controls each nonnegative edge, not just a matrix norm. -/
- **Says:** A row envelope bounds each nonnegative entry: 0 ≤ B i j ≤ c.
- **Does NOT say:** Not claimed for signed B.
- Ledger coverage (13-field claims.csv): none

### theorem `post_entry_envelope` — line 155 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem post_entry_envelope (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V)
    (n : ℕ) (hp : EngineGate (p n)) (i j : V) :
    0 ≤ weightsTrace p F U initial (n + 1) i j ∧
      weightsTrace p F U initial (n + 1) i j ≤ (p n).cap
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ weightsTrace p F U initial (n + 1) i j ∧
      weightsTrace p F U initial (n + 1) i j ≤ (p n).cap`
- **Says:** Post-step entry envelope under EngineGate of the step.
- **Does NOT say:** As post_capacity.
- Ledger coverage (13-field claims.csv): none

### def `sineCoupling` — line 165 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def sineCoupling (B : Weights V) (theta delayed : V → ℝ) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in
/-- No phase-locking or small-angle assumption is needed for this envelope. -/
```
- Binders (heuristic split, verbatim substrings): (B : Weights V); (theta delayed : V → ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in`
- Docstring (verbatim): /-- The actual delayed-minus-current sine convention, with NEW weights. -/
- **Says:** The coupling sum: sineCoupling B theta delayed i = Σ_j B i j · sin(delayed j − theta i) (docstring: 'The actual delayed-minus-current sine convention, with NEW weights.'). Sign convention: sin(delayed_j − θ_i), matching the engine's `state.B * np.sin(delayed[None, :] - state.theta[:, None])` at :833-835.
- **Does NOT say:** theta and delayed are free vectors: the delay mechanism (the engine's history buffer, :831 delayed = history[0]) is not defined here; no dynamics for theta; the def contains no (mod 2π) wrap — the engine wraps theta at :836-839, and sin is 2π-periodic so equal unwrapped arguments give equal sums; B's projection is not inside the def (the theorems instantiate B with the post-step, hence post-projection, weights).
- Ledger coverage (13-field claims.csv): none

### theorem `sineCoupling_bound` — line 170 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem sineCoupling_bound (B : Weights V) (c : ℝ) (theta delayed : V → ℝ)
    (hn : ∀ i j, 0 ≤ B i j) (hr : ∀ i, Capacity.rowS B i ≤ c) (i : V) :
    |sineCoupling B theta delayed i| ≤ c
```
- Binders (heuristic split, verbatim substrings): (B : Weights V); (c : ℝ); (theta delayed : V → ℝ); (hn : ∀ i j, 0 ≤ B i j); (hr : ∀ i, Capacity.rowS B i ≤ c); (i : V)
- Conclusion (heuristic split, verbatim substring): `|sineCoupling B theta delayed i| ≤ c`
- Docstring (verbatim): /-- No phase-locking or small-angle assumption is needed for this envelope. -/
- **Says:** |sineCoupling B theta delayed i| ≤ c for nonnegative B with rows ≤ c — no phase-locking or small-angle assumption (docstring says so).
- **Does NOT say:** Not claimed for signed B or rows above c; not a statement about the engine's coupling values.
- Ledger coverage (13-field claims.csv): none

### theorem `post_sineCoupling_bound` — line 186 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem post_sineCoupling_bound (p : ℕ → Params)
    (F : ℕ → S → Weights V → Weights V) (U : ℕ → S → Weights V → Weights V → S)
    (initial : S × Weights V) (n : ℕ) (hp : EngineGate (p n))
    (theta delayed : V → ℝ) (i : V) :
    |sineCoupling (weightsTrace p F U initial (n + 1)) theta delayed i| ≤ (p n).cap
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (n : ℕ); (theta delayed : V → ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `|sineCoupling (weightsTrace p F U initial (n + 1)) theta delayed i| ≤ (p n).cap`
- **Says:** Post-step bound: the coupling at the post-step weights is bounded by that step's cap (EngineGate of the step).
- **Does NOT say:** As above.
- Ledger coverage (13-field claims.csv): none

### def `phaseIncrement` — line 196 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def phaseIncrement (p : ℕ → Params) (F : ℕ → S → Weights V → Weights V)
    (U : ℕ → S → Weights V → Weights V → S) (initial : S × Weights V)
    (omega theta delayed : V → ℝ) (n : ℕ) (i : V) : ℝ
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (omega theta delayed : V → ℝ); (n : ℕ); (i : V)
- Conclusion (heuristic split, verbatim substring): `ℝ`
- Docstring (verbatim): /-- Source-shaped phase increment; this is not a definition of the whole phase loop. -/
- **Says:** The increment shape: phaseIncrement ... n i = (p n).dt * (omega i + sineCoupling (weightsTrace ... (n+1)) theta delayed i) — dt·(ω_i + coupling_i) with NEW weights (docstring: 'Source-shaped phase increment; this is not a definition of the whole phase loop.').
- **Does NOT say:** The whole phase loop is not defined here: the engine's θ update is θ ← θ + dt·(ω + coupling) then wrapped (mod 2π) at :836-839; the wrap is not modelled and nothing here claims the engine's float64 update equals this expression; omega is a free vector (the engine's frozen ω array is not derived here).
- Ledger coverage (13-field claims.csv): none

### theorem `post_phaseIncrement_bound` — line 201 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem post_phaseIncrement_bound (p : ℕ → Params)
    (F : ℕ → S → Weights V → Weights V) (U : ℕ → S → Weights V → Weights V → S)
    (initial : S × Weights V) (omega theta delayed : V → ℝ)
    (n : ℕ) (hp : EngineGate (p n)) (i : V) :
    |phaseIncrement p F U initial omega theta delayed n i| ≤
      |(p n).dt| * (|omega i| + (p n).cap)
```
- Binders (heuristic split, verbatim substrings): (p : ℕ → Params); (F : ℕ → S → Weights V → Weights V); (U : ℕ → S → Weights V → Weights V → S); (initial : S × Weights V); (omega theta delayed : V → ℝ); (n : ℕ); (i : V)
- Conclusion (heuristic split, verbatim substring): `|phaseIncrement p F U initial omega theta delayed n i| ≤
      |(p n).dt| * (|omega i| + (p n).cap)`
- **Says:** |phaseIncrement| ≤ |dt|·(|ω_i| + cap) under EngineGate of the step.
- **Does NOT say:** Not claimed without the gate/capacity side.
- Ledger coverage (13-field claims.csv): none

### def `pWide` — line 215 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def pWide : Params := ⟨1, 1, 2, 1, 2, 1, 0⟩
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Params := ⟨1, 1, 2, 1, 2, 1, 0⟩`
- Docstring (verbatim): /-- Exact-real non-production witnesses; all have EngineGate except pB below. -/
- **Says:** Witness parameters ⟨1, 1, 2, 1, 2, 1, 0⟩ (dt = 1, γ = 1, cap = 2, ε = 1, gapA = 2, gapQ = 1, gapDelta = 0) — γ·dt = 1, so the update fully resets B to the gated drive (header caveat quoted above).
- **Does NOT say:** Not engine parameters; the header states they 'are NOT statements about the AIEFS engine's parameters and must not be cited as such'.
- Ledger coverage (13-field claims.csv): none

### def `pTight` — line 216 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def pTight : Params := ⟨1, 1, 1, 1, 1, 1, 0⟩
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Params := ⟨1, 1, 1, 1, 1, 1, 0⟩`
- **Says:** Witness parameters ⟨1, 1, 1, 1, 1, 1, 0⟩.
- **Does NOT say:** Not engine parameters.
- Ledger coverage (13-field claims.csv): none

### def `pQuarter` — line 217 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def pQuarter : Params := ⟨1, 1, 1/4, 1, 1/4, 1, 0⟩
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Params := ⟨1, 1, 1/4, 1, 1/4, 1, 0⟩`
- **Says:** Witness parameters ⟨1, 1, 1/4, 1, 1/4, 1, 0⟩.
- **Does NOT say:** Not engine parameters.
- Ledger coverage (13-field claims.csv): none

### theorem `pWide_engine` — line 219 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem pWide_engine : EngineGate pWide := by constructor <;> norm_num [pWide]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `EngineGate pWide := by constructor <;> norm_num [pWide]`
- **Says:** EngineGate pWide (norm_num).
- **Does NOT say:** By computation only.
- Ledger coverage (13-field claims.csv): none

### theorem `pTight_engine` — line 220 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem pTight_engine : EngineGate pTight := by constructor <;> norm_num [pTight]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `EngineGate pTight := by constructor <;> norm_num [pTight]`
- **Says:** EngineGate pTight.
- **Does NOT say:** By computation only.
- Ledger coverage (13-field claims.csv): none

### theorem `pQuarter_engine` — line 221 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem pQuarter_engine : EngineGate pQuarter := by constructor <;> norm_num [pQuarter]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `EngineGate pQuarter := by constructor <;> norm_num [pQuarter]`
- **Says:** EngineGate pQuarter.
- **Does NOT say:** By computation only.
- Ledger coverage (13-field claims.csv): none

### abbrev `X` — line 223 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
abbrev X := Capacity.Xo
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `abbrev X := Capacity.Xo`
- **Says:** Abbreviation for Capacity.Xo.
- **Does NOT say:** As Xo.
- Ledger coverage (13-field claims.csv): none

### def `zeroB` — line 225 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def zeroB : Weights (Fin 2) := fun _ _ => 0
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := fun _ _ => 0`
- **Says:** All-zero two-node weight matrix.
- **Does NOT say:** Not an engine state.
- Ledger coverage (13-field claims.csv): none

### def `onesB` — line 226 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def onesB : Weights (Fin 2) := fun _ _ => 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := fun _ _ => 1`
- **Says:** All-ones two-node weight matrix (not Structural: diagonal is 1).
- **Does NOT say:** Not an engine state.
- Ledger coverage (13-field claims.csv): none

### def `dirtyB` — line 227 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def dirtyB : Weights (Fin 2) := fun i j => if i = j then -1 else 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := fun i j => if i = j then -1 else 1`
- **Says:** Signed two-node matrix with −1 diagonal and 1 off-diagonal (deliberately not Structural).
- **Does NOT say:** Not an engine state (the engine keeps B non-negative with zero diagonal).
- Ledger coverage (13-field claims.csv): none

### def `asymDrive` — line 229 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def asymDrive : Weights (Fin 2) := fun i j => if i = 0 ∧ j = 1 then 2 else 0
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := fun i j => if i = 0 ∧ j = 1 then 2 else 0`
- **Says:** Asymmetric two-node drive matrix.
- **Does NOT say:** Not an engine drive.
- Ledger coverage (13-field claims.csv): none

### theorem `dirty_not_structural` — line 231 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem dirty_not_structural : ¬ Structural dirtyB := by
  intro h
  have hd
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ Structural dirtyB := by
  intro h
  have hd`
- **Says:** dirtyB is not Structural.
- **Does NOT say:** By computation.
- Ledger coverage (13-field claims.csv): none

### theorem `wide_pre` — line 237 (from JSON)
- Modifiers: ['private']; end rule: next-decl; quote verified: True (comment-blanked).
```lean
private theorem wide_pre (D B : Weights (Fin 2)) : preM pWide D B = D := by
  funext i j
  dsimp [preM, pWide]
  ring
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `preM pWide D B = D := by
  funext i j
  dsimp [preM, pWide]
  ring`
- Docstring (verbatim): /-- Main's gamma*dt=1 reset ignores the old B, not a hypothesis of the general proof. -/
- **Says:** PRIVATE. preM pWide D B = D — at γ·dt = 1 the proposal ignores the old B (docstring of the witness block: 'Main's gamma*dt=1 reset ignores the old B, not a hypothesis of the general proof').
- **Does NOT say:** Not a statement about the engine's parameters (γ·dt = 3/200·1/100 ≠ 1 there).
- Ledger coverage (13-field claims.csv): none

### theorem `wide_sym_zero` — line 242 (from JSON)
- Modifiers: ['private']; end rule: next-decl; quote verified: True (comment-blanked).
```lean
private theorem wide_sym_zero (B : Weights (Fin 2)) : symM pWide (X 0) B = X 0 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, wide_pre, Capacity.Xo]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `symM pWide (X 0) B = X 0 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, wide_pre, Capacity.Xo]`
- **Says:** PRIVATE. symM pWide (X 0) B = X 0.
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `wide_sym_one` — line 246 (from JSON)
- Modifiers: ['private']; end rule: next-decl; quote verified: True (comment-blanked).
```lean
private theorem wide_sym_one (B : Weights (Fin 2)) : symM pWide (X 1) B = X 1 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, wide_pre, Capacity.Xo]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `symM pWide (X 1) B = X 1 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, wide_pre, Capacity.Xo]`
- **Says:** PRIVATE. symM pWide (X 1) B = X 1.
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `wide_resets_zero` — line 250 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem wide_resets_zero (B : Weights (Fin 2)) : weightUpdate pWide (X 0) B = X 0 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, wide_sym_zero]
  exact Capacity.gateM_fixes_feasible pWide pWide_engine _
    (by intro i; rw [Capacity.rowS_Xo]; norm_num [pWide])
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `weightUpdate pWide (X 0) B = X 0 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, wide_sym_zero]
  exact Capacity.gateM_fixes_feasible pWide pWide_engine _
    (by intro i; rw [Capacity.rowS_Xo]; norm_num [pWide])`
- **Says:** weightUpdate pWide (X 0) B = X 0 for every B (full reset).
- **Does NOT say:** Witness-only; not engine dynamics.
- Ledger coverage (13-field claims.csv): none

### theorem `wide_resets_one` — line 256 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem wide_resets_one (B : Weights (Fin 2)) : weightUpdate pWide (X 1) B = X 1 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, wide_sym_one]
  exact Capacity.gateM_fixes_feasible pWide pWide_engine _
    (by intro i; rw [Capacity.rowS_Xo]; norm_num [pWide])
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `weightUpdate pWide (X 1) B = X 1 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, wide_sym_one]
  exact Capacity.gateM_fixes_feasible pWide pWide_engine _
    (by intro i; rw [Capacity.rowS_Xo]; norm_num [pWide])`
- **Says:** weightUpdate pWide (X 1) B = X 1 for every B.
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `dirty_start_repaired` — line 262 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem dirty_start_repaired : weightUpdate pWide (X 1) dirtyB = X 1 := wide_resets_one dirtyB

open Classical in
/-- Genuine B-feedback: the drive flips when the previous edge is positive. -/
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `weightUpdate pWide (X 1) dirtyB = X 1 := wide_resets_one dirtyB

open Classical in`
- **Says:** One step repairs dirtyB (weightUpdate pWide (X 1) dirtyB = X 1).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### def `flipDrive` — line 266 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def flipDrive (_ : ℕ) (_ : Unit) (B : Weights (Fin 2)) : Weights (Fin 2) :=
  X (if B 0 1 ≤ 0 then 1 else 0)
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : Unit)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) :=
  X (if B 0 1 ≤ 0 then 1 else 0)`
- Docstring (verbatim): /-- Genuine B-feedback: the drive flips when the previous edge is positive. -/
- **Says:** B-feedback drive: flips the drive value when the previous edge weight is positive (reads the old B).
- **Does NOT say:** Not the engine's drive (which is formed from R at :778-780 before the B-step at :790).
- Ledger coverage (13-field claims.csv): none

### def `keepAux` — line 269 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def keepAux (_ : ℕ) (_ : Unit) (_ _ : Weights (Fin 2)) : Unit := ()
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : Unit)
- Conclusion (heuristic split, verbatim substring): `Unit := ()`
- **Says:** Trivial auxiliary update.
- **Does NOT say:** Not the engine's phase update.
- Ledger coverage (13-field claims.csv): none

### theorem `feedback_three_steps` — line 271 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem feedback_three_steps :
    weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 1 = X 1 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 2 = X 0 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 3 = X 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 1 = X 1 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 2 = X 0 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((), zeroB) 3 = X 1`
- **Says:** Explicit three-step computation of the flipDrive/pWide/zeroB trajectory (X 1, X 0, X 1).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `feedback_two_cycle` — line 292 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem feedback_two_cycle : ∀ k,
    weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (2*k) = X 0 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (2*k+1) = X 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `∀ k,
    weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (2*k) = X 0 ∧
    weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (2*k+1) = X 1`
- Docstring (verbatim): /-- A complete two-cycle under valid parameters and genuinely state-dependent
bounded drive. Safety is not an eventual-freezing theorem. -/
- **Says:** A complete two-cycle under valid parameters and genuinely state-dependent bounded drive (docstring: 'Safety is not an eventual-freezing theorem').
- **Does NOT say:** It does not claim the engine's trajectory oscillates; the header caveat says the pWide witnesses 'show only that a full-reset step can oscillate under a flipping drive'.
- Ledger coverage (13-field claims.csv): none (wiring: pins that structural/capacity safety is not a freezing theorem)

### theorem `feedback_not_eventually_constant` — line 317 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem feedback_not_eventually_constant :
    ¬ ∃ N c, ∀ n, N ≤ n →
      weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) n 0 1 = c
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ ∃ N c, ∀ n, N ≤ n →
      weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) n 0 1 = c`
- **Says:** Refutes eventual constancy of the witness trajectory.
- **Does NOT say:** Not a statement about the engine's trajectory.
- Ledger coverage (13-field claims.csv): none

### theorem `feedback_threshold_switches` — line 330 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem feedback_threshold_switches (bc : ℝ) (hb0 : 0 ≤ bc) (hb1 : bc < 1) (N : ℕ) :
    ∃ n, N ≤ n ∧
      ¬ weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) n 0 1 > bc ∧
      weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (n + 1) 0 1 > bc
```
- Binders (heuristic split, verbatim substrings): (bc : ℝ); (hb0 : 0 ≤ bc); (hb1 : bc < 1); (N : ℕ)
- Conclusion (heuristic split, verbatim substring): `∃ n, N ≤ n ∧
      ¬ weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) n 0 1 > bc ∧
      weightsTrace (fun _ => pWide) flipDrive keepAux ((),zeroB) (n + 1) 0 1 > bc`
- Docstring (verbatim): /-- Even threshold support switches arbitrarily late in the general feedback
class. This is not a counterexample to the uninstantiated phase/EMA system. -/
- **Says:** Threshold support switches arbitrarily late in the general feedback class (docstring: 'This is not a counterexample to the uninstantiated phase/EMA system').
- **Does NOT say:** Not a statement about the engine's system.
- Ledger coverage (13-field claims.csv): none

### theorem `noClip_negative` — line 341 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem noClip_negative : Counterfactual.noClip pWide (X (-1)) zeroB 0 1 = -1 := by
  norm_num [Counterfactual.noClip, Capacity.gateM, Capacity.GateOnX, Capacity.rowS,
    preM, pWide, zeroB, Capacity.Xo, Fin.sum_univ_two, Fin.exists_fin_two]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Counterfactual.noClip pWide (X (-1)) zeroB 0 1 = -1 := by
  norm_num [Counterfactual.noClip, Capacity.gateM, Capacity.GateOnX, Capacity.rowS,
    preM, pWide, zeroB, Capacity.Xo, Fin.sum_univ_two, Fin.exists_fin_two]`
- Docstring (verbatim): /-- Exact bad-component values, independent of a failed kept proof. -/
- **Says:** Exact bad-component value without clipping: −1 at (0,1).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `noSym_asymmetric` — line 345 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem noSym_asymmetric :
    Counterfactual.noSym pWide asymDrive zeroB 0 1 = 2 ∧
    Counterfactual.noSym pWide asymDrive zeroB 1 0 = 0
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Counterfactual.noSym pWide asymDrive zeroB 0 1 = 2 ∧
    Counterfactual.noSym pWide asymDrive zeroB 1 0 = 0`
- **Says:** Without symmetrisation the output is asymmetric (2 at (0,1), 0 at (1,0)).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `noDiag_nonzero` — line 351 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
theorem noDiag_nonzero : Counterfactual.noDiag pWide onesB zeroB 0 0 = 1 := by
  norm_num [Counterfactual.noDiag, Capacity.gateM, Capacity.GateOnX, Capacity.rowS,
    clipM, preM, pWide, zeroB, onesB, Fin.sum_univ_two, Fin.exists_fin_two]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Counterfactual.noDiag pWide onesB zeroB 0 0 = 1 := by
  norm_num [Counterfactual.noDiag, Capacity.gateM, Capacity.GateOnX, Capacity.rowS,
    clipM, preM, pWide, zeroB, onesB, Fin.sum_univ_two, Fin.exists_fin_two]`
- **Says:** Without the diagonal overwrite the diagonal is nonzero (1).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `noGate_over_capacity` — line 355 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem noGate_over_capacity :
    Capacity.rowS (Counterfactual.noGate pTight (X 3) zeroB) 0 = 3
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Capacity.rowS (Counterfactual.noGate pTight (X 3) zeroB) 0 = 3`
- **Says:** Without the gate the row sum is 3, above cap (1 at pTight).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `tight_pre` — line 371 (from JSON)
- Modifiers: ['private']; end rule: next-decl; quote verified: True (comment-blanked).
```lean
private theorem tight_pre (D B : Weights (Fin 2)) : preM pTight D B = D := by
  funext i j
  dsimp [preM, pTight]
  ring
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `preM pTight D B = D := by
  funext i j
  dsimp [preM, pTight]
  ring`
- Docstring (verbatim): /-! ### Value probes for the mutation check (Auditor, c014 refresh)

Closed-number equalities pinned by `research/lean_gate/lean_mutation_check.py` (definition
mutants M74-M78). `probe_gate_scales_row`: the capacity gate fires and scales the over-capacity
row 3 to `cap · 3 / (3 + ε) = 3/4` (a gate-bypass `weightUpdate := symM` gives 3).
`probe_aux_reads_old_and_new`: the auxiliary update `U` receives the OLD weights as its third
argument and the NEW weights as its fourth (`-1 + 10 · 0`; old-only gives `-11`, new-only
gives `0`). `probe_aux_time_and_new_entry`: `U` receives the current time `n` and the gated new
off-diagonal entry `3/4` (`0 + 10 · 3/4 = 15/2`; the raw drive gives `30`, time `n + 1` gives
`17/2`). -/
- **Says:** PRIVATE. preM pTight D B = D (γ·dt = 1 at pTight too).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `tight_sym_three` — line 376 (from JSON)
- Modifiers: ['private']; end rule: next-decl; quote verified: True (comment-blanked).
```lean
private theorem tight_sym_three (B : Weights (Fin 2)) : symM pTight (X 3) B = X 3 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, tight_pre, Capacity.Xo]
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `symM pTight (X 3) B = X 3 := by
  funext i j
  fin_cases i <;> fin_cases j <;> simp [symM, clipM, tight_pre, Capacity.Xo]`
- **Says:** PRIVATE. symM pTight (X 3) B = X 3.
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### theorem `probe_gate_scales_row` — line 380 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem probe_gate_scales_row : Capacity.rowS (weightUpdate pTight (X 3) zeroB) 0 = 3 / 4 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, tight_sym_three]
  have hg : Capacity.GateOnX pTight (X 3)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Capacity.GateOnX pTight (X 3)`
- **Says:** Mutation probe: the capacity gate scales the over-capacity row 3 to cap·3/(3+ε) = 3/4 at pTight (docstring: 'a gate-bypass weightUpdate := symM gives 3'). Closed-number equality pinned by research/lean_gate/lean_mutation_check.py (definition mutants M74-M78).
- **Does NOT say:** The probe is new in this file (header: 'not part of the deposit'); the mutation script was NOT run by me.
- Ledger coverage (13-field claims.csv): none

### theorem `tight_gate_entry` — line 388 (from JSON)
- Modifiers: ['private']; end rule: :=; quote verified: True (comment-blanked).
```lean
private theorem tight_gate_entry : weightUpdate pTight (X 3) zeroB 0 1 = 3 / 4 := by
  unfold weightUpdate
  rw [Capacity.stepM_eq_gateM, tight_sym_three]
  have hg : Capacity.GateOnX pTight (X 3)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Capacity.GateOnX pTight (X 3)`
- **Says:** PRIVATE. weightUpdate pTight (X 3) zeroB 0 1 = 3/4 (the gated entry).
- **Does NOT say:** Witness-only.
- Ledger coverage (13-field claims.csv): none

### def `threeDriveR` — line 395 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def threeDriveR (_ : ℕ) (_ : ℝ) (_ : Weights (Fin 2)) : Weights (Fin 2) := X 3
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : ℝ)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := X 3`
- **Says:** Constant drive X 3 (probe helper).
- **Does NOT say:** Not an engine drive.
- Ledger coverage (13-field claims.csv): none

### def `auxTimeNew` — line 397 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def auxTimeNew (n : ℕ) (_ : ℝ) (_ Bnew : Weights (Fin 2)) : ℝ := (n : ℝ) + 10 * Bnew 0 1
```
- Binders (heuristic split, verbatim substrings): (n : ℕ); (_ : ℝ)
- Conclusion (heuristic split, verbatim substring): `ℝ := (n : ℝ) + 10 * Bnew 0 1`
- **Says:** Auxiliary update reading time n and the NEW entry (probe helper).
- **Does NOT say:** Not the engine's phase update.
- Ledger coverage (13-field claims.csv): none

### theorem `probe_aux_time_and_new_entry` — line 399 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem probe_aux_time_and_new_entry :
    (trajectory (fun _ => pTight) threeDriveR auxTimeNew ((0 : ℝ), zeroB) 1).1 = 15 / 2
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `(trajectory (fun _ => pTight) threeDriveR auxTimeNew ((0 : ℝ), zeroB) 1).1 = 15 / 2`
- **Says:** Mutation probe: U receives the current time n and the gated NEW off-diagonal entry 3/4 (0 + 10·3/4 = 15/2; docstring: 'the raw drive gives 30, time n + 1 gives 17/2').
- **Does NOT say:** Witness-only; the counterfactual values are docstring arithmetics, not separate theorems.
- Ledger coverage (13-field claims.csv): none

### def `oneDriveR` — line 404 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def oneDriveR (_ : ℕ) (_ : ℝ) (_ : Weights (Fin 2)) : Weights (Fin 2) := X 1
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : ℝ)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := X 1`
- **Says:** Constant drive X 1 (probe helper).
- **Does NOT say:** Not an engine drive.
- Ledger coverage (13-field claims.csv): none

### def `auxOldNew` — line 406 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def auxOldNew (_ : ℕ) (_ : ℝ) (Bold Bnew : Weights (Fin 2)) : ℝ := Bold 0 0 + 10 * Bnew 0 0
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : ℝ)
- Conclusion (heuristic split, verbatim substring): `ℝ := Bold 0 0 + 10 * Bnew 0 0`
- **Says:** Auxiliary update reading OLD and NEW weights: Bold 0 0 + 10·Bnew 0 0 (probe helper).
- **Does NOT say:** Not the engine's phase update.
- Ledger coverage (13-field claims.csv): none

### theorem `probe_aux_reads_old_and_new` — line 408 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem probe_aux_reads_old_and_new :
    (trajectory (fun _ => pWide) oneDriveR auxOldNew ((0 : ℝ), dirtyB) 1).1 = -1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `(trajectory (fun _ => pWide) oneDriveR auxOldNew ((0 : ℝ), dirtyB) 1).1 = -1`
- **Says:** Mutation probe: U's third argument is the OLD weights and its fourth the NEW weights (−1 + 10·0 = −1; docstring: 'old-only gives −11, new-only gives 0').
- **Does NOT say:** Witness-only; it pins the feedbackStep argument order, not which weights the engine's phase reads (engine side: :823 then :833-835).
- Ledger coverage (13-field claims.csv): none

### def `capSchedule` — line 415 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def capSchedule (n : ℕ) : Params := if n = 0 then pWide else pQuarter
```
- Binders (heuristic split, verbatim substrings): (n : ℕ)
- Conclusion (heuristic split, verbatim substring): `Params := if n = 0 then pWide else pQuarter`
- Docstring (verbatim): /-- Current versus next capacity: shrinking a future parameter cannot retroactively
bound a state produced by the preceding transition. -/
- **Says:** Parameter schedule switching from pWide to pQuarter after step 0 (probe helper).
- **Does NOT say:** Not an engine schedule (the engine config is constant).
- Ledger coverage (13-field claims.csv): none

### def `oneDrive` — line 417 (from JSON)
- Modifiers: none; end rule: next-decl; quote verified: True (comment-blanked).
```lean
def oneDrive (_ : ℕ) (_ : Unit) (_ : Weights (Fin 2)) : Weights (Fin 2) := X 1
```
- Binders (heuristic split, verbatim substrings): (_ : ℕ); (_ : Unit)
- Conclusion (heuristic split, verbatim substring): `Weights (Fin 2) := X 1`
- **Says:** Constant drive X 1 (helper).
- **Does NOT say:** Not an engine drive.
- Ledger coverage (13-field claims.csv): none

### theorem `capacity_clock_refuted` — line 419 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem capacity_clock_refuted :
    ¬ Capacity.rowS (weightsTrace capSchedule oneDrive keepAux ((),zeroB) 1) 0 ≤
      (capSchedule 1).cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ Capacity.rowS (weightsTrace capSchedule oneDrive keepAux ((),zeroB) 1) 0 ≤
      (capSchedule 1).cap`
- **Says:** Refutes future-capacity bounding: shrinking a future parameter cannot retroactively bound a state produced by the preceding transition (docstring).
- **Does NOT say:** It does not refute post_capacity (which uses the current step's parameters).
- Ledger coverage (13-field claims.csv): none (wiring: pins the time-index of post_capacity)

### theorem `broken_link_refuted` — line 429 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem broken_link_refuted :
    ¬ Capacity.rowS (weightUpdate Capacity.pB (X 75) zeroB) 0 ≤ Capacity.pB.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ Capacity.rowS (weightUpdate Capacity.pB (X 75) zeroB) 0 ≤ Capacity.pB.cap`
- Docstring (verbatim): /-- Reuse main's independent guard-link counterexample; no duplicate gate audit. -/
- **Says:** Refutes capacity without EngineGate.link by reusing Capacity.false_stepM_row_no_link (docstring: 'Reuse main's independent guard-link counterexample; no duplicate gate audit').
- **Does NOT say:** It does not refute stepM_row_le_cap or post_capacity.
- Ledger coverage (13-field claims.csv): none (wiring: pins EngineGate for the trajectory-level capacity)

### theorem `initial_time_refuted` — line 434 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem initial_time_refuted :
    ¬ Structural (weightsTrace (fun _ => pWide) oneDrive keepAux ((),dirtyB) 0)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ Structural (weightsTrace (fun _ => pWide) oneDrive keepAux ((),dirtyB) 0)`
- Docstring (verbatim): /-- A universal all-times safety claim without initial structure is false at time0. -/
- **Says:** Refutes all-times safety without initial structure: at time 0 dirtyB is not Structural.
- **Does NOT say:** It does not refute all_times_structural (which carries hInit).
- Ledger coverage (13-field claims.csv): none (wiring: pins hInit of all_times_structural)

