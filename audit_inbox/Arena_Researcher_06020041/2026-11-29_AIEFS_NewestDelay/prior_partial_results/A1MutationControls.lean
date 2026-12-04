import AIEFGateCore.A1MutantControlProducer
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1MutationControls
open AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem S01_survives (B : V → V → ℝ) (h : V → ℝ) (s : EngineState V d)
    (hs : ∀ i, oldest s i = s.theta i) (i : V) :
    coupling (diagonalMutation B h) s i = coupling B s i := by
  unfold coupling
  apply Finset.sum_congr rfl
  intro j hj
  by_cases e : i = j
  · subst j
    simp [diagonalMutation, hs i]
  · simp [diagonalMutation, e]

theorem S02_survives (B : V → V → ℝ) (s : EngineState V d)
    (hB : ∀ i j, B i j = B j i) (i : V) :
    coupling (fun i j => B j i) s i = coupling B s i := by
  unfold coupling
  apply Finset.sum_congr rfl
  intro j hj
  rw [hB i j]

/-- Counterexample to the drive bound if arbitrary feedback replaces reported R. -/
theorem false_arbitrary_feedback_bound :
    ¬ ∀ r : ℝ, (1/25 + 3/100 : ℝ) * r - 3/100 ≤ 1/25 := by
  intro h
  have hh := h 2
  norm_num at hh

#print axioms S01_survives
#print axioms S02_survives
#print axioms false_arbitrary_feedback_bound
end
end AIEFGate.A1MutationControls
