import AIEFGateCore.A1ComposedStep
import Mathlib.Analysis.Real.Pi.Bounds
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1M09NonzeroFixture
open AIEFGate AIEFGate.Phase AIEFGate.History AIEFGate.PhaseCoherence
open AIEFGate.MatrixForm AIEFGate.EngineWitness AIEFGate.A1ComposedStep
noncomputable section
def omega : Fin 2 → ℝ := ![0, 2]
def cfg : Config (Fin 2) := ⟨1/2, omega, Real.pi⟩
def C0 : Fin 2 → Fin 2 → ℂ := ![![0, 1/2], ![1/2, 0]]
def state : EngineState (Fin 2) 1 := ⟨fun _ => 0, fun _ _ => 0, C0, fun _ _ => 0⟩
theorem input_at (w : Fin 2 → ℝ) (i j : Fin 2) :
    coherenceInput 1 (oldest state) (fun _ k => state.theta k - oldest state k)
      w cfg.tau 1 i j = phasor (- ((w i + w j) / 2) * Real.pi) := by
  unfold coherenceInput inputPhasor
  rw [historyTrace_oldest]
  simp only [Nat.reduceSub, phaseTrace]
  simp [oldest, state, cfg, wrapPhase]

theorem phasor_neg_pi : phasor (-Real.pi) = -1 := by
  unfold phasor
  push_cast
  simpa only [neg_mul] using Complex.exp_neg_pi_mul_I

theorem phasor_zero : phasor 0 = 1 := by simp [phasor]
end
end AIEFGate.A1M09NonzeroFixture
