# PART A — INVENTORY: MatrixForm (DIRECTION-02)

Written 2026-12-05 (`date -u`). Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; module blob `b527fa6a96adb413df8fcefa1f1342aa05c49996`; sha256 of the pinned file text `daa75dc828c0e621767c432ef82ef179a092a0e2e2f7ed13fc2364fc4d8c8798`.
Every `Module:NNN` line number in this file is generated from `evidence_files/d02_extraction_2c4a460.json` (DIRECTION-02 rule 1) and checked by `evidence_files/d02_check_refs.py`. Every verbatim quotation is the raw slice of the pinned blob (comment text included where present), whitespace-diffed against it by the extractor (`verified` flags in the JSON). Not a parser: binders/conclusion below are comment-blanked verbatim slices split at the last top-level `:` by a bracket heuristic; the signature block is the record.

## Counting rule (identical for all three modules; see extraction docstring)
1. Source text is the pinned blob only. 2. `--` and `/- ... -/` comments (incl. docstrings) blanked in place before matching. 3. A declaration is a line-start match of optional `@[...]` groups, optional modifiers (`private`, `protected`, `noncomputable`, `partial`), then `theorem|lemma|def|abbrev|structure|instance|example`; `private` counted by its modifier token; `namespace/section/variable/open/end` do not affect counts. 4. Signature runs from the kind keyword to the first top-level `:=` (bracket depth 0; `let`'s `:=` skipped) or top-level `where`, else the next declaration start. 5. Line numbers 1-based over the raw file, at the kind keyword.

## Counts (my extraction): 12 theorem / 0 lemma / 10 def / 1 abbrev / 0 structure / 0 instance / 0 example; private declarations 0 (listed below). Total declarations 23 = 12 theorem + 10 def + 1 abbrev (MatrixForm). Module total lines 206.

Imports: import AIEFGateCore.GateMap

Variables in scope (from JSON): line 41: `variable {V : Type*} [Fintype V] [LinearOrder V]`; line 72: `variable (p : Params)`; line 104: `omit [Fintype V] in`; line 111: `omit [Fintype V] in`; line 129: `omit [Fintype V] in`

## Assumed, not derived (quoted)
- Module docstring (scope): "Scope: exact reals; any finite linearly ordered node type (the engine has `Fin 12`); the drive is an arbitrary symmetric matrix (the engine's is `(η+μ)R − μ` with `R` symmetric). The diagonal of `B` and of the drive is arbitrary (it is overwritten by the zero diagonal). Nothing about float64."
- `p : Params` is a free variable (module-level `variable (p : Params)`); `Params`' seven fields are free reals (defined in GateMap, out of scope here). The identity `D = (η+μ)R − μ` appears only in docstrings as context; `preM` does not derive it.
- GateMap's `pre`, `prop`, `scale`, `stepB`, `GateOn`, `Graph` are imported, not re-derived here.

## Docstring numbers (labelled) and my own recompute
- `false_matrix_no_symm` docstring: "the matrix map averages `B₀₁` and `B₁₀` (`9/20`), the edge-vector map reads `B₀₁` only (`9/10`)" — **proved** (the numbers are computed inside the proof via `norm_num`; they also appear in the docstring). Arithmetic by the Integrator, not a Lean check: with `pT = ⟨1/10, 1, 1, 0, 1, 1, 0⟩`, `Bns 0 1 = 1`, zero drive: `preM 0 1 = 1 + (1/10)(0 − 1·1) = 9/10`; `preM 1 0 = 0`; `symM 0 1 = (9/10 + 0)/2 = 9/20`; row sums `9/20`; gate test `1 − 1·(9/20) = 11/20 < 0` false on both sides. Exact rational: 9/10, 9/20, 11/20 as stated ✓.
- `pT` docstring: "`dt = 1/10`, `γ = 1`, `cap = 1`, `ε = 0`, gate fires iff some row sum exceeds 1" — **both** (the def's literal tuple proves the values; the gate-fires sentence is the reading of gapA=1, gapQ=1, gapDelta=0). Arithmetic by the Integrator, not a Lean check: `1 − 1·q < 0 ⟺ q > 1` ✓.

## Declarations

### abbrev `CE` — line 35 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
abbrev CE (V : Type*) [LinearOrder V]
```
- Binders (comment-blanked verbatim substrings, heuristic split): (none)
- Conclusion (comment-blanked verbatim substring, heuristic split): `abbrev CE (V : Type*) [LinearOrder V]`
- Docstring (verbatim): /-- Unordered pairs of nodes, represented as ordered pairs `i < j`. -/
- **Says:** Notation for an unordered node pair, encoded as an ordered pair q with q.1 < q.2; the subtype of such pairs is the edge type used throughout MatrixForm.
- **Does NOT say:** The encoding is not claimed to match any edge ordering the engine uses; no proof content attaches to the abbreviation.
- Ledger coverage (13-field claims.csv): none

### def `KG` — line 37 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def KG (V : Type*) [LinearOrder V] : Graph V (CE V)
```
- Binders (comment-blanked verbatim substrings, heuristic split): (V : Type*)
- Conclusion (comment-blanked verbatim substring, heuristic split): `Graph V (CE V)`
- **Says:** The complete graph on V: edges are the CE pairs, src = first projection, dst = second projection (GateMap.Graph instance).
- **Does NOT say:** The engine contains no Graph object; this def does not assert that the engine constructs or stores an edge list of this shape.
- Ledger coverage (13-field claims.csv): none

### def `toEdge` — line 39 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def toEdge {V : Type*} [LinearOrder V] (M : V → V → ℝ) : CE V → ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): {V : Type*}; (M : V → V → ℝ)
- Conclusion (comment-blanked verbatim substring, heuristic split): `CE V → ℝ`
- **Says:** Restricts a matrix M to its upper triangle as an edge vector: toEdge M e = M e.1.1 e.1.2.
- **Does NOT say:** Lower-triangle data of a non-symmetric matrix is discarded by this map; no reconstruction claim is made.
- Ledger coverage (13-field claims.csv): none

### theorem `sum_CE` — line 43 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem sum_CE (f : V × V → ℝ) :
    ∑ e : CE V, f e.1 = ∑ a, ∑ b, if a < b then f (a, b) else 0
```
- Binders (comment-blanked verbatim substrings, heuristic split): (f : V × V → ℝ)
- Conclusion (comment-blanked verbatim substring, heuristic split): `CE V, f e.1 = ∑ a, ∑ b, if a < b then f (a, b) else 0`
- **Says:** Reindexing identity: a sum over CE pairs equals the double sum over all pairs filtered to a < b.
- **Does NOT say:** It is not a statement about any engine-side summation order or float64 accumulation.
- Ledger coverage (13-field claims.csv): none

### theorem `incAct_KG` — line 48 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem incAct_KG (x : V → V → ℝ) (i : V) :
    incAct (KG V) (toEdge x) i =
      ∑ j, ((if i < j then x i j else 0) + (if j < i then x j i else 0))
```
- Binders (comment-blanked verbatim substrings, heuristic split): (x : V → V → ℝ); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `incAct (KG V) (toEdge x) i =
      ∑ j, ((if i < j then x i j else 0) + (if j < i then x j i else 0))`
- **Says:** For the complete graph, the unsigned incidence action of toEdge x at node i equals the sum over j of the two ordered-pair contributions (i<j upper term plus j<i lower term).
- **Does NOT say:** No symmetry of x is assumed or derived here; the identity is not a model of the engine's np.sum row computation as arithmetic.
- Ledger coverage (13-field claims.csv): none

### theorem `rowSum_eq_incAct` — line 63 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem rowSum_eq_incAct (x : V → V → ℝ) (hs : ∀ i j, x i j = x j i) (hd : ∀ i, x i i = 0)
    (i : V) : ∑ j, x i j = incAct (KG V) (toEdge x) i
```
- Binders (comment-blanked verbatim substrings, heuristic split): (x : V → V → ℝ); (hs : ∀ i j, x i j = x j i); (hd : ∀ i, x i i = 0); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `∑ j, x i j = incAct (KG V) (toEdge x) i`
- Docstring (verbatim): /-- Row sum of a symmetric zero-diagonal matrix = unsigned incidence action on its edge vector. -/
- **Says:** For x symmetric with zero diagonal, the matrix row sum Σ_j x i j equals the edge-vector incidence action incAct (KG V) (toEdge x) i.
- **Does NOT say:** The identity is not claimed for non-symmetric or non-zero-diagonal x; hypotheses hs and hd are load-bearing.
- Ledger coverage (13-field claims.csv): none

### def `preM` — line 77 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def preM (D Bm : V → V → ℝ) (i j : V) : ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `ℝ`
- Docstring (verbatim): /-- Matrix pre-clip proposal `B + dt (D − γ B)` (engine `:790-794`, `D = (η+μ)R − μ`). -/
- **Says:** The matrix pre-clip proposal: Bm i j + p.dt * (D i j - p.γ * Bm i j), i.e. B + dt(D - γB) entrywise (docstring cites engine :790-794 and notes the engine's drive instance D = (η+μ)R - μ).
- **Does NOT say:** D is a free matrix parameter: the def does not derive D from (η, μ, R, coupling), does not fix D to the engine's (η+μ)R-μ, and imposes no symmetry on D or Bm.
- Ledger coverage (13-field claims.csv): none

### def `clipM` — line 81 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def clipM (D Bm : V → V → ℝ) (i j : V) : ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `ℝ`
- Docstring (verbatim): /-- Clipped matrix proposal (engine `:795`). -/
- **Says:** Entrywise clip of the proposal at zero: max (preM p D Bm i j) 0 (docstring cites engine :795).
- **Does NOT say:** The def does not state which entries of any particular step are clipped, nor that clipping commutes with symmetrisation.
- Ledger coverage (13-field claims.csv): none

### def `symM` — line 85 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def symM (D Bm : V → V → ℝ) (i j : V) : ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `ℝ`
- Docstring (verbatim): /-- Symmetrised proposal with zero diagonal (engine `:796-797`). -/
- **Says:** Symmetrised clipped proposal with zero diagonal: 0 on the diagonal, and (clipM i j + clipM j i)/2 off-diagonal (docstring cites engine :796-797). The clip is applied inside the average (clip-then-symmetrise).
- **Does NOT say:** symM is not asserted equal to the symmetrise-then-clip operator; on non-symmetric proposals the two differ, and the def does not claim otherwise.
- Ledger coverage (13-field claims.csv): none

### def `rowM` — line 89 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def rowM (D Bm : V → V → ℝ) (i : V) : ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `ℝ`
- Docstring (verbatim): /-- Row sums (engine `:803`). -/
- **Says:** Row sums of the symmetrised proposal: rowM p D Bm i = Σ_j, symM p D Bm i j (docstring cites engine :803).
- **Does NOT say:** These are pre-projection row sums; the def says nothing about row sums after the gate is applied.
- Ledger coverage (13-field claims.csv): none

### def `GateOnM` — line 93 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def GateOnM (D Bm : V → V → ℝ) : Prop
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ)
- Conclusion (comment-blanked verbatim substring, heuristic split): `Prop`
- Docstring (verbatim): /-- Matrix gate test (engine `:804-805`). -/
- **Says:** The matrix gate test: GateOnM p D Bm holds iff some row of rowM satisfies p.gapA - p.gapQ * rowM i < p.gapDelta (docstring cites engine :804-805).
- **Does NOT say:** The strict inequality is stipulated, not derived from the engine text; at exact equality the gate does not fire here, and no tolerance analogue exists in this def.
- Ledger coverage (13-field claims.csv): none

### def `stepM` — line 99 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def stepM (D Bm : V → V → ℝ) (i j : V) : ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `ℝ`
- Docstring (verbatim): /-- Matrix one-step `B` map (engine `:808-813`): gated `x_ij · min(s_i, s_j)` with zero diagonal if
the gate fires, else the symmetrised proposal. -/
- **Says:** The one-step matrix B map (docstring cites engine :808-813): if GateOnM fires, the output is symM scaled entrywise by min(scale of row i, scale of row j) with diagonal forced to 0; otherwise the output is symM unchanged.
- **Does NOT say:** stepM is not claimed to compute any float64 value, to include the engine's tolerance-based post-check, or to describe the drive computation that feeds D.
- Ledger coverage (13-field claims.csv): none

### theorem `symM_symm` — line 105 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem symM_symm (D Bm : V → V → ℝ) (i j : V) : symM p D Bm i j = symM p D Bm j i
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `symM p D Bm i j = symM p D Bm j i`
- **Says:** symM p D Bm is symmetric for every D and Bm (no hypotheses).
- **Does NOT say:** The statement is about symM only; preM of asymmetric inputs is asymmetric and nothing here claims otherwise.
- Ledger coverage (13-field claims.csv): none

### theorem `symM_diag` — line 112 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem symM_diag (D Bm : V → V → ℝ) (i : V) : symM p D Bm i i = 0
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `symM p D Bm i i = 0`
- **Says:** symM p D Bm i i = 0 for every i (the diagonal overwrite is part of the def and this theorem records it).
- **Does NOT say:** The diagonal of preM or clipM is not constrained by this theorem.
- Ledger coverage (13-field claims.csv): none

### theorem `stepM_symm` — line 116 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem stepM_symm (D Bm : V → V → ℝ) (i j : V) : stepM p D Bm i j = stepM p D Bm j i
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i j : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `stepM p D Bm i j = stepM p D Bm j i`
- Docstring (verbatim): /-- **The matrix output is symmetric.** -/
- **Says:** The stepM output is symmetric for every D and Bm (input symmetry is not assumed).
- **Does NOT say:** Output symmetry is not a claim that the engine's stored B equals stepM of any particular inputs; no input-symmetry hypothesis appears because none is needed.
- Ledger coverage (13-field claims.csv): none

### theorem `stepM_diag` — line 126 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem stepM_diag (D Bm : V → V → ℝ) (i : V) : stepM p D Bm i i = 0
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `stepM p D Bm i i = 0`
- Docstring (verbatim): /-- **The matrix output has zero diagonal.** -/
- **Says:** The stepM output has zero diagonal for every D and Bm.
- **Does NOT say:** It does not state that the diagonal is zero before the overwrite, nor anything about the engine's fill_diagonal implementation.
- Ledger coverage (13-field claims.csv): none

### theorem `toEdge_symM` — line 132 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem toEdge_symM (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i) (hB : ∀ i j, Bm i j = Bm j i) :
    toEdge (symM p D Bm) = prop p (toEdge D) (toEdge Bm)
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (hD : ∀ i j, D i j = D j i); (hB : ∀ i j, Bm i j = Bm j i)
- Conclusion (comment-blanked verbatim substring, heuristic split): `toEdge (symM p D Bm) = prop p (toEdge D) (toEdge Bm)`
- Docstring (verbatim): /-- For symmetric `B` and drive, the symmetrised matrix proposal restricted to edges is the
edge-vector proposal `prop`. -/
- **Says:** For symmetric D and Bm, the edge restriction of the symmetrised proposal equals GateMap's edge-vector clipped proposal: toEdge (symM p D Bm) = prop p (toEdge D) (toEdge Bm).
- **Does NOT say:** The identity is not claimed without the symmetry hypotheses hD and hB; for non-symmetric input the left side averages two entries while the right side reads one.
- Ledger coverage (13-field claims.csv): none

### theorem `rowM_eq_incAct` — line 139 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem rowM_eq_incAct (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) (i : V) :
    rowM p D Bm i = incAct (KG V) (prop p (toEdge D) (toEdge Bm)) i
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (hD : ∀ i j, D i j = D j i); (hB : ∀ i j, Bm i j = Bm j i); (i : V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `rowM p D Bm i = incAct (KG V) (prop p (toEdge D) (toEdge Bm)) i`
- **Says:** Under symmetric D and Bm: rowM p D Bm i = incAct (KG V) (prop p (toEdge D) (toEdge Bm)) i — the matrix row sum equals the edge-vector incidence action of the edge proposal.
- **Does NOT say:** Without hD and hB the equality is not asserted and is not generally true.
- Ledger coverage (13-field claims.csv): none

### theorem `gateOnM_iff` — line 144 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem gateOnM_iff (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) :
    GateOnM p D Bm ↔ GateOn p (KG V) (prop p (toEdge D) (toEdge Bm))
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (hD : ∀ i j, D i j = D j i); (hB : ∀ i j, Bm i j = Bm j i)
- Conclusion (comment-blanked verbatim substring, heuristic split): `GateOnM p D Bm ↔ GateOn p (KG V) (prop p (toEdge D) (toEdge Bm))`
- **Says:** Under symmetric D and Bm: the matrix gate test GateOnM holds iff the edge-vector gate test GateOn holds on prop p (toEdge D) (toEdge Bm).
- **Does NOT say:** The equivalence is not claimed without symmetry; it is not a statement about which branch the engine takes on any given float64 state.
- Ledger coverage (13-field claims.csv): none

### theorem `stepM_eq_stepB` — line 155 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem stepM_eq_stepB (D Bm : V → V → ℝ) (hD : ∀ i j, D i j = D j i)
    (hB : ∀ i j, Bm i j = Bm j i) (e : CE V) :
    stepM p D Bm e.1.1 e.1.2 = stepB p (KG V) (toEdge D) (toEdge Bm) e
```
- Binders (comment-blanked verbatim substrings, heuristic split): (D Bm : V → V → ℝ); (hD : ∀ i j, D i j = D j i); (hB : ∀ i j, Bm i j = Bm j i); (e : CE V)
- Conclusion (comment-blanked verbatim substring, heuristic split): `stepM p D Bm e.1.1 e.1.2 = stepB p (KG V) (toEdge D) (toEdge Bm) e`
- Docstring (verbatim): /-- **(P2) Matrix form = edge-vector form.** For symmetric `B` and symmetric drive `D`, the engine's
matrix one-step map, read on any edge `i < j`, equals the edge-vector `stepB` on the complete graph
with edge-vector inputs `toEdge D`, `toEdge B`. With `stepM_symm` and `stepM_diag` this determines
the
whole matrix output. -/
- **Says:** (P2) Main identity: for symmetric D and Bm, the matrix step read on any edge e = (i, j) with i < j equals the edge-vector step: stepM p D Bm e.1.1 e.1.2 = stepB p (KG V) (toEdge D) (toEdge Bm) e. With stepM_symm and stepM_diag the whole matrix output is determined (as the docstring records).
- **Does NOT say:** The identity is not claimed for non-symmetric inputs, not claimed for float64 arithmetic, and does not itself state the whole-matrix corollary (that corollary lives in the docstring and in the two symmetry theorems).
- Ledger coverage (13-field claims.csv): none

### def `pT` — line 173 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def pT : Params
```
- Binders (comment-blanked verbatim substrings, heuristic split): (none)
- Conclusion (comment-blanked verbatim substring, heuristic split): `Params`
- Docstring (verbatim): /-- Concrete parameters for the negative control (`p0` of `RedTeam`: `dt = 1/10`, `γ = 1`,
`cap = 1`, `ε = 0`, gate fires iff some row sum exceeds 1). -/
- **Says:** Concrete parameter tuple for the negative control: dt = 1/10, γ = 1, cap = 1, ε = 0, gapA = 1, gapQ = 1, gapDelta = 0 (docstring: gate fires iff some row sum exceeds 1).
- **Does NOT say:** These are not engine parameters (the engine runs dt = 1/100, γ = 3/200, cap = 19/30, ε = 10⁻¹²); the def does not describe the frozen configuration.
- Ledger coverage (13-field claims.csv): none

### def `Bns` — line 176 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
def Bns : Fin 2 → Fin 2 → ℝ
```
- Binders (comment-blanked verbatim substrings, heuristic split): (none)
- Conclusion (comment-blanked verbatim substring, heuristic split): `Fin 2 → Fin 2 → ℝ`
- Docstring (verbatim): /-- A non-symmetric `B` on two nodes: `B₀₁ = 1`, `B₁₀ = 0`. -/
- **Says:** A non-symmetric two-node matrix: entry (0,1) = 1, (1,0) = 0.
- **Does NOT say:** Bns is not an engine state; the engine's stored B is kept symmetric by construction (:796).
- Ledger coverage (13-field claims.csv): none

### theorem `false_matrix_no_symm` — line 181 (from JSON)
- Modifiers: none; signature end rule: :=; quote verified: True (comment-blanked).
- Verbatim signature (raw pinned slice):
```lean
theorem false_matrix_no_symm : ¬ ∀ (D Bm : Fin 2 → Fin 2 → ℝ) (e : CE (Fin 2)),
    stepM pT D Bm e.1.1 e.1.2 = stepB pT (KG (Fin 2)) (toEdge D) (toEdge Bm) e
```
- Binders (comment-blanked verbatim substrings, heuristic split): (none)
- Conclusion (comment-blanked verbatim substring, heuristic split): `¬ ∀ (D Bm : Fin 2 → Fin 2 → ℝ) (e : CE (Fin 2)),
    stepM pT D Bm e.1.1 e.1.2 = stepB pT (KG (Fin 2)) (toEdge D) (toEdge Bm) e`
- Docstring (verbatim): /-- **The symmetry hypotheses of `stepM_eq_stepB` are needed.** For the non-symmetric `Bns` (zero
drive) the matrix map averages `B₀₁` and `B₁₀` (`9/20`), the edge-vector map reads `B₀₁` only
(`9/10`); the gate is off in both. -/
- **Says:** Refutes the hypothesis-free version of the identity: for Bns with zero drive the matrix map averages the two directions (9/20) while the edge-vector map reads the upper entry only (9/10), and the gate is off on both sides; so the symmetry hypotheses of stepM_eq_stepB are needed.
- **Does NOT say:** It does not refute stepM_eq_stepB itself (which carries hD and hB), and it does not claim that any engine trajectory contains a non-symmetric B.
- Ledger coverage (13-field claims.csv): none (wiring: pins the hD/hB hypotheses of stepM_eq_stepB; wrong-variant = dropping symmetry)

