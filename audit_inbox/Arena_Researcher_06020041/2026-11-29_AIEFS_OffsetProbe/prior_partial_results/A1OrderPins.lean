import AIEFGateCore.A1OrderSurface
/-! Separately compiled definitional interface pins, not semantic probe proofs. -/
set_option autoImplicit false
namespace AIEFGate.A1OrderPins
open AIEFGate.A1ComposedStep AIEFGate.A1OrderSurface
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}
theorem M05_pin (c : Config V) (s : EngineState V d) (i : V) : M05 c s i = phaseLift c s i := by rfl
theorem M06_pin (c : Config V) (s : EngineState V d) : M06 c s = weightsNext c s := by rfl
theorem M08_pin (c : Config V) (s : EngineState V d) (i : V) : M08 c s i = phaseLift c s i := by rfl
theorem M09_pin (c : Config V) (s : EngineState V d) : M09 c s = coherenceNext c s := by rfl
#print axioms M05_pin
#print axioms M06_pin
#print axioms M08_pin
#print axioms M09_pin
end AIEFGate.A1OrderPins
