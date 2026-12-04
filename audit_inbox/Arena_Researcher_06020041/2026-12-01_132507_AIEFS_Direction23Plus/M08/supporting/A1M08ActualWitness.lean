import AIEFGateCore.A1InputQueue
import AIEFGateCore.A1M06Fixture
set_option autoImplicit false
namespace AIEFGate.A1M08ActualWitness
open AIEFGate AIEFGate.Phase AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep
open AIEFGate.A1InputQueue AIEFGate.A1M06Fixture
noncomputable section

theorem history_slots_differ : state.history ⟨0, by decide⟩ 0 ≠ state.history ⟨1, by decide⟩ 0 := by
  simp [state, delayed, theta, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Real.pi_ne_zero]

theorem phasor_neg_half_pi : phasor (-(Real.pi/2)) = -Complex.I := by
  unfold phasor
  push_cast
  simpa only [neg_div] using Complex.exp_neg_pi_div_two_mul_I

theorem actual_mutant_coherence : (engineStep cfg state).coherence 0 1 = -(Complex.I/2) := by
  rw [actual_coherence_step]
  change ((1/2 : ℝ) : ℂ) * 0 + ((1-(1/2 : ℝ) : ℝ) : ℂ) *
    phasor (theta 0 - theta 1 - ((omega 0 + omega 1)/2) * Real.pi) = _
  have ha : theta 0 - theta 1 - ((omega 0 + omega 1)/2) * Real.pi = -(Real.pi/2) := by
    norm_num [theta, omega, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]
  rw [ha, phasor_neg_half_pi]
  push_cast
  ring

theorem differs_from_baseline : (engineStep cfg state).coherence 0 1 ≠ (1/2 : ℂ) := by
  rw [actual_mutant_coherence]
  intro h
  have hr := congrArg Complex.re h
  norm_num at hr
#print axioms history_slots_differ
#print axioms actual_mutant_coherence
#print axioms differs_from_baseline
end
end AIEFGate.A1M08ActualWitness
