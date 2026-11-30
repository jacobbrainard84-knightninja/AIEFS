import AIEFGateCore.A1ComposedStep
/-! For the actual M10 candidate, F(i,j)=omega(i) with omega(0)=2.
This should compile against M10, not the baseline. -/
set_option autoImplicit false
namespace AIEFGate.A1M10FeedbackWitness
open AIEFGate.A1ComposedStep
noncomputable section
def c : Config (Fin 3) := ⟨1/2, fun _ => 2, 0⟩
def s : EngineState (Fin 3) 1 := ⟨fun _ => 0, fun _ _ => 0, fun _ _ => 0, fun _ _ => 0⟩
theorem actual_mutant_drive : driveNext c s 0 1 = 11/100 := by norm_num [driveNext, c]
theorem false_original_bound : ¬ driveNext c s 0 1 ≤ 1/25 := by
  rw [actual_mutant_drive]
  norm_num
#print axioms actual_mutant_drive
#print axioms false_original_bound
end
end AIEFGate.A1M10FeedbackWitness
