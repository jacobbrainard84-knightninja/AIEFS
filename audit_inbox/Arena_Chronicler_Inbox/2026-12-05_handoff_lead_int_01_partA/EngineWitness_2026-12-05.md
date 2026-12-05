# Part A — `EngineWitness.lean` (14 top-level declarations, 0 private)

- **Subject:** `main` `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/EngineWitness.lean` (243 lines)
- **Extraction:** 14 top-level `theorem`/`lemma` lines, statements quoted verbatim; **0 private** helpers
- **Ledger search:** all 13 fields of `registry/claims.csv` @ `f1ea145` (80 rows), on each declaration name, on
  `EngineWitness`, and on `nonvacuous` (`evidence_files/partA_enginewitness_search.txt`)
- **Not run:** Lean, `lake`, any axiom check, the engine.

**The headline for this file: the ledger does not mention it anywhere.** All 14 declarations return **NONE**, and
the strings `EngineWitness`, `EngineWitness.lean` and `nonvacuous` appear in no field of any of the 80 rows. This is
the (P2) non-vacuity witness — the file that shows the engine-shaped response theorem has non-empty hypothesis set
at the frozen production parameters — and nothing in `registry/claims.csv` records that it exists.

Module scope, quoted from the file's own header: "exact reals, not float64 … a K3 instance, not the 12-node engine
state; `R = 1` and `B = 8/3` are chosen inputs, not a state reached by the engine. It shows the theorem is not
vacuous for engine-shaped parameters with `ε > 0`; it does not say anything about engine trajectories."

Definitions the entries refer to (`pE` = frozen parameters as exact reals `⟨1/100, 15/1000, 19/30, 1e-12, 1, 3/2,
5/100⟩`; `driveE = (η+μ)·1 − μ = 1/25`; `BE = 8/3` on every edge; `sE = cap/(16/3 + 1e-12)`; `driveW` uses
`R = (3/7, 1, 1)`; `BW = (0, 8/3, 8/3)`; `hw = vRay 2`).

---

## 1. `engineGate_pE` — line 51

```lean
theorem engineGate_pE : EngineGate pE
```
- **Says:** the frozen production parameters, read as exact reals, satisfy the `EngineGate` hypotheses.
- **Does NOT say:** nothing about whether any run of the engine reaches the states used below; it is a property of
  the parameter tuple alone.
- **Ledger:** **NONE** (13-field search). **Proposal:** **NOTE ONLY** (supporting fact for §8/§14).

## 2. `prop_BE` — line 54

```lean
theorem prop_BE : prop pE driveE BE = fun _ => 8 / 3
```
- **Says:** at the base state `B = 8/3` the proposed update sits at `8/3` on every edge, i.e. `B = drive/γ` is the
  fixed point of the unclipped update and the clip is inactive.
- **Does NOT say:** nothing about stability of that fixed point, and `8/3` is an input, not an engine-visited state.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 3. `sE_lt_one` — line 59

```lean
theorem sE_lt_one : sE < 1
```
- **Says:** the binding scale at the base state is strictly below 1, so the gate is not merely nominal — the
  capacity step actually multiplies by something smaller than one.
- **Does NOT say:** only the strict inequality; no magnitude and no claim about scales at other states.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 4. `sc_BE` — line 62

```lean
theorem sc_BE (i : Fin 3) : sc pE G3 (prop pE driveE BE) i = sE
```
- **Says:** at the base state every node's endpoint scale equals the single value `sE` (K3 with `R = 1` is
  symmetric).
- **Does NOT say:** nothing for states away from `BE`; symmetry is an accident of `R = 1`, not a theorem.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 5. `gateOn_BE` — line 68

```lean
theorem gateOn_BE : GateOn pE G3 (prop pE driveE BE)
```
- **Says:** the gate test fires at the base state, so the witness exercises the *gated* branch, not the identity
  branch.
- **Does NOT say:** nothing about how often the gate fires along a trajectory.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 6. `clip_BE` — line 71

```lean
theorem clip_BE : ∀ e, vRay 2 e ≠ 0 →
    0 ≤ pre pE driveE BE e ∧ 0 ≤ pre pE driveE (BE + (1 / 10 : ℝ) • vRay 2) e
```
- **Says:** on the edges where the perturbation direction is non-zero, the pre-clip value stays non-negative on both
  the base and the perturbed state, so `max 0 ·` does not bind there.
- **Does NOT say:** nothing on the edges where `vRay 2 e = 0` (excluded by the hypothesis), and no claim that
  clipping never binds anywhere.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 7. `hc1_BE` — line 81

```lean
theorem hc1_BE : IsCtrl pE G3 (prop pE driveE (BE + (1 / 10 : ℝ) • vRay 2)) (ctrlPlus 2)
```
- **Says:** the explicit controller `ctrlPlus 2` is a valid controller assignment on the perturbed state (it picks an
  endpoint that attains the endpoint minimum).
- **Does NOT say:** nothing about the base state's controller or about uniqueness of the choice.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 8. `engine_nonvacuous` — line 108

```lean
theorem engine_nonvacuous :
    EngineGate pE ∧ 0 < pE.ε ∧ GateOn pE G3 (prop pE driveE BE) ∧ sE < 1 ∧
    (∀ e, vRay 2 e ≠ 0 → 0 ≤ pre pE driveE BE e ∧ 0 ≤ pre pE driveE (BE + (1 / 10 : ℝ) • vRay 2) e) ∧
    InCtrlKerOn G3 (Rel (prop pE driveE BE) (vRay 2)) (ctrlPlus 2) (vRay 2) ∧
    IsCtrlOn pE G3 (Rel (prop pE driveE BE) (vRay 2)) (prop pE driveE BE) (ctrlPlus 2) ∧
    IsCtrlOn pE G3 (Rel (prop pE driveE BE) (vRay 2)) (prop pE driveE (BE + (1 / 10 : ℝ) • vRay 2)) (ctrlPlus 2) ∧
    (∀ e, branchScale pE G3 driveE BE (ctrlPlus 2) e = sE) ∧
    stepB pE G3 driveE (BE + (1 / 10 : ℝ) • vRay 2) - stepB pE G3 driveE BE =
      ((1 / 10) * (1 - 15 / 1000 * (1 / 100)) * sE) • vRay 2
```
- **Says:** every hypothesis of the engine-shaped per-edge response theorem holds jointly at production parameters
  with `ε > 0`, and the conclusion is the explicit response `stepB(B + t h) − stepB(B) = (t(1−γdt)s)•h` with
  `t = 1/10`, `h = vRay 2`, `s = sE`.
- **Does NOT say:** it is one chosen K3 state pair, not a trajectory; it does not assert the theorem is tight, nor
  that the response formula holds for other directions, other `t`, or the 12-node engine.
- **Ledger:** **NONE**. **Proposal:** **CANDIDATE NEW ROW** — draft text below.

## 9. `engine_false_no_gamma` — line 136

```lean
theorem engine_false_no_gamma :
    stepB pE G3 driveE (BE + (1 / 10 : ℝ) • vRay 2) - stepB pE G3 driveE BE ≠
      ((1 / 10) * sE) • vRay 2
```
- **Says:** the naive response `t·s·h`, with the `(1 − γ·dt)` factor dropped, is **false** at these parameters.
- **Does NOT say:** nothing about how large the error is, and nothing about other parameter regimes.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY** (it is a refutation of a formula, not an artifact).

## 10. `ctrlX_mem` — line 164

```lean
theorem ctrlX_mem : ∀ e, ctrlX e = G3.src e ∨ ctrlX e = G3.dst e
```
- **Says:** `ctrlX` is an endpoint choice on every edge.
- **Does NOT say:** nothing about whether it attains the minimum scale — that is proved separately downstream.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 11. `prop_BW` — line 167

```lean
theorem prop_BW : prop pE driveW BW = ![0, 8 / 3, 8 / 3]
```
- **Says:** on the asymmetric witness `R = (3/7, 1, 1)`, the empty edge `(0,1)` (`B = 0`, `R = 3/7`) stays at 0 and
  the other two edges sit at `8/3`.
- **Does NOT say:** nothing about dynamics; the configuration is hand-built.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 12. `prop_BW_plus` — line 170

```lean
theorem prop_BW_plus :
    prop pE driveW (BW + (1 / 10 : ℝ) • hw) =
      ![0, 8 / 3 + 19997 / 200000, 8 / 3 - 19997 / 200000]
```
- **Says:** perturbing by `t·hw` leaves edge 0 at 0 and moves the other two edges in opposite directions by the same
  amount — the asymmetry that makes the all-edge kernel condition fail.
- **Does NOT say:** nothing beyond this single perturbation and its exact value.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 13. `sc_two_le` — line 176

```lean
theorem sc_two_le (y : Fin 3 → ℝ) (h0 : incAct G3 y 0 ≤ incAct G3 y 2)
    (h1 : incAct G3 y 1 ≤ incAct G3 y 2) (p0' : 0 < incAct G3 y 0 + pE.ε)
    (p1' : 0 < incAct G3 y 1 + pE.ε) (k : Fin 3) : sc pE G3 y 2 ≤ sc pE G3 y k
```
- **Says:** if node 2 has the largest row sum among the three, its scale is the smallest — a monotonicity fact used
  to make the endpoint minimum explicit.
- **Does NOT say:** it is a three-node statement about row sums, not a general monotonicity theorem for the engine's
  12 nodes.
- **Ledger:** **NONE**. **Proposal:** **NOTE ONLY.**

## 14. `engine_rel_strictly_weaker` — line 191

```lean
theorem engine_rel_strictly_weaker :
    EngineGate pE ∧ 0 < pE.ε ∧ prop pE driveW BW 0 = 0 ∧ hw 0 = 0 ∧
    (∀ ctrl : Fin 3 → Fin 3, (∀ e, ctrl e = G3.src e ∨ ctrl e = G3.dst e) →
      ¬ InCtrlKer G3 ctrl hw) ∧
    (∀ e, hw e ≠ 0 → 0 ≤ pre pE driveW BW e ∧ 0 ≤ pre pE driveW (BW + (1 / 10 : ℝ) • hw) e) ∧
    GateOn pE G3 (prop pE driveW BW) ∧ GateOn pE G3 (prop pE driveW (BW + (1 / 10 : ℝ) • hw)) ∧
    InCtrlKerOn G3 (Rel (prop pE driveW BW) hw) ctrlX hw ∧
    IsCtrlOn pE G3 (Rel (prop pE driveW BW) hw) (prop pE driveW BW) ctrlX ∧
    IsCtrlOn pE G3 (Rel (prop pE driveW BW) hw) (prop pE driveW (BW + (1 / 10 : ℝ) • hw)) ctrlX ∧
    stepB pE G3 driveW (BW + (1 / 10 : ℝ) • hw) =
      fun e => stepB pE G3 driveW BW e +
        (1 / 10) * (1 - pE.γ * pE.dt) * branchScale pE G3 driveW BW ctrlX e * hw e
```
- **Says:** at `ε > 0` and production parameters there is a state where **no** endpoint controller satisfies the
  all-edge kernel condition `InCtrlKer`, while the branch/on-relation form (`InCtrlKerOn`, `IsCtrlOn`) holds and the
  per-edge response is explicit — so the branch theorem is strictly weaker than the all-edge one and is not vacuous
  where the all-edge version fails.
- **Does NOT say:** it shows non-implication for this witness only; it does not prove the all-edge condition is
  never satisfiable elsewhere, and nothing about engine trajectories.
- **Ledger:** **NONE**. **Proposal:** **CANDIDATE NEW ROW** — same draft as §8.

---

## Draft row (proposal only — the seats own `registry/`, and ids are theirs)

> **`claim_id` (proposed):** `LEAN-GATE-NONVACUOUS`
> **`statement` (draft):** Lean 4 (`lean/AIEFGateCore/AIEFGateCore/EngineWitness.lean`, AIEFGateCore): the hypotheses
> of the engine-shaped per-edge response theorem `stepB_add_smul_of_branch_engine_on` are jointly satisfiable at the
> frozen production parameters read as exact reals (`dt=1/100`, `γ=15/1000`, `cap=19/30`, `ε=1e-12`, `a=1`, `q=3/2`,
> `δ=5/100`) on K3 with `R=1`, `B=8/3`: the gate fires, the scale is binding (`s<1`), and the response is
> `(t(1−γdt)s)•h` with `s = cap/(16/3+1e-12)`. A second witness (`R=(3/7,1,1)`, `B=(0,8/3,8/3)`, `h=vRay 2`) shows
> every endpoint controller fails the all-edge kernel condition while the branch form holds, at `ε>0`.
> **`evidence_scope` (draft):** Formalized theorem.
> **`scope_boundary_and_caveat` (draft):** K3 instance, exact reals not float64; `R=1` and `B=8/3` are chosen
> inputs, not states reached by the engine; says nothing about engine trajectories, about the 12-node engine, or
> about any rate.
> **`supporting_artifacts` (draft):** `lean/AIEFGateCore/AIEFGateCore/EngineWitness.lean`.

I am not proposing an `artifact_status`: that is a seat decision, and this file was not built or audited here.

## Summary of this file

| Declaration | Line | Ledger | Proposal |
|---|---|---|---|
| `engineGate_pE` | 51 | NONE | NOTE ONLY |
| `prop_BE` | 54 | NONE | NOTE ONLY |
| `sE_lt_one` | 59 | NONE | NOTE ONLY |
| `sc_BE` | 62 | NONE | NOTE ONLY |
| `gateOn_BE` | 68 | NONE | NOTE ONLY |
| `clip_BE` | 71 | NONE | NOTE ONLY |
| `hc1_BE` | 81 | NONE | NOTE ONLY |
| `engine_nonvacuous` | 108 | NONE | CANDIDATE NEW ROW |
| `engine_false_no_gamma` | 136 | NONE | NOTE ONLY |
| `ctrlX_mem` | 164 | NONE | NOTE ONLY |
| `prop_BW` | 167 | NONE | NOTE ONLY |
| `prop_BW_plus` | 170 | NONE | NOTE ONLY |
| `sc_two_le` | 176 | NONE | NOTE ONLY |
| `engine_rel_strictly_weaker` | 191 | NONE | CANDIDATE NEW ROW |

Totals: SUPPORT 0 · CAVEAT ONLY 0 · NONE 14 · NOTE ONLY 12 · CANDIDATE NEW ROW 2 (one draft row).
