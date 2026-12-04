import AIEFGateCore.A3M04_stretch_twoProducer
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3ReachableGate
open AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness AIEFGate
noncomputable section

theorem witness_stretch :
    (2 : ℝ) * l1 B B' < l1 (stepM pE D B) (stepM pE D B') := by
  have h := witness_gate_on
  rcases h with ⟨h, h'⟩
  simp only [l1, Fin.sum_univ_three, stepM, if_pos h, if_pos h']
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, B, B', D, R, rowM, symM, clipM, preM, pE, scale, Fin.sum_univ_three]
  norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide, min_def]


end
end AIEFGate.A3ReachableGate
