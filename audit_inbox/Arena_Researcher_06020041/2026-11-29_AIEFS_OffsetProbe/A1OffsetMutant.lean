import AIEFGateCore.A1ProbeCoherence
/-! Isolated local mutation: zero omega only in the coherence phasor call,
which removes its pairwise frequency-delay offset. No engine is modified. -/
set_option autoImplicit false
namespace AIEFGate.A1OffsetMutant
open AIEFGate AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe
noncomputable section

def zeroOffsetCfg : Config (Fin 3) := ⟨cfg.alpha, fun _ => 0, cfg.tau⟩
def zeroOffsetCoherence : Fin 3 → Fin 3 → ℂ := coherenceNext zeroOffsetCfg state
end
end AIEFGate.A1OffsetMutant
