import AIEFGateCore.A1InputQueue

/-! Exact-real invariance of phase/coherence inputs under independent wrapping
of current and queued phases. All statements concern the formal model, not a
Python or float-wrap refinement; no stability claim is made. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A1WrapInvariance
open AIEFGate.Phase AIEFGate.History AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep AIEFGate.A1InputQueue
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem wrapped_difference_phasor (a b t : ℝ) :
    phasor (wrapPhase a - wrapPhase b - t) = phasor (a - b - t) := by
  rw [phasor_sub, phasor_sub, phasor_sub, phasor_sub, phasor_wrap, phasor_wrap]

theorem wrapped_difference_sine (a b : ℝ) :
    Real.sin (wrapPhase a - wrapPhase b) = Real.sin (a - b) := by
  have h : phasor (wrapPhase a - wrapPhase b) = phasor (a - b) := by
    rw [phasor_sub, phasor_sub, phasor_wrap, phasor_wrap]
  have hi := congrArg Complex.im h
  simpa only [phasor, Complex.exp_ofReal_mul_I_im] using hi

/-- `wrapPhase` differs from its real lift by an integer multiple of `2π`. -/
theorem wrap_is_integer_period (a : ℝ) :
    ∃ k : ℤ, wrapPhase a = a + (k : ℝ) * (2 * Real.pi) := by
  refine ⟨-Int.floor (a / (2 * Real.pi)), ?_⟩
  simp only [wrapPhase, Int.cast_neg]
  ring

def wrapState (s : EngineState V d) : EngineState V d :=
  ⟨fun i => wrapPhase (s.theta i),
    fun k i => wrapPhase (s.history k i), s.coherence, s.weights⟩

theorem wrapped_coherence (c : Config V) (s : EngineState V d) :
    coherenceNext c (wrapState s) = coherenceNext c s := by
  funext i j
  change (engineStep c (wrapState s)).coherence i j = (engineStep c s).coherence i j
  rw [actual_coherence_step, actual_coherence_step]
  simp only [wrapState, oldest]
  rw [wrapped_difference_phasor]

theorem wrapped_reported (c : Config V) (s : EngineState V d) :
    reported (coherenceNext c (wrapState s)) = reported (coherenceNext c s) := by
  rw [wrapped_coherence]

theorem wrapped_weights (c : Config V) (s : EngineState V d) :
    weightsNext c (wrapState s) = weightsNext c s := by
  simp only [weightsNext, driveNext, wrapped_coherence]
  rfl

theorem wrapped_coupling (c : Config V) (s : EngineState V d) (i : V) :
    (∑ j, weightsNext c (wrapState s) i j *
      Real.sin (oldest (wrapState s) j - (wrapState s).theta i)) =
    ∑ j, weightsNext c s i j * Real.sin (oldest s j - s.theta i) := by
  rw [wrapped_weights]
  apply Finset.sum_congr rfl
  intro j _
  simp only [wrapState, oldest]
  rw [wrapped_difference_sine]

/-- Adding the same real increment after wrapping does not change the wrapped result. -/
theorem wrap_add_unchanged (a t : ℝ) :
    wrapPhase (wrapPhase a + t) = wrapPhase (a + t) := by
  conv_lhs => rw [AIEFGate.WrapBridge.wrapPhase_eq_toIcoMod]
  conv_rhs => rw [AIEFGate.WrapBridge.wrapPhase_eq_toIcoMod]
  rw [toIcoMod_eq_toIcoMod]
  refine ⟨Int.floor (a / (2 * Real.pi)), ?_⟩
  simp only [zsmul_eq_mul, wrapPhase]
  ring

/-- The wrapped next phase is unchanged by independently wrapping the current
and delayed input phases, because the post-gate coupling itself is unchanged. -/
theorem wrapped_next_phase (c : Config V) (s : EngineState V d) (i : V) :
    phaseNext c (wrapState s) i = phaseNext c s i := by
  unfold phaseNext phaseLift
  rw [wrapped_coupling]
  change wrapPhase (wrapPhase (s.theta i) + _) = wrapPhase (s.theta i + _)
  exact wrap_add_unchanged _ _

#print axioms wrapped_difference_phasor
#print axioms wrapped_difference_sine
#print axioms wrap_is_integer_period
#print axioms wrapped_coherence
#print axioms wrapped_reported
#print axioms wrapped_weights
#print axioms wrapped_coupling
#print axioms wrap_add_unchanged
#print axioms wrapped_next_phase
end
end AIEFGate.A1WrapInvariance
