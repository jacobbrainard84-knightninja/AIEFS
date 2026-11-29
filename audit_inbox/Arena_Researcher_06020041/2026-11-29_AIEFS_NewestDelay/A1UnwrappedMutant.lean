import AIEFGateCore.A1ComposedStep
/-! Local composed-step variant that omits only the output phase wrap.
Exact-real model; no modified engine or main file. -/
set_option autoImplicit false
namespace AIEFGate.A1UnwrappedMutant
open AIEFGate.History AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def unwrappedEngineStep (c : Config V) (s : EngineState V d) : EngineState V d :=
  let nextTheta := phaseLift c s
  ⟨nextTheta, shiftAppend d s.history nextTheta, coherenceNext c s, weightsNext c s⟩
end
end AIEFGate.A1UnwrappedMutant
