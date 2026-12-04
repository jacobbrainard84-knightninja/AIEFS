import AIEFGateCore.A1ProbeState

/-! Exact complex EMA values for the same Fin 3 one-step Fraction probe.
No Python execution or floating-point refinement is claimed. -/
set_option autoImplicit false
namespace AIEFGate.A1ProbeCoherence
open AIEFGate AIEFGate.Phase AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep
open AIEFGate.A1InputQueue AIEFGate.A1ExactProbe
noncomputable section

def quarterTable : Fin 3 → Fin 3 → ℝ := ![![-1, 0, -3], ![0, 1, -2], ![0, 1, -2]]
def expectedCoherence : Fin 3 → Fin 3 → ℂ :=
  ![![-Complex.I/2, 1/2, Complex.I/2], ![1/2, Complex.I/2, -1/2],
    ![1/2, Complex.I/2, -1/2]]

theorem probe_angles (i j : Fin 3) :
    theta i - delayed j - ((omega i + omega j)/2) * Real.pi =
      quarterTable i j * (Real.pi/2) := by
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, delayed,
      omega, quarterTable] <;> ring

theorem phasor_zero : phasor 0 = 1 := by simp [phasor]
theorem phasor_half_pi : phasor (Real.pi/2) = Complex.I := by
  unfold phasor
  push_cast
  exact Complex.exp_pi_div_two_mul_I

theorem phasor_neg_half_pi : phasor (-(Real.pi/2)) = -Complex.I := by
  unfold phasor
  push_cast
  simpa only [neg_div] using Complex.exp_neg_pi_div_two_mul_I

theorem phasor_neg_pi : phasor (-Real.pi) = -1 := by
  unfold phasor
  push_cast
  simpa only [neg_mul] using Complex.exp_neg_pi_mul_I

theorem phasor_neg_three_half_pi : phasor (-(3*Real.pi/2)) = Complex.I := by
  have h : -(3*Real.pi/2) = -Real.pi - Real.pi/2 := by ring
  rw [h, phasor_sub, phasor_neg_pi, phasor_half_pi]
  simp [Complex.div_I]

theorem probe_coherence_values : (engineStep cfg state).coherence = expectedCoherence := by
  funext i j
  rw [actual_coherence_step]
  change ((1/2 : ℝ) : ℂ) * 0 + ((1-(1/2 : ℝ) : ℝ) : ℂ) *
    phasor (theta i - delayed j - ((omega i + omega j)/2) * Real.pi) = expectedCoherence i j
  rw [probe_angles]
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, quarterTable,
      expectedCoherence, phasor_zero, phasor_half_pi, phasor_neg_half_pi,
      phasor_neg_pi, phasor_neg_three_half_pi]
  all_goals (try simp only [show -(3 * (Real.pi / 2)) = -(3 * Real.pi / 2) by ring,
    show -(2 * (Real.pi / 2)) = -Real.pi by ring,
    phasor_neg_pi, phasor_neg_three_half_pi]) <;> ring

#print axioms probe_angles
#print axioms probe_coherence_values
end
end AIEFGate.A1ProbeCoherence
