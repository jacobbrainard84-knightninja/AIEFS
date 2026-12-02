import AIEFGateCore.A3M03_zero_driveProducer
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3ReachableGate
open AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness AIEFGate
noncomputable section

theorem witness_gate_on : GateOnM pE D B ∧ GateOnM pE D B' := by
  constructor
  · refine ⟨1, ?_⟩
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, GateOnM, rowM, symM, clipM, preM, D, R, B, pE, Fin.sum_univ_three]
    norm_num [show (1 : Fin 3) ≠ 2 by decide]
  · refine ⟨1, ?_⟩
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, GateOnM, rowM, symM, clipM, preM, D, R, B', pE, Fin.sum_univ_three]
    all_goals norm_num [show (1 : Fin 3) ≠ 2 by decide]


end
end AIEFGate.A3ReachableGate
