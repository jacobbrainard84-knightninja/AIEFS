import AIEFGateCore.A1ComposedStep
/-! Unchanged consumer for the original and S01/S02 copied composed definitions.
S01 needs current equal to delayed phase to erase the added self-coupling.
The transpose identity uses structural symmetry of stepM. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1SurvivorPins
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem restricted_phase_pin (c : Config V) (s : EngineState V d)
    (hself : ∀ i, oldest s i = s.theta i) (i : V) :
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
    by_cases h : i = j
    · subst j
      simp [hself i]
    · simp [h]

#print axioms restricted_phase_pin
end
end AIEFGate.A1SurvivorPins
