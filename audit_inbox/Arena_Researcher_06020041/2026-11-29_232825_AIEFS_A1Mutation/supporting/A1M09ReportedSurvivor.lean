import AIEFGateCore.A1ComposedStep
/-! On the previously specified zero-C Fin 3 probe, compare the actual M09
producer with the original coherence expression at the reported-R level. -/
set_option autoImplicit false
namespace AIEFGate.A1M09ReportedSurvivor
open AIEFGate.PhaseCoherence AIEFGate.A1ComposedStep
noncomputable section

def theta : Fin 3 → ℝ := ![0, Real.pi / 2, Real.pi]
def delayed : Fin 3 → ℝ := ![Real.pi / 2, 0, Real.pi]
def omega : Fin 3 → ℝ := ![0, 0, 1]
def c : Config (Fin 3) := ⟨1/2, omega, Real.pi⟩
def s : EngineState (Fin 3) 1 := ⟨theta, ![delayed, theta], fun _ _ => 0, fun _ _ => 0⟩
def originalC : Fin 3 → Fin 3 → ℂ :=
  coherenceStep c.alpha s.coherence 1 (oldest s)
    (fun _ i => s.theta i - oldest s i) c.omega c.tau 1

theorem mutant_norm (i j : Fin 3) : ‖coherenceNext c s i j‖ = 1/2 := by
  simp [coherenceNext, coherenceStep, s, c, input_norm]
  norm_num [Complex.norm_def]

theorem original_norm (i j : Fin 3) : ‖originalC i j‖ = 1/2 := by
  simp [originalC, coherenceStep, s, c, input_norm]
  norm_num [Complex.norm_def]

theorem same_reported_R (i j : Fin 3) :
    reported (coherenceNext c s) i j = reported originalC i j := by
  unfold reported
  simp only [mutant_norm, original_norm]
#print axioms mutant_norm
#print axioms original_norm
#print axioms same_reported_R
end
end AIEFGate.A1M09ReportedSurvivor
