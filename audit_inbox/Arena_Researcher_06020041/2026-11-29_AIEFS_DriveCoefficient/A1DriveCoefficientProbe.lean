import AIEFGateCore.A1DriveCoefficientMutant
/-! Semantic M12 distinction at the existing exact-real Fin 3 probe. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1DriveCoefficientProbe
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe AIEFGate.A1DriveCoefficientMutant
noncomputable section

/-- The missing feedback term is exactly μ times the newly reported R. -/
theorem coefficient_difference {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}
    (c : Config V) (s : EngineState V d) (i j : V) :
    driveNext c s i j - weakDrive c s i j =
      (3/100 : ℝ) * reported (coherenceNext c s) i j := by
  unfold driveNext sourceDrive weakDrive
  ring

theorem weak_probe_drive (i j : Fin 3) : weakDrive cfg state i j =
    if i = j then -(3/100 : ℝ) else -(1/100 : ℝ) := by
  unfold weakDrive reported
  simp only [probe_coherence_norm]
  split_ifs <;> norm_num

theorem weak_gate_off : ¬ GateOnM pE (weakDrive cfg state) state.weights := by
  unfold GateOnM
  push Not
  intro i
  simp only [rowM, symM, clipM, preM, weak_probe_drive]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, rowM, symM,
      clipM, preM, weak_probe_drive, state, initialB, pE, Fin.sum_univ_three]
  all_goals norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]
  all_goals split_ifs <;> norm_num

theorem weak_edge : weakWeights cfg state 0 1 = 19989/80000 := by
  unfold weakWeights
  simp only [stepM, if_neg weak_gate_off, symM, clipM, preM, weak_probe_drive]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, state, initialB, pE]

theorem baseline_edge : weightsNext cfg state 0 1 = 20001/80000 := by
  have h := congrFun (congrFun probe_weights 0) 1
  change weightsNext cfg state 0 1 = _ at h
  simpa [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h

theorem M12_semantic_difference : weakWeights cfg state 0 1 ≠ weightsNext cfg state 0 1 := by
  rw [weak_edge, baseline_edge]
  norm_num

theorem M12_full_step_difference : weakEngineStep cfg state ≠ engineStep cfg state := by
  intro h
  have hw := congrArg (fun x : EngineState (Fin 3) 1 => x.weights 0 1) h
  change weakWeights cfg state 0 1 = weightsNext cfg state 0 1 at hw
  exact M12_semantic_difference hw

#print axioms coefficient_difference
#print axioms weak_probe_drive
#print axioms weak_gate_off
#print axioms weak_edge
#print axioms baseline_edge
#print axioms M12_semantic_difference
#print axioms M12_full_step_difference
end
end AIEFGate.A1DriveCoefficientProbe
