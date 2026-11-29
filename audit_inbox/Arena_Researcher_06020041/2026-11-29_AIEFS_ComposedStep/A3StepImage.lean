import AIEFGateCore.A3ReachableGate

/-! One-step image certificate for the exact-real A3 witness at `pE`. Both
predecessors satisfy the matrix structural and row-capacity constraints and
use the same admissible symmetric drive as the witness. This is not a proof
that the drive is realized by a coherence EMA, or that the predecessors are
reachable from the engine initialization, and it says nothing about floats. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3StepImage
open AIEFGate AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness
open AIEFGate.A3ReachableGate
noncomputable section

def predecessor (X : Fin 3 → Fin 3 → ℝ) (i j : Fin 3) : ℝ :=
  if i = j then 0 else (X i j - pE.dt * D i j) / (1 - pE.γ * pE.dt)

theorem predecessors_feasible :
    (∀ i j, 0 ≤ predecessor B i j ∧ predecessor B i j = predecessor B j i ∧
      0 ≤ predecessor B' i j ∧ predecessor B' i j = predecessor B' j i) ∧
    (∀ i, predecessor B i i = 0 ∧ predecessor B' i i = 0 ∧
      rowS (predecessor B) i ≤ pE.cap ∧ rowS (predecessor B') i ≤ pE.cap) := by
  constructor
  · intro i j
    fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
        predecessor, B, B', D, R, pE]
  · intro i
    fin_cases i <;>
      norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
        rowS, predecessor, B, B', D, R, pE, Fin.sum_univ_three]
    all_goals norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
      show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]
    all_goals split_ifs <;> norm_num

theorem predecessor_proposal : symM pE D (predecessor B) = B ∧
    symM pE D (predecessor B') = B' := by
  constructor <;> funext i j <;> fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
      symM, clipM, preM, predecessor, B, B', D, R, pE]

theorem predecessors_gate_off : ¬ GateOnM pE D (predecessor B) ∧
    ¬ GateOnM pE D (predecessor B') := by
  constructor
  · change ¬ GateOnX pE (symM pE D (predecessor B))
    rw [predecessor_proposal.1, gateOnX_iff pE engineGate_pE]
    push Not
    exact fun i => (witness_feasible.2 i).2.2.1
  · change ¬ GateOnX pE (symM pE D (predecessor B'))
    rw [predecessor_proposal.2, gateOnX_iff pE engineGate_pE]
    push Not
    exact fun i => (witness_feasible.2 i).2.2.2

/-- The two candidate states are each the exact `stepM` image of a feasible
predecessor under the same `D`. This is not a multi-step reachability claim. -/
theorem witness_step_images : stepM pE D (predecessor B) = B ∧
    stepM pE D (predecessor B') = B' := by
  constructor
  · funext i j
    simp only [stepM, if_neg predecessors_gate_off.1]
    exact congrFun (congrFun predecessor_proposal.1 i) j
  · funext i j
    simp only [stepM, if_neg predecessors_gate_off.2]
    exact congrFun (congrFun predecessor_proposal.2 i) j

#print axioms predecessors_feasible
#print axioms predecessor_proposal
#print axioms predecessors_gate_off
#print axioms witness_step_images
end
end AIEFGate.A3StepImage
