import AIEFGateCore.A1ExactProbe
import Mathlib.Analysis.Real.Pi.Bounds

/-! Supplemental exact-real phase and queue checks for the Fin 3 Fraction
probe; no correspondence with Python floating-point behavior is asserted. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1ProbeState
open AIEFGate AIEFGate.Phase AIEFGate.History AIEFGate.WrapBridge
open AIEFGate.EngineWitness AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe
noncomputable section

def sineTable : Fin 3 → Fin 3 → ℝ := ![![1, 0, 0], ![0, -1, 1], ![-1, 0, 0]]

theorem probe_sines (i j : Fin 3) : Real.sin (delayed j - theta i) = sineTable i j := by
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, delayed,
      sineTable, Real.sin_sub]

def expectedPhase : Fin 3 → ℝ :=
  ![0, Real.pi / 2 + 10001/5000000, Real.pi + 179993/20000000]

theorem probe_phase_lift : phaseLift cfg state = expectedPhase := by
  have hw : weightsNext cfg state =
      ![![0, 20001/80000, 20007/200000], ![20001/80000, 0, 10001/50000],
        ![20007/200000, 10001/50000, 0]] := probe_weights
  have hd : oldest state = delayed := by rfl
  funext i
  simp only [phaseLift, hd, hw]
  change theta i + pE.dt * (omega i + ∑ j,
    (![![0, 20001/80000, 20007/200000], ![20001/80000, 0, 10001/50000],
      ![20007/200000, 10001/50000, 0]] : Fin 3 → Fin 3 → ℝ) i j *
      Real.sin (delayed j - theta i)) = expectedPhase i
  simp only [probe_sines]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, theta, omega,
      sineTable, expectedPhase, pE, Fin.sum_univ_three]

theorem probe_phase : (engineStep cfg state).theta = expectedPhase := by
  change (fun i => wrapPhase (phaseLift cfg state i)) = expectedPhase
  rw [probe_phase_lift]
  funext i
  rw [wrapPhase_eq_toIcoMod, toIcoMod_eq_self Real.two_pi_pos]
  fin_cases i <;>
    norm_num [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, expectedPhase]
  all_goals (try constructor) <;> linarith [Real.pi_gt_three]

theorem probe_queue_oldest : (engineStep cfg state).history ⟨0, by decide⟩ = theta := by
  rfl

theorem probe_queue_newest : (engineStep cfg state).history ⟨1, by decide⟩ = expectedPhase := by
  change phaseNext cfg state = expectedPhase
  exact probe_phase

#print axioms probe_sines
#print axioms probe_phase_lift
#print axioms probe_phase
#print axioms probe_queue_oldest
#print axioms probe_queue_newest
end
end AIEFGate.A1ProbeState
