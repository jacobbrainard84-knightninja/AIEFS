import AIEFGateCore.A1NewestDelayMutant
import AIEFGateCore.A1SemanticCounterexamples
/-! Exact probe of newest-delay full local step; no Python refinement. -/
set_option autoImplicit false
namespace AIEFGate.A1NewestDelayProbe
open AIEFGate AIEFGate.Phase AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep AIEFGate.A1InputQueue
open AIEFGate.A1SemanticMutants AIEFGate.A1SemanticCounterexamples
open AIEFGate.A1ExactProbe AIEFGate.A1ProbeCoherence AIEFGate.A1NewestDelayMutant
noncomputable section

theorem newest_coherence_value : newestCoherence cfg state 0 1 = -(Complex.I/2) := by
  change (engineStep cfg (newestReadState state)).coherence 0 1 = _
  rw [actual_coherence_step]
  change ((1/2 : ℝ) : ℂ) * 0 + ((1-(1/2 : ℝ) : ℝ) : ℂ) *
    phasor (theta 0 - theta 1 - ((omega 0 + omega 1)/2) * Real.pi) = _
  have ha : theta 0 - theta 1 - ((omega 0 + omega 1)/2) * Real.pi = -(Real.pi/2) := by
    norm_num [theta, omega, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail]
  rw [ha, phasor_neg_half_pi]
  push_cast
  ring

theorem baseline_coherence_value : coherenceNext cfg state 0 1 = (1/2 : ℂ) := by
  have h := congrFun (congrFun probe_coherence_values 0) 1
  change coherenceNext cfg state 0 1 = expectedCoherence 0 1 at h
  simpa [expectedCoherence, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h

theorem M08_coherence_difference : newestCoherence cfg state 0 1 ≠ coherenceNext cfg state 0 1 := by
  rw [newest_coherence_value, baseline_coherence_value]
  intro h
  have hr := congrArg Complex.re h
  norm_num at hr

theorem M08_full_step_difference : newestEngineStep cfg state ≠ engineStep cfg state := by
  intro h
  have hc := congrArg (fun x : EngineState (Fin 3) 1 => x.coherence 0 1) h
  change newestCoherence cfg state 0 1 = coherenceNext cfg state 0 1 at hc
  exact M08_coherence_difference hc

/-- In this zero-initial-coherence probe, changing the delay changes complex
values but does not change their norms, hence does not change reported R. -/
theorem newest_coherence_norm (i j : Fin 3) : ‖newestCoherence cfg state i j‖ = 1/2 := by
  simp [newestCoherence, coherenceNext, coherenceStep, newestReadState,
    state, cfg, input_norm]
  norm_num [Complex.norm_def]

theorem newest_reported_same (i j : Fin 3) :
    reported (newestCoherence cfg state) i j = reported (coherenceNext cfg state) i j := by
  unfold reported
  simp only [newest_coherence_norm, probe_coherence_norm]

theorem newest_weights_same : newestWeights cfg state = weightsNext cfg state := by
  unfold newestWeights weightsNext driveNext
  congr 1
  funext i j
  unfold sourceDrive
  rw [newest_reported_same]

theorem newest_phase_is_phase_probe :
    (newestEngineStep cfg state).theta 1 = AIEFGate.Phase.wrapPhase (newestPhaseLift 1) := by
  unfold newestEngineStep newestPhaseLift
  rw [newest_weights_same]
  rfl

theorem M08_full_phase_difference :
    (newestEngineStep cfg state).theta 1 ≠ (engineStep cfg state).theta 1 := by
  rw [newest_phase_is_phase_probe]
  exact M08_wrapped_difference

#print axioms newest_coherence_norm
#print axioms newest_reported_same
#print axioms newest_weights_same
#print axioms M08_full_phase_difference

#print axioms newest_coherence_value
#print axioms baseline_coherence_value
#print axioms M08_coherence_difference
#print axioms M08_full_step_difference
end
end AIEFGate.A1NewestDelayProbe
