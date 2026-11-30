import AIEFGateCore.A1StaleCoherenceMutant
/-! Semantic M06 distinction at the existing exact-real Fin 3 probe. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1StaleCoherenceProbe
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe AIEFGate.A1StaleCoherenceMutant
noncomputable section

theorem stale_drive (i j : Fin 3) :
    sourceDrive (1/25) (3/100) state.coherence i j = -(3/100 : ℝ) := by
  unfold sourceDrive reported
  simp [state]

theorem stale_gate_off :
    ¬ GateOnM pE (sourceDrive (1/25) (3/100) state.coherence) state.weights := by
  unfold GateOnM
  push Not
  intro i
  simp only [rowM, symM, clipM, preM, stale_drive]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, rowM, symM,
      clipM, preM, stale_drive, state, initialB, pE, Fin.sum_univ_three]
  all_goals norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]

theorem stale_edge : staleWeights state 0 1 = 19973/80000 := by
  unfold staleWeights
  simp only [stepM, if_neg stale_gate_off, symM, clipM, preM, stale_drive]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, state, initialB, pE]

theorem baseline_edge : weightsNext cfg state 0 1 = 20001/80000 := by
  have h := congrFun (congrFun probe_weights 0) 1
  change weightsNext cfg state 0 1 = _ at h
  simpa [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h

theorem M06_semantic_difference : staleWeights state 0 1 ≠ weightsNext cfg state 0 1 := by
  rw [stale_edge, baseline_edge]
  norm_num

/-- The complete local variant differs from the unchanged composed model. -/
theorem M06_full_step_difference : staleEngineStep cfg state ≠ engineStep cfg state := by
  intro h
  have hw := congrArg (fun x : EngineState (Fin 3) 1 => x.weights 0 1) h
  change staleWeights state 0 1 = weightsNext cfg state 0 1 at hw
  exact M06_semantic_difference hw

#print axioms stale_drive
#print axioms stale_gate_off
#print axioms stale_edge
#print axioms baseline_edge
#print axioms M06_semantic_difference
#print axioms M06_full_step_difference
end
end AIEFGate.A1StaleCoherenceProbe
