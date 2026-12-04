import AIEFGateCore.A1SemanticMutants

/-! Exact mathematical values distinguish the isolated mutations from the
composed Lean model at its existing probe; no Python refinement is asserted. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1SemanticCounterexamples
open AIEFGate AIEFGate.EngineWitness AIEFGate.A1ComposedStep
open AIEFGate.A1ExactProbe AIEFGate.A1ProbeState AIEFGate.A1SemanticMutants
noncomputable section

theorem oldB_value : oldBPhaseLift 1 = Real.pi / 2 + 1/500 := by
  unfold oldBPhaseLift
  change theta 1 + pE.dt * (omega 1 + ∑ j, initialB 1 j *
    Real.sin (delayed j - theta 1)) = _
  simp only [probe_sines]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, omega,
    initialB, sineTable, pE, Fin.sum_univ_three]

theorem baseline_value : phaseLift cfg state 1 = Real.pi / 2 + 10001/5000000 := by
  rw [probe_phase_lift]
  norm_num [expectedPhase, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]

theorem M05_semantic_difference : oldBPhaseLift 1 ≠ phaseLift cfg state 1 := by
  rw [oldB_value, baseline_value]
  intro h
  linarith

theorem newest_sines (j : Fin 3) : Real.sin (theta j - theta 1) = ![-1, 0, 1] j := by
  fin_cases j <;> norm_num [theta, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
    Real.sin_sub]

theorem newest_value : newestPhaseLift 1 = Real.pi / 2 - 19997/40000000 := by
  have hw : weightsNext cfg state =
      ![![0, 20001/80000, 20007/200000], ![20001/80000, 0, 10001/50000],
        ![20007/200000, 10001/50000, 0]] := probe_weights
  unfold newestPhaseLift
  change theta 1 + pE.dt * (omega 1 + ∑ j, weightsNext cfg state 1 j *
    Real.sin (theta j - theta 1)) = _
  rw [hw]
  simp only [newest_sines]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, omega,
    pE, Fin.sum_univ_three]
  ring

theorem M08_semantic_difference : newestPhaseLift 1 ≠ phaseLift cfg state 1 := by
  rw [newest_value, baseline_value]
  intro h
  linarith

/-- The changed lifts do not cross a wrap boundary at this probe. -/
theorem oldB_wrapped_value : AIEFGate.Phase.wrapPhase (oldBPhaseLift 1) =
    Real.pi / 2 + 1/500 := by
  rw [oldB_value, AIEFGate.WrapBridge.wrapPhase_eq_toIcoMod,
    toIcoMod_eq_self Real.two_pi_pos]
  constructor <;> linarith [Real.pi_gt_three]

theorem newest_wrapped_value : AIEFGate.Phase.wrapPhase (newestPhaseLift 1) =
    Real.pi / 2 - 19997/40000000 := by
  rw [newest_value, AIEFGate.WrapBridge.wrapPhase_eq_toIcoMod,
    toIcoMod_eq_self Real.two_pi_pos]
  constructor <;> linarith [Real.pi_gt_three]

theorem M05_wrapped_difference :
    AIEFGate.Phase.wrapPhase (oldBPhaseLift 1) ≠ phaseNext cfg state 1 := by
  rw [oldB_wrapped_value]
  have h := congrFun probe_phase 1
  change phaseNext cfg state 1 = expectedPhase 1 at h
  norm_num [expectedPhase, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] at h
  rw [h]
  intro e
  linarith

theorem M08_wrapped_difference :
    AIEFGate.Phase.wrapPhase (newestPhaseLift 1) ≠ phaseNext cfg state 1 := by
  rw [newest_wrapped_value]
  have h := congrFun probe_phase 1
  change phaseNext cfg state 1 = expectedPhase 1 at h
  norm_num [expectedPhase, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] at h
  rw [h]
  intro e
  linarith

#print axioms oldB_value
#print axioms baseline_value
#print axioms M05_semantic_difference
#print axioms newest_value
#print axioms M08_semantic_difference
#print axioms M05_wrapped_difference
#print axioms M08_wrapped_difference
end
end AIEFGate.A1SemanticCounterexamples
