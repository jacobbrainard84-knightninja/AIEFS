import AIEFGateCore.A1ProbeCoherence
/-! Local composed-step M08: read newest history in both coherence and phase.
The queue update itself is unchanged. Not the locked engine. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1NewestDelayMutant
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep AIEFGate.Phase AIEFGate.History
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def newest (s : EngineState V d) : V → ℝ := s.history ⟨d, Nat.lt_succ_self d⟩
def newestReadState (s : EngineState V d) : EngineState V d :=
  { s with history := fun _ => newest s }
def newestCoherence (c : Config V) (s : EngineState V d) : V → V → ℂ :=
  coherenceNext c (newestReadState s)
def newestWeights (c : Config V) (s : EngineState V d) : V → V → ℝ :=
  stepM pE (sourceDrive (1/25) (3/100) (newestCoherence c s)) s.weights
def newestEngineStep (c : Config V) (s : EngineState V d) : EngineState V d :=
  let b := newestWeights c s
  let nextTheta := fun i => wrapPhase (s.theta i + pE.dt * (c.omega i +
    ∑ j, b i j * Real.sin (newest s j - s.theta i)))
  ⟨nextTheta, shiftAppend d s.history nextTheta, newestCoherence c s, b⟩
end
end AIEFGate.A1NewestDelayMutant
