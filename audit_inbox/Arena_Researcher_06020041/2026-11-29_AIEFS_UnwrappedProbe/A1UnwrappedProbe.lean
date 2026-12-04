import AIEFGateCore.A1UnwrappedMutant
import Mathlib.Analysis.Real.Pi.Bounds
/-! Exact-real M07 crossing witness; Fin 3 is not an engine initialization proof. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1UnwrappedProbe
open AIEFGate AIEFGate.EngineWitness AIEFGate.A1ComposedStep AIEFGate.A1UnwrappedMutant
open AIEFGate.WeightUpdate AIEFGate.Capacity
noncomputable section

def crossingCfg : Config (Fin 3) := ⟨1/2, fun _ => 1, 0⟩
def crossingState : EngineState (Fin 3) 1 :=
  ⟨fun _ => 2 * Real.pi - 1/200, fun _ _ => 2 * Real.pi - 1/200,
   fun _ _ => 0, fun _ _ => 0⟩

theorem initial_theta_range (i : Fin 3) :
    0 ≤ crossingState.theta i ∧ crossingState.theta i < 2 * Real.pi := by
  change 0 ≤ 2 * Real.pi - 1/200 ∧ 2 * Real.pi - 1/200 < 2 * Real.pi
  constructor <;> linarith [Real.pi_gt_three]

theorem initial_weights_good : Good pE crossingState.weights := by
  change Good pE (fun _ _ : Fin 3 => (0 : ℝ))
  refine ⟨fun _ _ => le_rfl, fun _ _ => rfl, fun _ => rfl, fun i => ?_⟩
  simp [rowS]; norm_num [pE]

theorem initial_coherence_unit (i j : Fin 3) : ‖crossingState.coherence i j‖ ≤ 1 := by
  simp [crossingState]

theorem initial_history_consistent (k : Fin 2) :
    crossingState.history k = crossingState.theta := by rfl

theorem unwrapped_crossing :
    (unwrappedEngineStep crossingCfg crossingState).theta 0 = 2 * Real.pi + 1/200 := by
  change phaseLift crossingCfg crossingState 0 = _
  unfold phaseLift
  simp [crossingCfg, crossingState, oldest, pE]
  ring

theorem M07_range_failure :
    ¬ (unwrappedEngineStep crossingCfg crossingState).theta 0 < 2 * Real.pi := by
  rw [unwrapped_crossing]
  linarith

theorem M07_full_step_difference :
    unwrappedEngineStep crossingCfg crossingState ≠ engineStep crossingCfg crossingState := by
  intro h
  have heq := congrArg (fun x : EngineState (Fin 3) 1 => x.theta 0) h
  have hbase := (phase_next_range crossingCfg crossingState 0).2
  rw [← heq] at hbase
  exact M07_range_failure hbase

#print axioms initial_theta_range
#print axioms initial_weights_good
#print axioms initial_coherence_unit
#print axioms initial_history_consistent
#print axioms unwrapped_crossing
#print axioms M07_range_failure
#print axioms M07_full_step_difference
end
end AIEFGate.A1UnwrappedProbe
