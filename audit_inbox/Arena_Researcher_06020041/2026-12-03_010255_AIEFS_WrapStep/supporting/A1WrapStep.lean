import AIEFGateCore.A1WrapInvariance
/-! One-step invariance of the complete copied state under input wrapping.
Exact-real model only, not Python/floating-point correspondence. -/
set_option autoImplicit false
namespace AIEFGate.A1WrapStep
open AIEFGate.Phase AIEFGate.History AIEFGate.A1ComposedStep AIEFGate.A1WrapInvariance
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem phaseNext_already_wrapped (c : Config V) (s : EngineState V d) (i : V) :
    wrapPhase (phaseNext c s i) = phaseNext c s i := by
  rw [AIEFGate.WrapBridge.wrapPhase_eq_toIcoMod, toIcoMod_eq_self Real.two_pi_pos]
  have h := phase_next_range c s i
  change 0 ≤ phaseNext c s i ∧ phaseNext c s i < 2 * Real.pi at h
  simpa only [zero_add, Set.mem_Ico] using h

theorem history_wrap_step (c : Config V) (s : EngineState V d) :
    (engineStep c (wrapState s)).history = (wrapState (engineStep c s)).history := by
  funext k i
  change shiftAppend d (fun k j => wrapPhase (s.history k j)) (phaseNext c (wrapState s)) k i =
    wrapPhase (shiftAppend d s.history (phaseNext c s) k i)
  unfold shiftAppend
  split
  · rfl
  · rw [wrapped_next_phase, phaseNext_already_wrapped]

theorem engineStep_wrapState (c : Config V) (s : EngineState V d) :
    engineStep c (wrapState s) = wrapState (engineStep c s) := by
  have ht : (engineStep c (wrapState s)).theta = (wrapState (engineStep c s)).theta := by
    funext i
    change phaseNext c (wrapState s) i = wrapPhase (phaseNext c s i)
    rw [wrapped_next_phase, phaseNext_already_wrapped]
  have hh := history_wrap_step c s
  have hc : (engineStep c (wrapState s)).coherence = (wrapState (engineStep c s)).coherence :=
    wrapped_coherence c s
  have hw : (engineStep c (wrapState s)).weights = (wrapState (engineStep c s)).weights :=
    wrapped_weights c s
  cases h1 : engineStep c (wrapState s) with
  | mk t h C B =>
    cases h2 : wrapState (engineStep c s) with
    | mk t' h' C' B' =>
      simp_all

/-- Complete states commute with independent phase wrapping at every step. -/
theorem evolve_wrapState (c : Config V) (s : EngineState V d) (n : ℕ) :
    evolve c (wrapState s) n = wrapState (evolve c s n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change engineStep c (evolve c (wrapState s) n) =
      wrapState (engineStep c (evolve c s n))
    rw [ih, engineStep_wrapState]

#print axioms evolve_wrapState
#print axioms phaseNext_already_wrapped
#print axioms history_wrap_step
#print axioms engineStep_wrapState
end
end AIEFGate.A1WrapStep
