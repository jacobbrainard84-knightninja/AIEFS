# PART A — INVENTORY: Capacity (DIRECTION-02)

Written 2026-12-05 (`date -u`). Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; module blob `fe441b628617d5312ec957727ea3cf1d6cf9c5ae`; sha256 of the pinned file text `6a63028c91eb38661e1f5281dd547d7a355827b95a5c6554f502e5f1c70a3e74`.
Every `Module:NNN` line number is generated from `evidence_files/d02_extraction_2c4a460.json` and checked by `evidence_files/d02_check_refs.py`. Verbatim quotations are raw slices of the pinned blob, whitespace-diffed by the extractor. Not a parser: binders/conclusion are comment-blanked verbatim slices split at the last top-level `:` (bracket heuristic); the signature block is the record.

## Counting rule
1. Pinned blob only. 2. Comments blanked in place before matching. 3. Declarations = line-start `theorem|lemma|def|abbrev|structure|instance|example` (optional `@[...]`/modifiers); `private` by modifier token. 4. Signature to first top-level `:=`/`where`, else next declaration. 5. Lines 1-based at the kind keyword. (Full text in the extraction docstring and in INVENTORY_MatrixForm.)

## Counts (my extraction): 61 theorem / 0 lemma / 9 def / 0 abbrev / 0 structure / 0 instance / 0 example; private declarations 0. Total declarations 70. Module total lines 572.

Imports: import AIEFGateCore.EngineWitness, import AIEFGateCore.MatrixForm

## Assumed, not derived (quoted)
- Module header: "Port of the cycle-002 guarded-capacity statements of Researcher 040282 (handle only; source path `audit_inbox/2026-11-08_researcher-040282/researcher_040282/cycle_002/GateFoundations.lean` on branch `audit-inbox`, commit `b18a27d`), restated on the definitions of this project instead of copying the source model... Every proof here is written for this project's definitions; the source file was used as a statement list only." — the source model is not re-derived; the port's fidelity to it is not established here.
- `open EngineWitness (pE engineGate_pE)`: the frozen tuple `pE` and its `EngineGate` proof are imported from EngineWitness (context module). Text at the pin (EngineWitness line 40 per my JSON context heads): `def pE : Params := ⟨1 / 100, 15 / 1000, (1 - 5 / 100) / (3 / 2), 1 / 10 ^ 12, 1, 3 / 2, 5 / 100⟩` — dt = 1/100, γ = 15/1000 = 3/200, cap written as the exact (a − δ)/q expression with a = 1, δ = 5/100, q = 3/2, ε = 1/10^12, gapA = 1, gapQ = 3/2, gapDelta = 5/100. `engineGate_pE : EngineGate pE` (line 51) is imported, not re-proved here.
- `EngineGate` itself (GateMap) is a parameter relation — hypothesis class for the guarded theorems; the module does not derive it from the engine text.
- Scope sentence (header): "Scope: exact reals; any finite linearly ordered node type; the witnesses are `Fin 2` matrices `Xo a` (off-diagonal entries `a`), not engine states. Nothing about float64: `cap = 19/30` is an exact real (see `EngineGate`). Not proved here: the Lipschitz/nonexpansiveness (it is refuted), anything about trajectories."

## Docstring numbers (labelled) and my own recompute
- Header: "`cap = 19/30` is an exact real" — **proved** (engineGate_pE in EngineWitness proves the link for the tuple whose cap field is `(1 − 5/100)/(3/2)`; norm_num closes `19/30 = (1−1/20)/(3/2)`). Arithmetic by the Integrator, not a Lean check: (1 − 5/100)/(3/2) = (19/20)·(2/3) = 38/60 = 19/30 ✓ exact rational.
- Header: "`ε = 10⁻¹²` at the frozen `pE`" — **proved** as a field of pE (definition-level). Arithmetic by the Integrator: 1/10^12 = 10⁻¹² ✓ = the engine's FROZEN_ZERO_TOL 1e-12 (engine `:78`, `:148`, `:338`).
- `false_preM_between_no_bound` docstring: "(`γ = 1`, `dt = 2`, `B = 1`, `D = 0` gives `-1 < 0`)" — **both** (computed inside the proof). Arithmetic by the Integrator, not a Lean check: preM = 1 + 2·(0 − 1·1) = −1 < 0 = min(1, 0/1) ✓.
- `pB` docstring: "guard threshold `(gapA - gapDelta)/gapQ = 1` differs from `cap = 1/2`" — **both**. Arithmetic by the Integrator: (1 − 0)/1 = 1 ✓; cap field 1/2 ✓; EngineGate.link would need 1/2·1 = 1 − 0, false ✓.
- `false_stepM_row_no_link` docstring: "drive `Xo 75`, `B = 0` (proposal `Xo (3/4)`)... row sum `3/4` exceeds `cap`" — **both**. Arithmetic by the Integrator: preM = 0 + (1/100)(75 − 0) = 75/100 = 3/4 ✓; gate test 1 − 1·(3/4) = 1/4 < 0 false → not gated ✓; row 3/4 > 1/2 ✓.
- `false_kernel_row_no_eps` docstring: "(cap `1`, `ε = -1/2`): the kernel row sum exceeds `cap`)" — **both**. Arithmetic by the Integrator: scale(3/2) = min(1, 1/(3/2 − 1/2)) = min(1, 1) = 1; kernel entry 3/2·1 = 3/2 > 1 ✓.
- `false_gate_nonexpansive` docstring: "a boundary jump of size `~ε`" with witness `cap + 1/10^15` — **arith** (the inequality failure is computed in the proof via norm_num; the '~ε' characterisation is analytic). Arithmetic by the Integrator, not a Lean check: input gap d = 10⁻¹⁵; output gap = c·ε/(c + d + ε) with c = 19/30, ε = 10⁻¹²; c·ε = 6.33…·10⁻¹³ > d·(c + d + ε) = 6.33…·10⁻¹⁵ + … ≈ 6.33·10⁻¹⁵, so the output moves ~100× more than the input ✓ nonexpansiveness fails.
- `witness_gate_active` docstring: gate fires on `Xo 1`, output strictly below cap — **both**. Arithmetic by the Integrator: row 1 > cap 19/30 ✓ fires; output entry 1·scale(1) = (19/30)/(1 + 10⁻¹²) < 19/30 ✓.
- `witness_stepM_active` docstring: "drive `Xo 100` from `B = 0` gives the proposal `Xo 1` (`dt = 1/100`)" — **both**. Arithmetic by the Integrator: 0 + (1/100)·100 = 1 ✓.

## Declarations

### def `rowS` — line 70 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def rowS (X : V → V → ℝ) (i : V) : ℝ
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `ℝ`
- Docstring (verbatim): /-- Row sum of a matrix. -/
- **Says:** Row sum of a matrix: rowS X i = Σ_j X i j (used in place of MatrixForm.rowM for arbitrary X).
- **Does NOT say:** No claim that rowS of any particular matrix equals an engine-computed row_sum; the def is pure definition.
- Ledger coverage (13-field claims.csv): none

### def `GateOnX` — line 73 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def GateOnX (X : V → V → ℝ) : Prop
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ)
- Conclusion (heuristic split, verbatim substring): `Prop`
- Docstring (verbatim): /-- Gate test of an arbitrary matrix (as `GateOnM`, with `X` in place of `symM p D Bm`). -/
- **Says:** Gate test of an arbitrary matrix X: ∃ i, gapA − gapQ·rowS X i < gapDelta (GateOnM with X substituted).
- **Does NOT say:** The strict inequality is stipulated; no tolerance analogue and no statement about float64 comparisons.
- Ledger coverage (13-field claims.csv): none

### def `kernelM` — line 77 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def kernelM (X : V → V → ℝ) (i j : V) : ℝ
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `ℝ`
- Docstring (verbatim): /-- Scaling kernel `x_ij · min(s_i, s_j)` with zero diagonal. -/
- **Says:** Scaling kernel: diagonal 0, off-diagonal X i j * min(scale p (rowS X i), scale p (rowS X j)) — per-edge min-endpoint capacity scaling with scale q = min(1, cap/(q+ε)) (GateMap).
- **Does NOT say:** The def does not claim the engine stores this map as code; it does not assert the kernel is idempotent or feasible (those are separate theorems with hypotheses).
- Ledger coverage (13-field claims.csv): same-fact clause of AUD-GATE (gate formula min(s_i, s_j), s_i = min(1, c/(q_i+eps))): same objects, relation (definition), direction, no hypothesis class

### def `gateM` — line 82 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def gateM (X : V → V → ℝ) (i j : V) : ℝ
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `ℝ`
- Docstring (verbatim): /-- Guarded gate: the kernel if the gate fires, else the matrix unchanged. -/
- **Says:** Guarded gate: kernelM p X if GateOnX p X fires, else X unchanged.
- **Does NOT say:** The def does not claim the guard is a projection onto a convex set, metric, KL or Bregman or otherwise.
- Ledger coverage (13-field claims.csv): same-fact clause of AUD-GATE (the gate being defined)

### theorem `stepM_eq_gateM` — line 86 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem stepM_eq_gateM (D Bm : V → V → ℝ) :
    stepM p D Bm = gateM p (symM p D Bm)
```
- Binders (heuristic split, verbatim substrings): (D Bm : V → V → ℝ)
- Conclusion (heuristic split, verbatim substring): `stepM p D Bm = gateM p (symM p D Bm)`
- Docstring (verbatim): /-- `stepM` is the gate of the symmetrised proposal. -/
- **Says:** Factorisation identity: stepM p D Bm = gateM p (symM p D Bm), proved by rfl (the matrix step of MatrixForm is the guarded gate of the symmetrised proposal).
- **Does NOT say:** It is not a statement about the engine's control flow or branch structure in Python.
- Ledger coverage (13-field claims.csv): none

### theorem `scale_le_one` — line 89 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem scale_le_one (q : ℝ) : scale p q ≤ 1
```
- Binders (heuristic split, verbatim substrings): (q : ℝ)
- Conclusion (heuristic split, verbatim substring): `scale p q ≤ 1`
- **Says:** scale p q ≤ 1 for every q (min is ≤ its left argument).
- **Does NOT say:** Nothing about how close scale is to 1, or about any particular q.
- Ledger coverage (13-field claims.csv): none

### theorem `scale_nonneg` — line 91 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem scale_nonneg (hc : 0 ≤ p.cap) (hε : 0 ≤ p.ε) {q : ℝ} (hq : 0 ≤ q) : 0 ≤ scale p q
```
- Binders (heuristic split, verbatim substrings): (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); {q : ℝ}; (hq : 0 ≤ q)
- Conclusion (heuristic split, verbatim substring): `0 ≤ scale p q`
- **Says:** 0 ≤ scale p q when 0 ≤ p.cap, 0 ≤ p.ε and 0 ≤ q.
- **Does NOT say:** Not claimed when cap < 0, ε < 0 or q < 0.
- Ledger coverage (13-field claims.csv): none

### theorem `rowS_nonneg` — line 95 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem rowS_nonneg {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (i : V) : 0 ≤ rowS X i
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (i : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ rowS X i`
- **Says:** Row sums of a nonnegative matrix are nonnegative.
- **Does NOT say:** Not claimed for matrices with negative entries (see dirtyB in TrajectoryInvariants for such a matrix).
- Ledger coverage (13-field claims.csv): none

### theorem `scale_mul_le_cap` — line 99 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem scale_mul_le_cap (hc : 0 ≤ p.cap) (hε : 0 ≤ p.ε) {r : ℝ} (hr : 0 ≤ r) :
    scale p r * r ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); {r : ℝ}; (hr : 0 ≤ r)
- Conclusion (heuristic split, verbatim substring): `scale p r * r ≤ p.cap`
- Docstring (verbatim): /-- `scale(r) · r ≤ cap` for `r ≥ 0`, `0 ≤ cap`, `0 ≤ ε` (the `ε ≥ 0` scope). -/
- **Says:** scale p r * r ≤ p.cap for r ≥ 0, 0 ≤ cap, 0 ≤ ε (the ε ≥ 0 scope).
- **Does NOT say:** Not claimed for ε < 0 (refuted for that scope by false_kernel_row_no_eps at the kernel level).
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_row_upper` — line 111 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_row_upper {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (hc : 0 ≤ p.cap)
    (hε : 0 ≤ p.ε) (i : V) :
    ∑ j, kernelM p X i j ≤ scale p (rowS X i) * rowS X i
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); (i : V)
- Conclusion (heuristic split, verbatim substring): `∑ j, kernelM p X i j ≤ scale p (rowS X i) * rowS X i`
- **Says:** Kernel row sums are bounded by scale(rowS X i) * rowS X i for nonnegative X, 0 ≤ cap, 0 ≤ ε.
- **Does NOT say:** The bound is not claimed tight, and not claimed without the sign hypotheses.
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_row_le_cap` — line 125 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_row_le_cap {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (hc : 0 ≤ p.cap)
    (hε : 0 ≤ p.ε) (i : V) : ∑ j, kernelM p X i j ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); (i : V)
- Conclusion (heuristic split, verbatim substring): `∑ j, kernelM p X i j ≤ p.cap`
- Docstring (verbatim): /-- **Kernel capacity, `0 ≤ ε` scope.** -/
- **Says:** Kernel capacity: Σ_j kernelM p X i j ≤ p.cap for nonnegative X, 0 ≤ cap, 0 ≤ ε — the ε ≥ 0 scope, as the docstring records.
- **Does NOT say:** No claim is made for ε < 0; nothing here bounds rows of ungated X.
- Ledger coverage (13-field claims.csv): none (wiring: false_kernel_row_no_eps shows ε ≥ 0 needed)

### theorem `kernel_row_lower` — line 129 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_row_lower {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (hd : ∀ i, X i i = 0)
    (ℓ : ℝ) (hℓ : ∀ k, ℓ ≤ scale p (rowS X k)) (i : V) :
    ℓ * rowS X i ≤ ∑ j, kernelM p X i j
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (hd : ∀ i, X i i = 0); (ℓ : ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `ℓ * rowS X i ≤ ∑ j, kernelM p X i j`
- **Says:** Lower bound ℓ * rowS X i ≤ Σ_j kernelM p X i j for zero-diagonal X and ℓ ≤ every scale.
- **Does NOT say:** The hypothesis ℓ ≤ scale(rowS X k) for all k is needed (false_kernel_lower_no_hyp refutes the ℓ = 1 case without it).
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_nonneg` — line 141 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_nonneg {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (hc : 0 ≤ p.cap) (hε : 0 ≤ p.ε)
    (i j : V) : 0 ≤ kernelM p X i j
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ kernelM p X i j`
- **Says:** kernelM p X i j ≥ 0 for nonnegative X, 0 ≤ cap, 0 ≤ ε.
- **Does NOT say:** Not claimed without the sign hypotheses.
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_le_input` — line 149 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_le_input {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (i j : V) :
    kernelM p X i j ≤ X i j
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (i j : V)
- Conclusion (heuristic split, verbatim substring): `kernelM p X i j ≤ X i j`
- **Says:** kernelM p X i j ≤ X i j for nonnegative X (the kernel only shrinks entries).
- **Does NOT say:** The reverse inequality is refuted (false_le_reversed at gateM level); not claimed for signed X.
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_symm` — line 156 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_symm {X : V → V → ℝ} (hs : ∀ i j, X i j = X j i) (i j : V) :
    kernelM p X i j = kernelM p X j i
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hs : ∀ i j, X i j = X j i); (i j : V)
- Conclusion (heuristic split, verbatim substring): `kernelM p X i j = kernelM p X j i`
- **Says:** kernelM preserves symmetry of X.
- **Does NOT say:** Not claimed for non-symmetric X (false_gateM_symm_no_hs shows the gate does not repair asymmetry).
- Ledger coverage (13-field claims.csv): none

### theorem `kernel_diag` — line 163 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernel_diag (X : V → V → ℝ) (i : V) : kernelM p X i i = 0
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `kernelM p X i i = 0`
- **Says:** kernelM p X i i = 0 (the kernel zeroes the diagonal).
- **Does NOT say:** It does not constrain the diagonal of X itself.
- Ledger coverage (13-field claims.csv): none

### theorem `gateOnX_iff` — line 167 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateOnX_iff (hp : EngineGate p) (X : V → V → ℝ) :
    GateOnX p X ↔ ∃ i, p.cap < rowS X i
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (X : V → V → ℝ)
- Conclusion (heuristic split, verbatim substring): `GateOnX p X ↔ ∃ i, p.cap < rowS X i`
- Docstring (verbatim): /-- With `EngineGate`, the gate fires iff some row sum exceeds `cap`. -/
- **Says:** Under EngineGate p: the gate fires iff some row sum exceeds cap: GateOnX p X ↔ ∃ i, p.cap < rowS X i.
- **Does NOT say:** The equivalence is not claimed without EngineGate (its link field is what converts the gap test to a capacity test); no statement about the engine's float64 threshold.
- Ledger coverage (13-field claims.csv): overlap: AUD-GATE (same gate object; the iff-with-link is a different fact from the row's definition claim)

### theorem `rowS_le_cap_of_not_gateOn` — line 179 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem rowS_le_cap_of_not_gateOn (hp : EngineGate p) {X : V → V → ℝ} (h : ¬ GateOnX p X)
    (i : V) : rowS X i ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); {X : V → V → ℝ}; (h : ¬ GateOnX p X); (i : V)
- Conclusion (heuristic split, verbatim substring): `rowS X i ≤ p.cap`
- **Says:** Under EngineGate p: if the gate does not fire then every row sum is ≤ cap.
- **Does NOT say:** Not claimed without EngineGate.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_diag` — line 184 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_diag {X : V → V → ℝ} (hd : ∀ i, X i i = 0) (i : V) : gateM p X i i = 0
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hd : ∀ i, X i i = 0); (i : V)
- Conclusion (heuristic split, verbatim substring): `gateM p X i i = 0`
- **Says:** gateM p X i i = 0 when X has zero diagonal.
- **Does NOT say:** Not claimed for X with nonzero diagonal (kernel zeroes the diagonal only on the firing branch).
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_nonneg` — line 190 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_nonneg {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (hc : 0 ≤ p.cap) (hε : 0 ≤ p.ε)
    (i j : V) : 0 ≤ gateM p X i j
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (hc : 0 ≤ p.cap); (hε : 0 ≤ p.ε); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ gateM p X i j`
- **Says:** gateM p X is nonnegative for nonnegative X, 0 ≤ cap, 0 ≤ ε.
- **Does NOT say:** Not claimed without the sign hypotheses.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_le_input` — line 197 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_le_input {X : V → V → ℝ} (hx : ∀ i j, 0 ≤ X i j) (i j : V) :
    gateM p X i j ≤ X i j
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hx : ∀ i j, 0 ≤ X i j); (i j : V)
- Conclusion (heuristic split, verbatim substring): `gateM p X i j ≤ X i j`
- **Says:** gateM p X i j ≤ X i j for nonnegative X.
- **Does NOT say:** The gate is not claimed to increase any entry; not claimed for signed X.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_symm` — line 204 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_symm {X : V → V → ℝ} (hs : ∀ i j, X i j = X j i) (i j : V) :
    gateM p X i j = gateM p X j i
```
- Binders (heuristic split, verbatim substrings): {X : V → V → ℝ}; (hs : ∀ i j, X i j = X j i); (i j : V)
- Conclusion (heuristic split, verbatim substring): `gateM p X i j = gateM p X j i`
- **Says:** gateM preserves symmetry of X.
- **Does NOT say:** Not claimed for non-symmetric X.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_feasible` — line 213 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_feasible (hp : EngineGate p) (X : V → V → ℝ) (hx : ∀ i j, 0 ≤ X i j) (i : V) :
    rowS (gateM p X) i ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (X : V → V → ℝ); (hx : ∀ i j, 0 ≤ X i j); (i : V)
- Conclusion (heuristic split, verbatim substring): `rowS (gateM p X) i ≤ p.cap`
- Docstring (verbatim): /-- **Guarded capacity.** For `EngineGate p` and nonnegative `X`, the gated matrix has every row sum
`≤ cap`. -/
- **Says:** Guarded capacity: under EngineGate p and nonnegative X, every row of gateM p X is ≤ cap.
- **Does NOT say:** Not claimed without EngineGate (false_gateM_feasible_no_link refutes it at pB) and not for signed X.
- Ledger coverage (13-field claims.csv): none (wiring: false_gateM_feasible_no_link pins the link hypothesis)

### theorem `gateM_fixes_feasible` — line 226 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_fixes_feasible (hp : EngineGate p) (X : V → V → ℝ) (hf : ∀ i, rowS X i ≤ p.cap) :
    gateM p X = X
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (X : V → V → ℝ); (hf : ∀ i, rowS X i ≤ p.cap)
- Conclusion (heuristic split, verbatim substring): `gateM p X = X`
- Docstring (verbatim): /-- A feasible matrix is a fixed point of the guarded gate. -/
- **Says:** A feasible matrix (rows ≤ cap) is a fixed point of the guarded gate.
- **Does NOT say:** Not claimed for infeasible X (false_fixes_without_feasible refutes the Xo 1 case).
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_idempotent` — line 237 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_idempotent (hp : EngineGate p) (X : V → V → ℝ) (hx : ∀ i j, 0 ≤ X i j) :
    gateM p (gateM p X) = gateM p X
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (X : V → V → ℝ); (hx : ∀ i j, 0 ≤ X i j)
- Conclusion (heuristic split, verbatim substring): `gateM p (gateM p X) = gateM p X`
- Docstring (verbatim): /-- **Idempotence of the guarded gate.** -/
- **Says:** Idempotence: gateM p (gateM p X) = gateM p X under EngineGate p and nonnegative X.
- **Does NOT say:** Not claimed without EngineGate and nonnegativity; the unguarded kernel is not idempotent (false_kernel_idempotent).
- Ledger coverage (13-field claims.csv): same-fact clause of AUD-GATE ('It is idempotent') — hypothesis class differs: the row states idempotence without stating EngineGate/nonnegativity hypotheses, my identity carries them (see LEDGER)

### def `appliedFactor` — line 244 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def appliedFactor (X : V → V → ℝ) (i j : V) : ℝ
```
- Binders (heuristic split, verbatim substrings): (X : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `ℝ`
- Docstring (verbatim): /-- The multiplier the gate applies to entry `(i, j)` of `X`: `min(s_i, s_j)` if the gate fires,
else `1`. -/
- **Says:** The multiplier the gate applies at (i, j): min of the two endpoint scales if the gate fires, else 1.
- **Does NOT say:** The def does not assert any smoothness or differentiability of the factor in X.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_sub_of_rowSum_eq` — line 248 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_sub_of_rowSum_eq {X Y : V → V → ℝ} (hX : ∀ i, X i i = 0) (hY : ∀ i, Y i i = 0)
    (hrow : ∀ i, rowS X i = rowS Y i) (i j : V) :
    gateM p X i j - gateM p Y i j =
      (X i j - Y i j) * appliedFactor p X i j
```
- Binders (heuristic split, verbatim substrings): {X Y : V → V → ℝ}; (hX : ∀ i, X i i = 0); (hY : ∀ i, Y i i = 0); (hrow : ∀ i, rowS X i = rowS Y i); (i j : V)
- Conclusion (heuristic split, verbatim substring): `gateM p X i j - gateM p Y i j =
      (X i j - Y i j) * appliedFactor p X i j`
- Docstring (verbatim): /-- For `X`, `Y` with equal row sums the gate acts as one pointwise multiplier. -/
- **Says:** For X, Y with equal row sums and zero diagonals, the gate difference is the entry difference times one common appliedFactor: gateM X i j − gateM Y i j = (X i j − Y i j) * appliedFactor p X i j.
- **Does NOT say:** Not claimed without equal row sums (false_diff_without_equal_rows refutes that).
- Ledger coverage (13-field claims.csv): none

### theorem `symM_nonneg` — line 265 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem symM_nonneg (D Bm : V → V → ℝ) (i j : V) : 0 ≤ symM p D Bm i j
```
- Binders (heuristic split, verbatim substrings): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ symM p D Bm i j`
- **Says:** MatrixForm.symM p D Bm is nonnegative for all D and Bm (clipping then averaging of nonnegative maxima).
- **Does NOT say:** Not a statement that symM is symmetric with zero diagonal here (those are MatrixForm.symM_symm/_diag).
- Ledger coverage (13-field claims.csv): none

### theorem `stepM_row_le_cap` — line 272 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem stepM_row_le_cap (hp : EngineGate p) (D Bm : V → V → ℝ) (i : V) :
    ∑ j, stepM p D Bm i j ≤ p.cap
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (D Bm : V → V → ℝ); (i : V)
- Conclusion (heuristic split, verbatim substring): `∑ j, stepM p D Bm i j ≤ p.cap`
- Docstring (verbatim): /-- **The engine step respects the capacity** (`EngineGate p`; no symmetry hypothesis needed). -/
- **Says:** Engine step respects capacity: under EngineGate p, every row sum of stepM p D Bm is ≤ cap (docstring: 'no symmetry hypothesis needed').
- **Does NOT say:** Not claimed without EngineGate (false_stepM_row_no_link refutes it at pB); nothing about how tight the bound is for a given step.
- Ledger coverage (13-field claims.csv): overlap: AUD-GATE / RES-FREEZE-GATED mention row sums ≤ c as conditions; neither row states this theorem

### theorem `stepM_nonneg` — line 277 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem stepM_nonneg (hp : EngineGate p) (D Bm : V → V → ℝ) (i j : V) :
    0 ≤ stepM p D Bm i j
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (D Bm : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `0 ≤ stepM p D Bm i j`
- **Says:** stepM p D Bm is nonnegative under EngineGate p.
- **Does NOT say:** Not claimed without EngineGate (though the underlying gateM_nonneg only needs cap, ε ≥ 0).
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_stepM` — line 283 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_stepM (hp : EngineGate p) (D Bm : V → V → ℝ) :
    gateM p (stepM p D Bm) = stepM p D Bm
```
- Binders (heuristic split, verbatim substrings): (hp : EngineGate p); (D Bm : V → V → ℝ)
- Conclusion (heuristic split, verbatim substring): `gateM p (stepM p D Bm) = stepM p D Bm`
- Docstring (verbatim): /-- The gate fixes the engine step output. -/
- **Says:** The gate fixes the engine step output: gateM p (stepM p D Bm) = stepM p D Bm (idempotence instantiated at the step).
- **Does NOT say:** It does not state the engine re-runs the gate or not; it is a property of the composed map only.
- Ledger coverage (13-field claims.csv): none

### theorem `preM_eq_convex` — line 290 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem preM_eq_convex (hγ : p.γ ≠ 0) (D Bm : V → V → ℝ) (i j : V) :
    preM p D Bm i j = (1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)
```
- Binders (heuristic split, verbatim substrings): (hγ : p.γ ≠ 0); (D Bm : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `preM p D Bm i j = (1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)`
- **Says:** Affine rewriting: preM p D Bm i j = (1 − γ dt) Bm i j + γ dt (D i j / γ) for γ ≠ 0.
- **Does NOT say:** Not a convexity claim: no bound on γ dt is assumed here.
- Ledger coverage (13-field claims.csv): none

### theorem `symM_eq_convex` — line 295 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem symM_eq_convex (hγ : p.γ ≠ 0) (D Bm : V → V → ℝ) (i j : V) :
    symM p D Bm i j =
      if i = j then 0 else
        (max ((1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)) 0 +
          max ((1 - p.γ * p.dt) * Bm j i + p.γ * p.dt * (D j i / p.γ)) 0) / 2
```
- Binders (heuristic split, verbatim substrings): (hγ : p.γ ≠ 0); (D Bm : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `symM p D Bm i j =
      if i = j then 0 else
        (max ((1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)) 0 +
          max ((1 - p.γ * p.dt) * Bm j i + p.γ * p.dt * (D j i / p.γ)) 0) / 2`
- **Says:** symM written in the affine weights form (γ ≠ 0).
- **Does NOT say:** As above: an algebraic rewriting, not a convexity statement.
- Ledger coverage (13-field claims.csv): none

### theorem `stepM_eq_gateM_convex` — line 307 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem stepM_eq_gateM_convex (hγ : p.γ ≠ 0) (D Bm : V → V → ℝ) :
    stepM p D Bm = gateM p (fun i j =>
      if i = j then 0 else
        (max ((1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)) 0 +
          max ((1 - p.γ * p.dt) * Bm j i + p.γ * p.dt * (D j i / p.γ)) 0) / 2)
```
- Binders (heuristic split, verbatim substrings): (hγ : p.γ ≠ 0); (D Bm : V → V → ℝ)
- Conclusion (heuristic split, verbatim substring): `stepM p D Bm = gateM p (fun i j =>
      if i = j then 0 else
        (max ((1 - p.γ * p.dt) * Bm i j + p.γ * p.dt * (D i j / p.γ)) 0 +
          max ((1 - p.γ * p.dt) * Bm j i + p.γ * p.dt * (D j i / p.γ)) 0) / 2)`
- Docstring (verbatim): /-- `stepM` is the guarded gate of the symmetrised clip of the proposal
`(1 - γ dt) B + γ dt (D/γ)`. Only `γ ≠ 0` is assumed, so this is an affine rewriting; the weights
form a genuine convex pair only when `0 ≤ γ dt ≤ 1` (`convex_weights_iff`, `preM_between`;
`false_preM_between_no_bound` shows the bound is needed). The name is kept for the port. -/
- **Says:** stepM is the guarded gate of the symmetrised clip of the affine proposal (1 − γ dt) B + γ dt (D/γ); name kept for the port (docstring: the weights form a convex pair only when 0 ≤ γ dt ≤ 1).
- **Does NOT say:** The name does not assert convexity; the def does not claim the engine computes D/γ.
- Ledger coverage (13-field claims.csv): none

### theorem `convex_weights_iff` — line 319 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem convex_weights_iff :
    (0 ≤ 1 - p.γ * p.dt ∧ 0 ≤ p.γ * p.dt) ↔ (0 ≤ p.γ * p.dt ∧ p.γ * p.dt ≤ 1)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `(0 ≤ 1 - p.γ * p.dt ∧ 0 ≤ p.γ * p.dt) ↔ (0 ≤ p.γ * p.dt ∧ p.γ * p.dt ≤ 1)`
- Docstring (verbatim): /-- The proposal weights `1 - γ dt` and `γ dt` are both nonnegative (they always sum to `1`)
exactly when `0 ≤ γ dt ≤ 1`. -/
- **Says:** The proposal weights (1 − γ dt) and γ dt are both nonnegative exactly when 0 ≤ γ dt ≤ 1.
- **Does NOT say:** It does not check whether any particular parameter tuple satisfies the bound.
- Ledger coverage (13-field claims.csv): none

### theorem `preM_between` — line 325 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem preM_between (hγ : p.γ ≠ 0) (h0 : 0 ≤ p.γ * p.dt) (h1 : p.γ * p.dt ≤ 1)
    (D Bm : V → V → ℝ) (i j : V) :
    min (Bm i j) (D i j / p.γ) ≤ preM p D Bm i j ∧
      preM p D Bm i j ≤ max (Bm i j) (D i j / p.γ)
```
- Binders (heuristic split, verbatim substrings): (hγ : p.γ ≠ 0); (h0 : 0 ≤ p.γ * p.dt); (h1 : p.γ * p.dt ≤ 1); (D Bm : V → V → ℝ); (i j : V)
- Conclusion (heuristic split, verbatim substring): `min (Bm i j) (D i j / p.γ) ≤ preM p D Bm i j ∧
      preM p D Bm i j ≤ max (Bm i j) (D i j / p.γ)`
- Docstring (verbatim): /-- Under `0 ≤ γ dt ≤ 1` the proposal lies between the old weight `B` and the target `D/γ`. -/
- **Says:** Under 0 ≤ γ dt ≤ 1 (γ ≠ 0) the proposal lies between B and D/γ entrywise.
- **Does NOT say:** Not claimed without the bound (false_preM_between_no_bound refutes the bound-free version).
- Ledger coverage (13-field claims.csv): none

### theorem `false_preM_between_no_bound` — line 341 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_preM_between_no_bound :
    ¬ ∀ (p : Params) (D Bm : Unit → Unit → ℝ) (i j : Unit), p.γ ≠ 0 → 0 ≤ p.γ * p.dt →
      min (Bm i j) (D i j / p.γ) ≤ preM p D Bm i j
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ ∀ (p : Params) (D Bm : Unit → Unit → ℝ) (i j : Unit), p.γ ≠ 0 → 0 ≤ p.γ * p.dt →
      min (Bm i j) (D i j / p.γ) ≤ preM p D Bm i j`
- Docstring (verbatim): /-- Negative witness: without `γ dt ≤ 1` the proposal can leave `[min B (D/γ), max B (D/γ)]`
(`γ = 1`, `dt = 2`, `B = 1`, `D = 0` gives `-1 < 0`), so `preM_between` needs its bound. -/
- **Says:** Refutes the bound-free betweenness: with γ = 1, dt = 2, B = 1, D = 0 the proposal is −1, below min(B, D/γ) = 0.
- **Does NOT say:** It does not refute preM_between (which carries the bound).
- Ledger coverage (13-field claims.csv): none (wiring: pins the 0 ≤ γ dt ≤ 1 hypothesis of preM_between)

### def `Xo` — line 355 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def Xo (a : ℝ) : Fin 2 → Fin 2 → ℝ
```
- Binders (heuristic split, verbatim substrings): (a : ℝ)
- Conclusion (heuristic split, verbatim substring): `Fin 2 → Fin 2 → ℝ`
- Docstring (verbatim): /-- Symmetric `2 × 2` matrix with zero diagonal and off-diagonal entries `a`. -/
- **Says:** Symmetric two-node matrix with zero diagonal and off-diagonal value a (witness family).
- **Does NOT say:** Not an engine state; no claim that engine states look like Xo.
- Ledger coverage (13-field claims.csv): none

### theorem `Xo_nonneg` — line 357 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem Xo_nonneg {a : ℝ} (ha : 0 ≤ a) (i j : Fin 2) : 0 ≤ Xo a i j
```
- Binders (heuristic split, verbatim substrings): {a : ℝ}; (ha : 0 ≤ a); (i j : Fin 2)
- Conclusion (heuristic split, verbatim substring): `0 ≤ Xo a i j`
- **Says:** Xo a is nonnegative when a ≥ 0.
- **Does NOT say:** Not claimed for a < 0.
- Ledger coverage (13-field claims.csv): none

### theorem `Xo_diag` — line 360 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem Xo_diag (a : ℝ) (i : Fin 2) : Xo a i i = 0
```
- Binders (heuristic split, verbatim substrings): (a : ℝ); (i : Fin 2)
- Conclusion (heuristic split, verbatim substring): `Xo a i i = 0`
- **Says:** Xo a has zero diagonal.
- **Does NOT say:** By definition only.
- Ledger coverage (13-field claims.csv): none

### theorem `Xo_symm` — line 362 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem Xo_symm (a : ℝ) (i j : Fin 2) : Xo a i j = Xo a j i
```
- Binders (heuristic split, verbatim substrings): (a : ℝ); (i j : Fin 2)
- Conclusion (heuristic split, verbatim substring): `Xo a i j = Xo a j i`
- **Says:** Xo a is symmetric.
- **Does NOT say:** By definition only.
- Ledger coverage (13-field claims.csv): none

### theorem `Xo_inj` — line 365 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem Xo_inj {a b : ℝ} (h : Xo a = Xo b) : a = b
```
- Binders (heuristic split, verbatim substrings): {a b : ℝ}; (h : Xo a = Xo b)
- Conclusion (heuristic split, verbatim substring): `a = b`
- **Says:** Xo is injective in a.
- **Does NOT say:** Nothing about matrices other than Xo.
- Ledger coverage (13-field claims.csv): none

### theorem `rowS_Xo` — line 369 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem rowS_Xo (a : ℝ) (i : Fin 2) : rowS (Xo a) i = a
```
- Binders (heuristic split, verbatim substrings): (a : ℝ); (i : Fin 2)
- Conclusion (heuristic split, verbatim substring): `rowS (Xo a) i = a`
- **Says:** Row sums of Xo a equal a.
- **Does NOT say:** By computation only.
- Ledger coverage (13-field claims.csv): none

### theorem `kernelM_Xo` — line 372 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem kernelM_Xo (q : Params) (a : ℝ) : kernelM q (Xo a) = Xo (a * scale q a)
```
- Binders (heuristic split, verbatim substrings): (q : Params); (a : ℝ)
- Conclusion (heuristic split, verbatim substring): `kernelM q (Xo a) = Xo (a * scale q a)`
- **Says:** kernelM of Xo a is Xo (a * scale q a) — the kernel acts on Xo by scaling the single value.
- **Does NOT say:** Only for the Xo family.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_Xo_of_gt` — line 376 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_Xo_of_gt (q : Params) (hq : EngineGate q) {a : ℝ} (ha : q.cap < a) :
    gateM q (Xo a) = Xo (a * scale q a)
```
- Binders (heuristic split, verbatim substrings): (q : Params); (hq : EngineGate q); {a : ℝ}; (ha : q.cap < a)
- Conclusion (heuristic split, verbatim substring): `gateM q (Xo a) = Xo (a * scale q a)`
- **Says:** When cap < a and EngineGate q: gateM q (Xo a) = Xo (a * scale q a) (the gate fires and scales).
- **Does NOT say:** Not claimed at a ≤ cap (see gateM_Xo_of_le) and not without EngineGate.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_Xo_of_le` — line 383 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_Xo_of_le (q : Params) (hq : EngineGate q) {a : ℝ} (ha : a ≤ q.cap) :
    gateM q (Xo a) = Xo a
```
- Binders (heuristic split, verbatim substrings): (q : Params); (hq : EngineGate q); {a : ℝ}; (ha : a ≤ q.cap)
- Conclusion (heuristic split, verbatim substring): `gateM q (Xo a) = Xo a`
- **Says:** When a ≤ cap and EngineGate q: gateM q (Xo a) = Xo a (feasible fixed point).
- **Does NOT say:** Not claimed for a > cap.
- Ledger coverage (13-field claims.csv): none

### theorem `scale_pE_ge_cap` — line 387 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem scale_pE_ge_cap {a : ℝ} (ha : pE.cap ≤ a) : scale pE a = pE.cap / (a + pE.ε)
```
- Binders (heuristic split, verbatim substrings): {a : ℝ}; (ha : pE.cap ≤ a)
- Conclusion (heuristic split, verbatim substring): `scale pE a = pE.cap / (a + pE.ε)`
- **Says:** At pE, for a ≥ cap: scale pE a = cap / (a + ε) (the min picks the right branch).
- **Does NOT say:** Not claimed for a < cap; pE-specific.
- Ledger coverage (13-field claims.csv): none

### theorem `scale_pE_one_lt` — line 393 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem scale_pE_one_lt : scale pE 1 < 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `scale pE 1 < 1`
- **Says:** At pE: scale pE 1 < 1 (numerical witness value).
- **Does NOT say:** Not a general statement about scale at other parameters.
- Ledger coverage (13-field claims.csv): none

### theorem `gateM_Xo_boundary` — line 398 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem gateM_Xo_boundary : gateM pE (Xo pE.cap) = Xo pE.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `gateM pE (Xo pE.cap) = Xo pE.cap`
- Docstring (verbatim): /-- At the boundary `row = cap` the guard leaves the matrix alone. -/
- **Says:** At the boundary row = cap the guard leaves Xo pE.cap unchanged.
- **Does NOT say:** Not a claim about values above the boundary.
- Ledger coverage (13-field claims.csv): none

### theorem `false_kernel_fixes_boundary` — line 402 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_kernel_fixes_boundary : ¬ kernelM pE (Xo pE.cap) = Xo pE.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ kernelM pE (Xo pE.cap) = Xo pE.cap`
- Docstring (verbatim): /-- Without the guard the kernel moves the boundary point (`ε > 0`). -/
- **Says:** Refutes: the unguarded kernel does not fix the boundary point (ε > 0 moves it).
- **Does NOT say:** It does not refute gateM_Xo_boundary (the guarded gate does fix it).
- Ledger coverage (13-field claims.csv): none (wiring: shows the guard is what fixes the boundary)

### theorem `false_kernel_idempotent` — line 409 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_kernel_idempotent :
    ¬ kernelM pE (kernelM pE (Xo pE.cap)) = kernelM pE (Xo pE.cap)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ kernelM pE (kernelM pE (Xo pE.cap)) = kernelM pE (Xo pE.cap)`
- Docstring (verbatim): /-- The unguarded kernel is not idempotent (`ε > 0`, boundary input). -/
- **Says:** Refutes: the unguarded kernel is not idempotent at the boundary input.
- **Does NOT say:** Does not refute gateM_idempotent (guarded, EngineGate).
- Ledger coverage (13-field claims.csv): none (wiring: pins the guard's role in idempotence)

### theorem `false_gate_nonexpansive` — line 417 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_gate_nonexpansive :
    ¬ ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
      |gateM pE (Xo a) 0 1 - gateM pE (Xo b) 0 1| ≤ |a - b|
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `ℝ, 0 ≤ a → 0 ≤ b →
      |gateM pE (Xo a) 0 1 - gateM pE (Xo b) 0 1| ≤ |a - b|`
- Docstring (verbatim): /-- The guarded gate is not nonexpansive in the entry value: a boundary jump of size `~ε`. -/
- **Says:** Refutes: the guarded gate is not nonexpansive in the entry value (a boundary jump of size ~ε).
- **Does NOT say:** No Lipschitz claim is made anywhere in this module; this records the failure.
- Ledger coverage (13-field claims.csv): none (wiring: pins the non-existence of a nonexpansiveness claim)

### theorem `false_fixes_without_feasible` — line 427 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_fixes_without_feasible : ¬ gateM pE (Xo 1) = Xo 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ gateM pE (Xo 1) = Xo 1`
- Docstring (verbatim): /-- `gateM_fixes_feasible` needs feasibility. -/
- **Says:** Refutes: gateM does not fix infeasible Xo 1.
- **Does NOT say:** Does not refute gateM_fixes_feasible (which requires feasibility).
- Ledger coverage (13-field claims.csv): none (wiring: pins the feasibility hypothesis)

### theorem `false_row_lt_cap` — line 434 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_row_lt_cap : ¬ rowS (gateM pE (Xo pE.cap)) 0 < pE.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ rowS (gateM pE (Xo pE.cap)) 0 < pE.cap`
- Docstring (verbatim): /-- The capacity bound of `gateM_feasible` is attained: it cannot be strict. -/
- **Says:** Refutes: the capacity bound is attained at the boundary, so it cannot be strict.
- **Does NOT say:** It does not say rows can exceed cap.
- Ledger coverage (13-field claims.csv): none (wiring: pins non-strictness of the ≤ cap bound)

### theorem `false_le_reversed` — line 438 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_le_reversed : ¬ Xo 1 0 1 ≤ gateM pE (Xo 1) 0 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ Xo 1 0 1 ≤ gateM pE (Xo 1) 0 1`
- Docstring (verbatim): /-- The gate really shrinks: `X ≤ gateM X` fails. -/
- **Says:** Refutes: X ≤ gateM X fails (the gate shrinks).
- **Does NOT say:** Does not refute gateM_le_input (the direction proved is gateM ≤ X).
- Ledger coverage (13-field claims.csv): none (wiring: pins the direction of gateM_le_input)

### theorem `appliedFactor_Xo_zero` — line 444 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem appliedFactor_Xo_zero : appliedFactor pE (Xo 0) 0 1 = 1
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `appliedFactor pE (Xo 0) 0 1 = 1`
- **Says:** At Xo 0 the gate is off and appliedFactor = 1.
- **Does NOT say:** By computation at pE only.
- Ledger coverage (13-field claims.csv): none

### theorem `false_diff_without_equal_rows` — line 454 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_diff_without_equal_rows :
    ¬ (gateM pE (Xo 0) 0 1 - gateM pE (Xo 1) 0 1 =
      (Xo 0 0 1 - Xo 1 0 1) * appliedFactor pE (Xo 0) 0 1)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ (gateM pE (Xo 0) 0 1 - gateM pE (Xo 1) 0 1 =
      (Xo 0 0 1 - Xo 1 0 1) * appliedFactor pE (Xo 0) 0 1)`
- Docstring (verbatim): /-- The equal-row-sum hypothesis of `gateM_sub_of_rowSum_eq` is needed. -/
- **Says:** Refutes: the equal-row-sum hypothesis of gateM_sub_of_rowSum_eq is needed.
- **Does NOT say:** Does not refute the theorem itself.
- Ledger coverage (13-field claims.csv): none (wiring: pins the equal-row-sum hypothesis)

### theorem `false_kernel_lower_no_hyp` — line 465 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_kernel_lower_no_hyp :
    ¬ (1 * rowS (Xo 1) 0 ≤ ∑ j, kernelM pE (Xo 1) 0 j)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ (1 * rowS (Xo 1) 0 ≤ ∑ j, kernelM pE (Xo 1) 0 j)`
- Docstring (verbatim): /-- `kernel_row_lower` needs its scale hypothesis (`ℓ = 1`). -/
- **Says:** Refutes: kernel_row_lower needs its ℓ ≤ scale hypothesis (ℓ = 1 fails).
- **Does NOT say:** Does not refute the theorem with the hypothesis.
- Ledger coverage (13-field claims.csv): none (wiring: pins the ℓ hypothesis)

### def `Xn` — line 473 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def Xn : Fin 2 → Fin 2 → ℝ
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Fin 2 → Fin 2 → ℝ`
- Docstring (verbatim): /-- A nonsymmetric matrix with row sums `≤ cap`. -/
- **Says:** Non-symmetric two-node matrix with a single 1/10 entry (witness).
- **Does NOT say:** Not an engine state.
- Ledger coverage (13-field claims.csv): none

### theorem `Xn_nonneg` — line 475 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem Xn_nonneg (i j : Fin 2) : 0 ≤ Xn i j
```
- Binders (heuristic split, verbatim substrings): (i j : Fin 2)
- Conclusion (heuristic split, verbatim substring): `0 ≤ Xn i j`
- **Says:** Xn is nonnegative.
- **Does NOT say:** By definition.
- Ledger coverage (13-field claims.csv): none

### theorem `not_gateOn_Xn` — line 478 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem not_gateOn_Xn : ¬ GateOnX pE Xn
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ GateOnX pE Xn`
- **Says:** The gate does not fire on Xn at pE.
- **Does NOT say:** By computation only.
- Ledger coverage (13-field claims.csv): none

### theorem `false_gateM_symm_no_hs` — line 484 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_gateM_symm_no_hs : ¬ gateM pE Xn 0 1 = gateM pE Xn 1 0
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ gateM pE Xn 0 1 = gateM pE Xn 1 0`
- Docstring (verbatim): /-- `gateM_symm` needs symmetry of the input. -/
- **Says:** Refutes: the gate does not repair asymmetry (gateM pE Xn 0 1 ≠ gateM pE Xn 1 0).
- **Does NOT say:** Does not refute gateM_symm (which assumes input symmetry).
- Ledger coverage (13-field claims.csv): none (wiring: pins the input-symmetry hypothesis)

### def `pB` — line 493 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def pB : Params
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Params`
- Docstring (verbatim): /-- Parameters whose guard threshold `(gapA - gapDelta)/gapQ = 1` differs from `cap = 1/2`
(`EngineGate` fails: `link`). -/
- **Says:** Parameters whose guard threshold (gapA − gapDelta)/gapQ = 1 differs from cap = 1/2 (EngineGate fails: link).
- **Does NOT say:** Not engine parameters.
- Ledger coverage (13-field claims.csv): none

### theorem `false_gateM_feasible_no_link` — line 496 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_gateM_feasible_no_link : ¬ rowS (gateM pB (Xo (3 / 4))) 0 ≤ pB.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ rowS (gateM pB (Xo (3 / 4))) 0 ≤ pB.cap`
- Docstring (verbatim): /-- `gateM_feasible` needs the link `cap · gapQ = gapA - gapDelta` of `EngineGate`. -/
- **Says:** Refutes: gateM_feasible needs the link (at pB row 3/4 exceeds cap = 1/2).
- **Does NOT say:** Does not refute gateM_feasible (which carries EngineGate).
- Ledger coverage (13-field claims.csv): none (wiring: pins EngineGate.link)

### theorem `false_stepM_row_no_link` — line 509 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_stepM_row_no_link :
    ¬ ∑ j, stepM pB (Xo 75) (fun _ _ => (0 : ℝ)) 0 j ≤ pB.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ ∑ j, stepM pB (Xo 75) (fun _ _ => (0 : ℝ)) 0 j ≤ pB.cap`
- Docstring (verbatim): /-- `stepM_row_le_cap` needs `EngineGate`: at `pB` (guard threshold `1`, `cap = 1/2`) the
engine step from drive `Xo 75`, `B = 0` (proposal `Xo (3/4)`) is not gated and its row sum
`3/4` exceeds `cap`. -/
- **Says:** Refutes: stepM_row_le_cap needs EngineGate (at pB the step from drive Xo 75, B = 0 is ungated with row 3/4 > 1/2).
- **Does NOT say:** Does not refute stepM_row_le_cap.
- Ledger coverage (13-field claims.csv): none (wiring: pins EngineGate for the step-level bound)

### def `pN` — line 525 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
def pN : Params
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `Params`
- Docstring (verbatim): /-- Negative `ε` (cap `1`, `ε = -1/2`): the kernel row sum exceeds `cap`. -/
- **Says:** Negative-ε parameters (cap 1, ε = −1/2).
- **Does NOT say:** Not engine parameters (engine ε = 10⁻¹² > 0).
- Ledger coverage (13-field claims.csv): none

### theorem `false_kernel_row_no_eps` — line 528 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem false_kernel_row_no_eps : ¬ ∑ j, kernelM pN (Xo (3 / 2)) 0 j ≤ pN.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ ∑ j, kernelM pN (Xo (3 / 2)) 0 j ≤ pN.cap`
- Docstring (verbatim): /-- `kernel_row_le_cap` needs `0 ≤ ε`; no claim is made for `ε < 0`. -/
- **Says:** Refutes: kernel_row_le_cap needs 0 ≤ ε (at pN the kernel row exceeds cap).
- **Does NOT say:** No claim is made for ε < 0 anywhere.
- Ledger coverage (13-field claims.csv): none (wiring: pins the 0 ≤ ε scope)

### theorem `witness_gate_active` — line 535 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem witness_gate_active :
    EngineGate pE ∧ GateOnX pE (Xo 1) ∧ gateM pE (Xo 1) ≠ Xo 1 ∧
      ∀ i, rowS (gateM pE (Xo 1)) i < pE.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `EngineGate pE ∧ GateOnX pE (Xo 1) ∧ gateM pE (Xo 1) ≠ Xo 1 ∧
      ∀ i, rowS (gateM pE (Xo 1)) i < pE.cap`
- Docstring (verbatim): /-- Non-vacuity: the gate fires on `Xo 1` at `pE`, changes it, and the output is strictly below
`cap`. -/
- **Says:** Non-vacuity: at pE the gate fires on Xo 1, changes it, and the output row is strictly below cap.
- **Does NOT say:** Not a statement about engine trajectories.
- Ledger coverage (13-field claims.csv): none

### theorem `witness_gate_inactive` — line 545 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem witness_gate_inactive :
    ¬ GateOnX pE (Xo (1 / 2)) ∧ gateM pE (Xo (1 / 2)) = Xo (1 / 2)
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `¬ GateOnX pE (Xo (1 / 2)) ∧ gateM pE (Xo (1 / 2)) = Xo (1 / 2)`
- Docstring (verbatim): /-- Non-vacuity: the gate is off on `Xo (1/2)` at `pE` and leaves it fixed. -/
- **Says:** Non-vacuity: at pE the gate is off on Xo (1/2) and leaves it fixed.
- **Does NOT say:** As above.
- Ledger coverage (13-field claims.csv): none

### theorem `witness_stepM_active` — line 555 (from JSON)
- Modifiers: none; end rule: :=; quote verified: True (comment-blanked).
```lean
theorem witness_stepM_active :
    symM pE (Xo 100) (fun _ _ => (0 : ℝ)) = Xo 1 ∧
    stepM pE (Xo 100) (fun _ _ => (0 : ℝ)) ≠ symM pE (Xo 100) (fun _ _ => (0 : ℝ)) ∧
    ∀ i, ∑ j, stepM pE (Xo 100) (fun _ _ => (0 : ℝ)) i j < pE.cap
```
- Binders (heuristic split, verbatim substrings): (none)
- Conclusion (heuristic split, verbatim substring): `symM pE (Xo 100) (fun _ _ => (0 : ℝ)) = Xo 1 ∧
    stepM pE (Xo 100) (fun _ _ => (0 : ℝ)) ≠ symM pE (Xo 100) (fun _ _ => (0 : ℝ)) ∧
    ∀ i, ∑ j, stepM pE (Xo 100) (fun _ _ => (0 : ℝ)) i j < pE.cap`
- Docstring (verbatim): /-- Non-vacuity for the `stepM` bridge: drive `Xo 100` from `B = 0` gives the proposal `Xo 1`
(`dt = 1/100`), the gate fires, and the step output differs from the proposal and is `< cap`. -/
- **Says:** Non-vacuity for the step bridge: drive Xo 100 from B = 0 gives proposal Xo 1 (dt = 1/100); the gate fires; the step output differs from the proposal and has rows < cap.
- **Does NOT say:** As above; not an engine state.
- Ledger coverage (13-field claims.csv): none

