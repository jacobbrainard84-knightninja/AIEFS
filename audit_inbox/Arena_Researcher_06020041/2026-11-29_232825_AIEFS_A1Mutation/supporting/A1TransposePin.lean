import AIEFGateCore.A1ComposedStep
/-! Same unchanged phase-lift statement against the original and transpose
mutation. The actual post-update B is symmetric because stepM is symmetric. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1TransposePin
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem transpose_phase_pin (c : Config V) (s : EngineState V d) (i : V) :
    phaseLift c s i = s.theta i + pE.dt * (c.omega i + ∑ j, weightsNext c s i j *
      Real.sin (oldest s j - s.theta i)) := by
  first
  | rfl
  |
    unfold phaseLift
    congr 2
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    have hs : weightsNext c s j i = weightsNext c s i j := by
      exact stepM_symm pE _ _ j i
    rw [hs]

#print axioms transpose_phase_pin
end
end AIEFGate.A1TransposePin
