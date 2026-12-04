import AIEFGateCore.A1ComposedStep
/-! Unchanged semantic output-range pin, compiled against each candidate. -/
set_option autoImplicit false
namespace AIEFGate.A1RangeStatementPin
open AIEFGate.A1ComposedStep
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}
theorem range_pin (c : Config V) (s : EngineState V d) (i : V) :
    0 ≤ (engineStep c s).theta i ∧ (engineStep c s).theta i < 2 * Real.pi := by
  exact AIEFGate.WrapBridge.wrapPhase_mem_Ico _
#print axioms range_pin
end AIEFGate.A1RangeStatementPin
