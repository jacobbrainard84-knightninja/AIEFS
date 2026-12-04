import AIEFGateCore.WeightUpdate
import AIEFGateCore.PhaseCoherence
import AIEFGateCore.WrapBridge

/-!
# A1 exact-real composed engine state (work in progress)

The coherence block calls main's `coherenceStep` on a synthetic one-increment
trace with the oldest queued value as x0 and current-minus-oldest as increment.
A separate input-identification theorem is REQUIRED to connect this call to
`theta_i - oldest_j - ((omega_i + omega_j)/2)*tau`; until that theorem is
checked, source correspondence is open. `engineStep` updates coherence, then
B with the updated coherence, then phase with post-update B, then the queue.
This is an exact-real construction, not a Python/NumPy refinement or a stability
claim. Shuffle mode is excluded. Engine file SHA-256
ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede,
`compute_R` lines 725–751, `advance_state` lines 774–844.
-/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1ComposedStep
open AIEFGate AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness
open AIEFGate.Phase AIEFGate.History AIEFGate.PhaseCoherence AIEFGate.WeightUpdate
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

structure EngineState (V : Type*) (d : ℕ) where
  theta : V → ℝ
  history : Hist d (V → ℝ)
  coherence : V → V → ℂ
  weights : V → V → ℝ

structure Config (V : Type*) where
  alpha : ℝ
  omega : V → ℝ
  tau : ℝ

def oldest (s : EngineState V d) : V → ℝ := s.history ⟨0, Nat.zero_lt_succ d⟩

def coherenceNext (c : Config V) (s : EngineState V d) : V → V → ℂ :=
  coherenceStep c.alpha s.coherence 1 (oldest s)
    (fun _ i => s.theta i - oldest s i) c.omega c.tau 1

def driveNext (c : Config V) (s : EngineState V d) : V → V → ℝ :=
  sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)

def weightsNext (c : Config V) (s : EngineState V d) : V → V → ℝ :=
  stepM pE (driveNext c s) s.weights

def phaseLift (c : Config V) (s : EngineState V d) (i : V) : ℝ :=
  s.theta i + pE.dt * (c.omega i + ∑ j, weightsNext c s i j *
    Real.sin (oldest s j - s.theta i))

def phaseNext (c : Config V) (s : EngineState V d) (i : V) : ℝ :=
  wrapPhase (phaseLift c s i)

def engineStep (c : Config V) (s : EngineState V d) : EngineState V d :=
  ⟨phaseNext c s, shiftAppend d s.history (phaseNext c s),
    coherenceNext c s, weightsNext c s⟩

def evolve (c : Config V) (s : EngineState V d) : ℕ → EngineState V d
  | 0 => s
  | n + 1 => engineStep c (evolve c s n)

theorem weights_step (c : Config V) (s : EngineState V d) :
    (engineStep c s).weights = stepM pE (sourceDrive (1 / 25) (3 / 100)
      (coherenceNext c s)) s.weights := rfl

theorem next_weights_good (c : Config V) (s : EngineState V d) :
    Good pE (engineStep c s).weights := by
  exact good_step pE engineGate_pE _ _

theorem all_weights_good (c : Config V) (s : EngineState V d) (h0 : Good pE s.weights) :
    ∀ n, Good pE (evolve c s n).weights := by
  intro n
  cases n with
  | zero => exact h0
  | succ n => exact next_weights_good c (evolve c s n)

theorem phase_next_range (c : Config V) (s : EngineState V d) (i : V) :
    0 ≤ (engineStep c s).theta i ∧ (engineStep c s).theta i < 2 * Real.pi := by
  exact AIEFGate.WrapBridge.wrapPhase_mem_Ico _

theorem all_phase_range (c : Config V) (s : EngineState V d)
    (h0 : ∀ i, 0 ≤ s.theta i ∧ s.theta i < 2 * Real.pi) :
    ∀ n i, 0 ≤ (evolve c s n).theta i ∧ (evolve c s n).theta i < 2 * Real.pi := by
  intro n i
  cases n with
  | zero => exact h0 i
  | succ n => exact phase_next_range c (evolve c s n) i

theorem coherence_next_unit (c : Config V) (s : EngineState V d)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1)
    (hC : ∀ i j, ‖s.coherence i j‖ ≤ 1) (i j : V) :
    ‖(engineStep c s).coherence i j‖ ≤ 1 := by
  change ‖coherenceStep c.alpha s.coherence 1 (oldest s)
    (fun _ i => s.theta i - oldest s i) c.omega c.tau 1 i j‖ ≤ 1
  unfold coherenceStep
  calc
    _ ≤ ‖(c.alpha : ℂ) * s.coherence i j‖ +
      ‖((1 - c.alpha : ℝ) : ℂ) * coherenceInput 1 (oldest s)
        (fun _ i => s.theta i - oldest s i) c.omega c.tau 1 i j‖ := norm_add_le _ _
    _ = c.alpha * ‖s.coherence i j‖ + (1 - c.alpha) := by
      rw [norm_mul, norm_mul, Complex.norm_of_nonneg ha0,
        Complex.norm_of_nonneg (sub_nonneg.mpr ha1), input_norm, mul_one]
    _ ≤ c.alpha * 1 + (1 - c.alpha) :=
      add_le_add (mul_le_mul_of_nonneg_left (hC i j) ha0) le_rfl
    _ = 1 := by ring

theorem all_coherence_unit (c : Config V) (s : EngineState V d)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (hC : ∀ i j, ‖s.coherence i j‖ ≤ 1) :
    ∀ n i j, ‖(evolve c s n).coherence i j‖ ≤ 1 := by
  intro n
  induction n with
  | zero => exact hC
  | succ n ih => exact coherence_next_unit c (evolve c s n) ha0 ha1 ih

theorem all_reported_bounds (c : Config V) (s : EngineState V d)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (hC : ∀ i j, ‖s.coherence i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    0 ≤ reported (evolve c s n).coherence i j ∧
      reported (evolve c s n).coherence i j ≤ 1 :=
  reported_bounds _ (all_coherence_unit c s ha0 ha1 hC n) i j

theorem all_drive_bounds (c : Config V) (s : EngineState V d)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (hC : ∀ i j, ‖s.coherence i j‖ ≤ 1)
    (n : ℕ) (i j : V) :
    -(3 / 100 : ℝ) ≤ driveNext c (evolve c s n) i j ∧
      driveNext c (evolve c s n) i j ≤ 1 / 25 := by
  have h := all_reported_bounds c s ha0 ha1 hC (n + 1) i j
  change 0 ≤ reported (coherenceNext c (evolve c s n)) i j ∧
    reported (coherenceNext c (evolve c s n)) i j ≤ 1 at h
  unfold driveNext sourceDrive
  constructor <;> linarith

#print axioms all_weights_good
#print axioms all_phase_range
#print axioms all_coherence_unit
#print axioms all_drive_bounds
end
end AIEFGate.A1ComposedStep
