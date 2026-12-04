import AIEFGateCore.A1ProbeCoherence

/-! Local isolated phase mutations at the exact-real Fin 3 probe.
These are not mutations of the Python engine or of main. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1SemanticMutants
open AIEFGate AIEFGate.EngineWitness AIEFGate.A1ComposedStep
open AIEFGate.A1ExactProbe
noncomputable section

def oldBPhaseLift (i : Fin 3) : ℝ :=
  state.theta i + pE.dt * (cfg.omega i + ∑ j, state.weights i j *
    Real.sin (oldest state j - state.theta i))

def newestPhaseLift (i : Fin 3) : ℝ :=
  state.theta i + pE.dt * (cfg.omega i + ∑ j, weightsNext cfg state i j *
    Real.sin (state.history ⟨1, by decide⟩ j - state.theta i))
end
end AIEFGate.A1SemanticMutants
