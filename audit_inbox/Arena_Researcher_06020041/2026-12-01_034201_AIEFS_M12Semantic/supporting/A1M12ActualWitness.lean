import AIEFGateCore.A1InputQueue
import AIEFGateCore.A1M06Fixture
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1M12ActualWitness
open AIEFGate AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep AIEFGate.A1M06Fixture AIEFGate.A1InputQueue
noncomputable section

theorem probe_coherence_norm (i j : Fin 3) : ‖coherenceNext cfg state i j‖ = 1/2 := by
  simp [coherenceNext, coherenceStep, state, cfg, norm_mul, input_norm]
  norm_num [Complex.norm_def]
theorem weak_drive (i j : Fin 3) : driveNext cfg state i j =
    if i = j then -(3/100 : ℝ) else -(1/100 : ℝ) := by
  unfold driveNext reported
  simp only [probe_coherence_norm]
  split_ifs <;> norm_num

theorem weak_gate_off : ¬ GateOnM pE (driveNext cfg state) state.weights := by
  unfold GateOnM
  push Not
  intro i
  simp only [rowM, symM, clipM, preM, weak_drive]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, rowM, symM,
      clipM, preM, weak_drive, state, initialB, pE, Fin.sum_univ_three]
  all_goals norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]
  all_goals split_ifs <;> norm_num
theorem actual_mutant_edge : (engineStep cfg state).weights 0 1 = 19989/80000 := by
  change stepM pE (driveNext cfg state) state.weights 0 1 = _
  simp only [stepM, if_neg weak_gate_off, symM, clipM, preM, weak_drive]
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, state, initialB, pE]
theorem differs_from_baseline : (engineStep cfg state).weights 0 1 ≠ 20001/80000 := by
  rw [actual_mutant_edge]
  norm_num
#print axioms probe_coherence_norm
#print axioms weak_drive
#print axioms weak_gate_off
#print axioms actual_mutant_edge
#print axioms differs_from_baseline
end
end AIEFGate.A1M12ActualWitness
