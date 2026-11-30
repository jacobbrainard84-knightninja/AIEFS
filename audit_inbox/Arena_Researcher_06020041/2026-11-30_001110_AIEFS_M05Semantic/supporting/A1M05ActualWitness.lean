import AIEFGateCore.A1ExactProbe
import Mathlib.Analysis.Real.Pi.Bounds
/-! Semantic witness for the actual predeclared M05 producer. Its asserted
value is deliberately false for the baseline producer. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1M05ActualWitness
open AIEFGate AIEFGate.Phase AIEFGate.History AIEFGate.WrapBridge
open AIEFGate.EngineWitness AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe
noncomputable section

theorem mutant_sines (j : Fin 3) : Real.sin (delayed j - theta 1) = ![0, -1, 1] j := by
  fin_cases j <;> norm_num [theta, delayed, Matrix.cons_val_two, Matrix.vecHead,
    Matrix.vecTail, Real.sin_sub]

theorem actual_mutant_lift : phaseLift cfg state 1 = Real.pi / 2 + 1/500 := by
  unfold phaseLift
  change theta 1 + pE.dt * (omega 1 + ∑ j, initialB 1 j *
    Real.sin (delayed j - theta 1)) = _
  simp only [mutant_sines]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, omega,
    initialB, pE, Fin.sum_univ_three]

theorem actual_mutant_step : (engineStep cfg state).theta 1 = Real.pi / 2 + 1/500 := by
  change wrapPhase (phaseLift cfg state 1) = _
  rw [actual_mutant_lift, wrapPhase_eq_toIcoMod, toIcoMod_eq_self Real.two_pi_pos]
  constructor <;> linarith [Real.pi_gt_three]

theorem differs_from_baseline_value : (engineStep cfg state).theta 1 ≠
    Real.pi / 2 + 10001/5000000 := by
  rw [actual_mutant_step]
  intro h
  linarith
#print axioms actual_mutant_lift
#print axioms actual_mutant_step
#print axioms differs_from_baseline_value
end
end AIEFGate.A1M05ActualWitness
