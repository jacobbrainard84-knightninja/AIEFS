import AIEFGateCore.A1M09NonzeroFixture
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1M09NonzeroActualWitness
open AIEFGate AIEFGate.Phase AIEFGate.PhaseCoherence AIEFGate.MatrixForm
open AIEFGate.EngineWitness AIEFGate.WrapBridge AIEFGate.A1ComposedStep AIEFGate.A1M09NonzeroFixture
noncomputable section

theorem C01 : (engineStep cfg state).coherence 0 1 = (3/4 : ℂ) := by
  change coherenceNext cfg state 0 1 = _
  unfold coherenceNext coherenceStep
  rw [input_at]
  norm_num [cfg, omega, state, C0, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
    phasor_neg_pi, phasor_zero]

theorem C10 : (engineStep cfg state).coherence 1 0 = (3/4 : ℂ) := by
  change coherenceNext cfg state 1 0 = _
  unfold coherenceNext coherenceStep
  rw [input_at]
  norm_num [cfg, omega, state, C0, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
    phasor_neg_pi, phasor_zero]

theorem R01 : reported (engineStep cfg state).coherence 0 1 = (3/4 : ℝ) := by
  unfold reported
  simp only [show (0 : Fin 2) ≠ 1 by decide, if_false, C01, C10]
  norm_num [Complex.norm_def]

theorem R10 : reported (engineStep cfg state).coherence 1 0 = (3/4 : ℝ) := by
  unfold reported
  simp only [show (1 : Fin 2) ≠ 0 by decide, if_false, C01, C10]
  norm_num [Complex.norm_def]

theorem probe_drive (i j : Fin 2) : driveNext cfg state i j =
    if i = j then -(3/100 : ℝ) else (9/400 : ℝ) := by
  change sourceDrive (1/25) (3/100) (engineStep cfg state).coherence i j = _
  unfold sourceDrive
  fin_cases i <;> fin_cases j <;> norm_num [reported, C01, C10, Complex.norm_def]

theorem gate_off : ¬ GateOnM pE (driveNext cfg state) state.weights := by
  unfold GateOnM
  push Not
  intro i
  simp only [rowM, symM, clipM, preM, probe_drive]
  fin_cases i <;> norm_num [rowM, symM, clipM, preM, state, pE, Fin.sum_univ_two]
  all_goals split_ifs <;> norm_num

theorem B01 : (engineStep cfg state).weights 0 1 = (9/40000 : ℝ) := by
  change stepM pE (driveNext cfg state) state.weights 0 1 = _
  simp only [stepM, if_neg gate_off, symM, clipM, preM, probe_drive]
  norm_num [state, pE]
theorem B10 : (engineStep cfg state).weights 1 0 = (9/40000 : ℝ) := by
  change stepM pE (driveNext cfg state) state.weights 1 0 = _
  simp only [stepM, if_neg gate_off, symM, clipM, preM, probe_drive]
  norm_num [state, pE]

theorem phase0 : (engineStep cfg state).theta 0 = 0 := by
  change wrapPhase (phaseLift cfg state 0) = _
  have h : phaseLift cfg state 0 = 0 := by
    simp [phaseLift, oldest, state, cfg, omega, pE, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]
  rw [h, wrapPhase_eq_toIcoMod, toIcoMod_eq_self Real.two_pi_pos]
  constructor <;> linarith [Real.pi_gt_three]
theorem phase1 : (engineStep cfg state).theta 1 = 1/50 := by
  change wrapPhase (phaseLift cfg state 1) = _
  have h : phaseLift cfg state 1 = 1/50 := by
    simp [phaseLift, oldest, state, cfg, omega, pE, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]
    <;> norm_num
  rw [h, wrapPhase_eq_toIcoMod, toIcoMod_eq_self Real.two_pi_pos]
  constructor <;> linarith [Real.pi_gt_three]

#print axioms probe_drive
#print axioms gate_off
#print axioms B01
#print axioms B10
#print axioms phase0
#print axioms phase1
theorem differs_from_baseline : reported (engineStep cfg state).coherence 0 1 ≠ (1/4 : ℝ) := by
  rw [R01]
  norm_num
#print axioms differs_from_baseline

#print axioms C01
#print axioms C10
#print axioms R01
#print axioms R10
end
end AIEFGate.A1M09NonzeroActualWitness
