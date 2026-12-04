import AIEFGateCore.A1M07CrossingFixture
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1M07ActualWitness
open AIEFGate AIEFGate.EngineWitness AIEFGate.A1ComposedStep AIEFGate.A1M07CrossingFixture
noncomputable section
theorem mutant_crossing : (engineStep cfg state).theta 0 = 2 * Real.pi + 1/200 := by
  change phaseLift cfg state 0 = _
  unfold phaseLift
  simp [cfg, state, oldest, pE]
  ring
theorem mutant_out_of_range : ¬ (engineStep cfg state).theta 0 < 2 * Real.pi := by
  rw [mutant_crossing]
  linarith
#print axioms mutant_crossing
#print axioms mutant_out_of_range
end
end AIEFGate.A1M07ActualWitness
