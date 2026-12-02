import AIEFGateCore.A1ComposedStep
import Mathlib.Analysis.Real.Pi.Bounds
set_option autoImplicit false
namespace AIEFGate.A1M07CrossingFixture
open AIEFGate AIEFGate.A1ComposedStep AIEFGate.EngineWitness AIEFGate.WeightUpdate AIEFGate.Capacity
noncomputable section
def cfg : Config (Fin 3) := ⟨1/2, fun _ => 1, 0⟩
def state : EngineState (Fin 3) 1 :=
  ⟨fun _ => 2 * Real.pi - 1/200, fun _ _ => 2 * Real.pi - 1/200,
   fun _ _ => 0, fun _ _ => 0⟩
theorem initial_theta_range (i : Fin 3) :
    0 ≤ state.theta i ∧ state.theta i < 2 * Real.pi := by
  change 0 ≤ 2 * Real.pi - 1/200 ∧ 2 * Real.pi - 1/200 < 2 * Real.pi
  constructor <;> linarith [Real.pi_gt_three]
theorem initial_weights_good : Good pE state.weights := by
  change Good pE (fun _ _ : Fin 3 => (0 : ℝ))
  refine ⟨fun _ _ => le_rfl, fun _ _ => rfl, fun _ => rfl, fun i => ?_⟩
  simp [rowS]; norm_num [pE]
theorem initial_coherence_unit (i j : Fin 3) : ‖state.coherence i j‖ ≤ 1 := by simp [state]
theorem initial_history_consistent (k : Fin 2) : state.history k = state.theta := by rfl
#print axioms initial_theta_range
#print axioms initial_weights_good
#print axioms initial_coherence_unit
#print axioms initial_history_consistent
end
end AIEFGate.A1M07CrossingFixture
