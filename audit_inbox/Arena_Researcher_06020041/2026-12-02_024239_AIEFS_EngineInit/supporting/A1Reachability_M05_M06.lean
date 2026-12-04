import AIEFGateCore.A1EngineInit
import AIEFGateCore.A1M06Fixture
/-! Partial reachability analysis for the *existing* M05/M06 fixture. The
fixture has unequal history slots and zero C. Times at least two remain open. -/
set_option autoImplicit false
namespace AIEFGate.A1Reachability_M05_M06
open AIEFGate AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep
open AIEFGate.A1EngineInit AIEFGate.A1M06Fixture
noncomputable section

theorem fixture_history_slots_differ : state.history ⟨0, by decide⟩ 0 ≠ state.history ⟨1, by decide⟩ 0 := by
  simp [state, delayed, theta, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Real.pi_ne_zero]

theorem fixture_not_init (theta0 : Fin 3 → ℝ) (B0 : Fin 3 → Fin 3 → ℝ) :
    engineInit (d := 1) theta0 B0 ≠ state := by
  intro h
  apply fixture_history_slots_differ
  have h0 := congrArg (fun s : EngineState (Fin 3) 1 => s.history ⟨0, by decide⟩ 0) h
  have h1 := congrArg (fun s : EngineState (Fin 3) 1 => s.history ⟨1, by decide⟩ 0) h
  change theta0 0 = state.history ⟨0, by decide⟩ 0 at h0
  change theta0 0 = state.history ⟨1, by decide⟩ 0 at h1
  exact h0.symm.trans h1

theorem one_step_coherence_norm (theta0 : Fin 3 → ℝ) (B0 : Fin 3 → Fin 3 → ℝ) (i j : Fin 3) :
    ‖(engineStep cfg (engineInit (d := 1) theta0 B0)).coherence i j‖ = 1/2 := by
  simp [engineStep, coherenceNext, coherenceStep, engineInit, cfg, norm_mul, input_norm]
  norm_num [Complex.norm_def]

theorem fixture_not_after_one_step (theta0 : Fin 3 → ℝ) (B0 : Fin 3 → Fin 3 → ℝ) :
    engineStep cfg (engineInit (d := 1) theta0 B0) ≠ state := by
  intro h
  have hn := one_step_coherence_norm theta0 B0 0 1
  rw [h] at hn
  norm_num [state] at hn

#print axioms fixture_history_slots_differ
#print axioms fixture_not_init
#print axioms one_step_coherence_norm
#print axioms fixture_not_after_one_step
end
end AIEFGate.A1Reachability_M05_M06
