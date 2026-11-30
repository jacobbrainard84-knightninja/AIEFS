import AIEFGateCore.A1ComposedStep
/-! Isolated exact-real interfaces for block-order mutation tests. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1OrderSurface
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}
def M05 (c : Config V) (s : EngineState V d) (i : V) : ℝ :=
  s.theta i + pE.dt * (c.omega i + ∑ j, weightsNext c s i j *
    Real.sin (oldest s j - s.theta i))
def M06 (c : Config V) (s : EngineState V d) : V → V → ℝ :=
  stepM pE (sourceDrive (1/25) (3/100) (coherenceNext c s)) s.weights
def M08 (c : Config V) (s : EngineState V d) (i : V) : ℝ :=
  s.theta i + pE.dt * (c.omega i + ∑ j, weightsNext c s i j *
    Real.sin (s.history ⟨d, Nat.lt_succ_self d⟩ j - s.theta i))
def M09 (c : Config V) (s : EngineState V d) : V → V → ℂ :=
  coherenceStep c.alpha s.coherence 1 (oldest s)
    (fun _ i => s.theta i - oldest s i) c.omega c.tau 1
end
end AIEFGate.A1OrderSurface
