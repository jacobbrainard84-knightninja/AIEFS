import AIEFGateCore.A1InputQueue

/-! Fin 3 exact-real probe corresponding to the separately written Fraction
oracle. The history is a consistent d=1 queue, with current theta at its newest
slot. Fractions in theorem statements can be compared with the oracle output;
no executable Python correspondence or floating-point result is asserted. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1ExactProbe
open AIEFGate AIEFGate.Phase AIEFGate.History AIEFGate.PhaseCoherence
open AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.A1ComposedStep
open AIEFGate.A1InputQueue
noncomputable section

def theta : Fin 3 → ℝ := ![0, Real.pi / 2, Real.pi]
def delayed : Fin 3 → ℝ := ![Real.pi / 2, 0, Real.pi]
def omega : Fin 3 → ℝ := ![0, 0, 1]
def initialB : Fin 3 → Fin 3 → ℝ :=
  ![![0, 1/4, 1/10], ![1/4, 0, 1/5], ![1/10, 1/5, 0]]
def cfg : Config (Fin 3) := ⟨1/2, omega, Real.pi⟩
def state : EngineState (Fin 3) 1 := ⟨theta, ![delayed, theta], fun _ _ => 0, initialB⟩

theorem probe_coherence_norm (i j : Fin 3) : ‖coherenceNext cfg state i j‖ = 1/2 := by
  simp [coherenceNext, coherenceStep, state, cfg, norm_mul, input_norm]
  norm_num [Complex.norm_def]

theorem probe_drive (i j : Fin 3) : driveNext cfg state i j =
    if i = j then -(3/100 : ℝ) else 1/200 := by
  unfold driveNext sourceDrive reported
  simp only [probe_coherence_norm]
  split_ifs <;> norm_num

theorem probe_gate_off : ¬ GateOnM pE (driveNext cfg state) state.weights := by
  unfold GateOnM
  push Not
  intro i
  simp only [rowM, symM, clipM, preM, probe_drive]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, rowM, symM,
      clipM, preM, probe_drive, state, initialB, pE, Fin.sum_univ_three]
  all_goals norm_num [show (0 : Fin 3) ≠ 2 by decide, show (1 : Fin 3) ≠ 2 by decide,
    show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide]
  all_goals split_ifs <;> norm_num

theorem probe_weights : (engineStep cfg state).weights =
    ![![0, 20001/80000, 20007/200000], ![20001/80000, 0, 10001/50000],
      ![20007/200000, 10001/50000, 0]] := by
  funext i j
  change stepM pE (driveNext cfg state) state.weights i j = _
  simp only [stepM, if_neg probe_gate_off, symM, clipM, preM, probe_drive]
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, symM, clipM,
      preM, probe_drive, state, initialB, pE]

#print axioms probe_coherence_norm
#print axioms probe_drive
#print axioms probe_gate_off
#print axioms probe_weights
end
end AIEFGate.A1ExactProbe
