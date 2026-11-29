import AIEFGateCore.A3ReachableGate
import AIEFGateCore.A3GateOffControl

/-! Exact-real Fin 3 dropped-hypothesis controls for A3. They do not assert that
these states are images of an engine trajectory, nor Python or float refinement. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3DroppedHypotheses
open AIEFGate AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness
open AIEFGate.A3ReachableGate AIEFGate.A3GateOffControl
noncomputable section

/-- Feasibility alone cannot replace the nonpositive-drive hypothesis. -/
theorem false_feasible_always_gate_off :
    ¬ (∀ (X : Fin 3 → Fin 3 → ℝ),
      (∀ i j, 0 ≤ X i j ∧ X i j = X j i) →
      (∀ i, X i i = 0 ∧ rowS X i ≤ pE.cap) →
      ∀ F : Fin 3 → Fin 3 → ℝ, ¬ GateOnM pE F X) := by
  intro h
  have hx : ∀ i j, 0 ≤ B i j ∧ B i j = B j i := by
    intro i j
    exact ⟨(witness_feasible.1 i j).1, (witness_feasible.1 i j).2.1⟩
  have hf : ∀ i, B i i = 0 ∧ rowS B i ≤ pE.cap := by
    intro i
    exact ⟨(witness_feasible.2 i).1, (witness_feasible.2 i).2.2.1⟩
  exact h B hx hf D witness_gate_on.1

/-- Positive drive cannot be replaced by zero and retain this gate-on witness. -/
theorem false_zero_drive_gate_on : ¬ GateOnM pE (fun _ _ : Fin 3 => 0) B := by
  apply nonpositive_drive_gate_off
  · intro i j; exact (witness_feasible.1 i j).1
  · intro i j; exact (witness_feasible.1 i j).2.1
  · intro i j; simp
  · intro i; exact (witness_feasible.2 i).2.2.1

/-- A concrete directed entry distinguishes the real min-endpoint gate from
using only its first endpoint. No locked source file is modified. -/
theorem false_row_only_gate :
    stepM pE D B 0 1 ≠ symM pE D B 0 1 * scale pE (rowM pE D B 0) := by
  rw [stepM, if_pos witness_gate_on.1]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, B, D, R,
    rowM, symM, clipM, preM, pE, scale, Fin.sum_univ_three]
  norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide, min_def]

#print axioms false_feasible_always_gate_off
#print axioms false_zero_drive_gate_on
#print axioms false_row_only_gate
end
end AIEFGate.A3DroppedHypotheses
