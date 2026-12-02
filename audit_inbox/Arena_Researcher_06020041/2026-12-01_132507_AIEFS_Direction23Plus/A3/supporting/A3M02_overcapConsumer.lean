import AIEFGateCore.A3M02_overcapProducer
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3ReachableGate
open AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness AIEFGate
noncomputable section

theorem witness_feasible :
    (∀ i j, 0 ≤ B i j ∧ B i j = B j i ∧ 0 ≤ B' i j ∧ B' i j = B' j i) ∧
    (∀ i, B i i = 0 ∧ B' i i = 0 ∧ rowS B i ≤ pE.cap ∧ rowS B' i ≤ pE.cap) := by
  constructor
  · intro i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, B, B']
  · intro i
    fin_cases i <;> norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, B, B', rowS, Fin.sum_univ_three, pE]


end
end AIEFGate.A3ReachableGate
