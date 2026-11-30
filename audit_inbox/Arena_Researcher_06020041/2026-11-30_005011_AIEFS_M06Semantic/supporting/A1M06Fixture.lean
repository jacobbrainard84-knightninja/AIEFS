import AIEFGateCore.A1ComposedStep
set_option autoImplicit false
namespace AIEFGate.A1M06Fixture
open AIEFGate.A1ComposedStep
noncomputable section
def theta : Fin 3 → ℝ := ![0, Real.pi / 2, Real.pi]
def delayed : Fin 3 → ℝ := ![Real.pi / 2, 0, Real.pi]
def omega : Fin 3 → ℝ := ![0, 0, 1]
def initialB : Fin 3 → Fin 3 → ℝ :=
  ![![0, 1/4, 1/10], ![1/4, 0, 1/5], ![1/10, 1/5, 0]]
def cfg : Config (Fin 3) := ⟨1/2, omega, Real.pi⟩
def state : EngineState (Fin 3) 1 := ⟨theta, ![delayed, theta], fun _ _ => 0, initialB⟩
end
end AIEFGate.A1M06Fixture
