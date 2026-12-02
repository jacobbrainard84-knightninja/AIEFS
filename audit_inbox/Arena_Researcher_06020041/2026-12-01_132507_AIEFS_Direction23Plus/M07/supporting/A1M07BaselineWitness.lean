import AIEFGateCore.A1M07CrossingFixture
set_option autoImplicit false
namespace AIEFGate.A1M07BaselineWitness
open AIEFGate AIEFGate.A1ComposedStep AIEFGate.A1M07CrossingFixture
noncomputable section
theorem baseline_range : (engineStep cfg state).theta 0 < 2 * Real.pi := by
  change AIEFGate.Phase.wrapPhase (phaseLift cfg state 0) < 2 * Real.pi
  exact (AIEFGate.WrapBridge.wrapPhase_mem_Ico _).2
#print axioms baseline_range
end
end AIEFGate.A1M07BaselineWitness
