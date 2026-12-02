import AIEFGateCore.Capacity
import AIEFGateCore.EngineWitness

/-!
# A3: feasible Fin 3 gate stretch candidate

Scope: exact reals with frozen parameter values, finite symmetric states satisfying
row capacity; the row condition alone does not prove either state lies on an
engine trajectory. This file does not assert Python or floating-point refinement.
-/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3ReachableGate
open AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness AIEFGate
noncomputable section

def B : Fin 3 → Fin 3 → ℝ := ![![0, 7/10, 1/330], ![7/10, 0, 7/660], ![1/330, 7/660, 0]]
def B' : Fin 3 → Fin 3 → ℝ :=
  ![![0, 137/220, 1/330], ![137/220, 0, 7/660 - 1/660000], ![1/330, 7/660 - 1/660000, 0]]
def R : Fin 3 → Fin 3 → ℝ := ![![0, 17/50, 3/20], ![17/50, 0, 73/100], ![3/20, 73/100, 0]]
def D (i j : Fin 3) : ℝ := ((4/100 : ℝ) + 3/100) * R i j - 3/100

def l1 (X Y : Fin 3 → Fin 3 → ℝ) : ℝ := ∑ i, ∑ j, |X i j - Y i j|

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
