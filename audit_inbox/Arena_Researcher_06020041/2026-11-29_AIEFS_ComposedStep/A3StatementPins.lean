import AIEFGateCore.A3PinSurface

/-! Consumer independently pins the A3 headline and the guarded per-edge formula.
These tests check interfaces; they do not independently establish reachability. -/
set_option autoImplicit false
namespace AIEFGate.A3StatementPins
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness
open AIEFGate.A3ReachableGate AIEFGate.A3PinSurface
noncomputable section

theorem pin_headline : (6 / 5 : ℝ) * l1 B B' < l1 (stepM pE D B) (stepM pE D B') :=
  headline

theorem pin_edge {V : Type*} [Fintype V] [LinearOrder V]
    (p : Params) (D B : V → V → ℝ) (i j : V) :
    edgeExpression p D B i j =
      (if i = j then 0 else
        symM p D B i j * min (scale p (rowM p D B i)) (scale p (rowM p D B j))) := by
  rfl

theorem pin_edge_step {V : Type*} [Fintype V] [LinearOrder V]
    (p : Params) (D B : V → V → ℝ) (i j : V) (on : GateOnM p D B) :
    stepM p D B i j = edgeExpression p D B i j := by
  simp only [stepM, if_pos on, edgeExpression]

#print axioms pin_headline
#print axioms pin_edge
#print axioms pin_edge_step
end
end AIEFGate.A3StatementPins
