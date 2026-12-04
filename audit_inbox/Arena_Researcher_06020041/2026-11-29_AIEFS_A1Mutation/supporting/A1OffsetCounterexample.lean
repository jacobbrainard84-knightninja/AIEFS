import AIEFGateCore.A1OffsetMutant
/-! Exact-real and complex semantic counterexample at the existing probe.
No executable engine or float refinement is claimed. -/
set_option autoImplicit false
namespace AIEFGate.A1OffsetCounterexample
open AIEFGate AIEFGate.Phase AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep
open AIEFGate.A1ExactProbe AIEFGate.A1InputQueue AIEFGate.A1ProbeCoherence
open AIEFGate.A1OffsetMutant
noncomputable section

theorem no_offset_value : zeroOffsetCoherence 0 2 = -(1/2 : ℂ) := by
  change (engineStep zeroOffsetCfg state).coherence 0 2 = _
  rw [actual_coherence_step]
  change ((1/2 : ℝ) : ℂ) * 0 + ((1-(1/2 : ℝ) : ℝ) : ℂ) *
    phasor (theta 0 - delayed 2 - ((0+0)/2) * Real.pi) = _
  have ha : theta 0 - delayed 2 - ((0+0)/2) * Real.pi = -Real.pi := by
    norm_num [theta, delayed, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]
  rw [ha, phasor_neg_pi]
  norm_num

theorem with_offset_value : coherenceNext cfg state 0 2 = Complex.I/2 := by
  have h := congrFun (congrFun probe_coherence_values 0) 2
  change coherenceNext cfg state 0 2 = expectedCoherence 0 2 at h
  simpa [expectedCoherence, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h

theorem M09_semantic_difference : zeroOffsetCoherence 0 2 ≠ coherenceNext cfg state 0 2 := by
  rw [no_offset_value, with_offset_value]
  intro h
  have hr := congrArg Complex.re h
  norm_num at hr

/-- At zero initial coherence, changing phasor angle leaves all magnitudes
one half, so this particular probe cannot detect the offset through R. -/
theorem no_offset_norm (i j : Fin 3) : ‖zeroOffsetCoherence i j‖ = 1/2 := by
  simp [zeroOffsetCoherence, coherenceNext, coherenceStep, state, zeroOffsetCfg, cfg,
    input_norm]
  norm_num [Complex.norm_def]

theorem same_reported (i j : Fin 3) :
    reported zeroOffsetCoherence i j = reported (coherenceNext cfg state) i j := by
  unfold reported
  simp only [no_offset_norm, probe_coherence_norm]

#print axioms no_offset_norm
#print axioms same_reported

#print axioms no_offset_value
#print axioms with_offset_value
#print axioms M09_semantic_difference
end
end AIEFGate.A1OffsetCounterexample
