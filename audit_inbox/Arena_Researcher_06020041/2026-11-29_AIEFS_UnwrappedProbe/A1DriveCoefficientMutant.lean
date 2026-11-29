import AIEFGateCore.A1ExactProbe
/-! Local M12 composed-step variant: eta*R-mu instead of (eta+mu)*R-mu.
No modification of the locked engine or pinned main. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1DriveCoefficientMutant
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness
open AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep AIEFGate.Phase AIEFGate.History
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def weakDrive (c : Config V) (s : EngineState V d) (i j : V) : ℝ :=
  (1/25) * reported (coherenceNext c s) i j - 3/100

def weakWeights (c : Config V) (s : EngineState V d) : V → V → ℝ :=
  stepM pE (weakDrive c s) s.weights

def weakEngineStep (c : Config V) (s : EngineState V d) : EngineState V d :=
  let b := weakWeights c s
  let nextTheta := fun i => wrapPhase (s.theta i + pE.dt * (c.omega i +
    ∑ j, b i j * Real.sin (oldest s j - s.theta i)))
  ⟨nextTheta, shiftAppend d s.history nextTheta, coherenceNext c s, b⟩
end
end AIEFGate.A1DriveCoefficientMutant
