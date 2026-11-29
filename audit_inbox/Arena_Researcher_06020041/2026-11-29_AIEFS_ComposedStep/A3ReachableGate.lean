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

def B : Fin 3 → Fin 3 → ℝ := ![![0, 137/220, 1/330], ![137/220, 0, 7/660], ![1/330, 7/660, 0]]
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

theorem witness_drive :
    (∀ i j, 0 ≤ R i j ∧ R i j ≤ 1 ∧ R i j = R j i ∧ D i j ≤ 1/25) ∧
    (∀ i, R i i = 0) ∧ D 1 2 > 0 := by
  constructor
  · intro i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, R, D]
  constructor
  · intro i
    fin_cases i <;> norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, R]
  · norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, R, D]

theorem witness_gate_on : GateOnM pE D B ∧ GateOnM pE D B' := by
  constructor
  · refine ⟨1, ?_⟩
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, GateOnM, rowM, symM, clipM, preM, D, R, B, pE, Fin.sum_univ_three]
    norm_num [show (1 : Fin 3) ≠ 2 by decide]
  · refine ⟨1, ?_⟩
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, GateOnM, rowM, symM, clipM, preM, D, R, B', pE, Fin.sum_univ_three]
    all_goals norm_num [show (1 : Fin 3) ≠ 2 by decide]

/-- The finite ℓ1 input distance is nonzero. -/
theorem witness_initial_distance : l1 B B' = 1 / 330000 := by
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, l1, B, B', Fin.sum_univ_three]

/-- A directly checkable rational lower bound; full matrix ℓ1 counts both directions. -/
theorem witness_stretch :
    (6 / 5 : ℝ) * l1 B B' < l1 (stepM pE D B) (stepM pE D B') := by
  have h := witness_gate_on
  rcases h with ⟨h, h'⟩
  simp only [l1, Fin.sum_univ_three, stepM, if_pos h, if_pos h']
  norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, B, B', D, R, rowM, symM, clipM, preM, pE, scale, Fin.sum_univ_three]
  norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide, min_def]

#print axioms witness_feasible
#print axioms witness_drive
#print axioms witness_gate_on
#print axioms witness_initial_distance
#print axioms witness_stretch
end
end AIEFGate.A3ReachableGate
