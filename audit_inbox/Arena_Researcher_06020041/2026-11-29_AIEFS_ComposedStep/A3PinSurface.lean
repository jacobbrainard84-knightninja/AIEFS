import AIEFGateCore.A3ReachableGate

/-! A small interface whose theorem types and edge formula are checked by an
independently compiled consumer. This is a pin surface, not a new dynamical result. -/
set_option autoImplicit false
namespace AIEFGate.A3PinSurface
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.A3ReachableGate
noncomputable section

theorem headline : (6 / 5 : ℝ) * l1 B B' < l1 (stepM pE D B) (stepM pE D B') := by
  have h := witness_stretch
  have d : 0 < l1 B B' := by rw [witness_initial_distance]; norm_num
  linarith

def edgeExpression {V : Type*} [Fintype V] [LinearOrder V]
    (p : Params) (D B : V → V → ℝ) (i j : V) : ℝ :=
  if i = j then 0 else
    symM p D B i j * min (scale p (rowM p D B i)) (scale p (rowM p D B j))
end
end AIEFGate.A3PinSurface
