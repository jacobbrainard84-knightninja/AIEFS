import AIEFGateCore.A1ExactProbe
/-! Isolated old-coherence drive mutation; no modified engine is run. -/
set_option autoImplicit false
namespace AIEFGate.A1StaleCoherenceMutant
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness
open AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep AIEFGate.Phase AIEFGate.History
open scoped BigOperators
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def staleWeights (s : EngineState V d) : V → V → ℝ :=
  stepM pE (sourceDrive (1/25) (3/100) s.coherence) s.weights

/-- Complete local composed step with the sole changed B-drive input. -/
def staleEngineStep (c : Config V) (s : EngineState V d) : EngineState V d :=
  let b := staleWeights s
  let nextTheta := fun i => wrapPhase (s.theta i + pE.dt * (c.omega i +
    ∑ j, b i j * Real.sin (oldest s j - s.theta i)))
  ⟨nextTheta, shiftAppend d s.history nextTheta, coherenceNext c s, b⟩
end
end AIEFGate.A1StaleCoherenceMutant
