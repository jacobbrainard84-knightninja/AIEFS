import AIEFGateCore.A1ComposedStep

/-! Exact-real isolated mutation controls. Not Python refinement. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1MutationControls
open AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def coupling (B : V → V → ℝ) (s : EngineState V d) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (oldest s j - s.theta i)

def diagonalMutation (B : V → V → ℝ) (h : V → ℝ) (i j : V) : ℝ :=
  if i = j then B i j + h i else B i j

end
end AIEFGate.A1MutationControls
