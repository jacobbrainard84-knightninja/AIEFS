import AIEFGateCore.A1ComposedStep

/-! Bridge from the synthetic PhaseCoherence call to actual current and oldest
queue values, plus all-time queue indexing from constant prehistory. Scope is
exact real/complex mathematics, not Python or floating-point refinement. -/
set_option autoImplicit false
namespace AIEFGate.A1InputQueue
open AIEFGate.Phase AIEFGate.History AIEFGate.PhaseCoherence
open AIEFGate.A1ComposedStep
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

theorem phasor_sub (a b : ℝ) : phasor (a - b) = phasor a / phasor b := by
  simp only [phasor, Complex.ofReal_sub, sub_mul, Complex.exp_sub]

theorem actual_input (c : Config V) (s : EngineState V d) (i j : V) :
    coherenceInput 1 (oldest s) (fun _ k => s.theta k - oldest s k)
      c.omega c.tau 1 i j =
    phasor (s.theta i - oldest s j - ((c.omega i + c.omega j) / 2) * c.tau) := by
  unfold coherenceInput inputPhasor
  rw [historyTrace_oldest]
  simp only [Nat.reduceSub, phaseTrace]
  have h : oldest s i + (s.theta i - oldest s i) = s.theta i := by ring
  rw [h, phasor_sub, phasor_sub, phasor_sub, phasor_sub, phasor_wrap]

theorem actual_coherence_step (c : Config V) (s : EngineState V d) (i j : V) :
    (engineStep c s).coherence i j =
      (c.alpha : ℂ) * s.coherence i j + ((1 - c.alpha : ℝ) : ℂ) *
        phasor (s.theta i - oldest s j - ((c.omega i + c.omega j) / 2) * c.tau) := by
  change coherenceStep c.alpha s.coherence 1 (oldest s)
    (fun _ k => s.theta k - oldest s k) c.omega c.tau 1 i j = _
  rw [coherenceStep, actual_input]

theorem queue_is_history_trace (c : Config V) (s : EngineState V d)
    (h0 : ∀ k, s.history k = s.theta) (n : ℕ) :
    (evolve c s n).history = historyTrace d (fun k => (evolve c s k).theta) n := by
  induction n with
  | zero =>
      funext k
      exact h0 k
  | succ n ih =>
      change shiftAppend d (evolve c s n).history (phaseNext c (evolve c s n)) =
        shiftAppend d (historyTrace d (fun k => (evolve c s k).theta) n)
          ((evolve c s (n + 1)).theta)
      rw [ih]
      rfl

theorem queue_index (c : Config V) (s : EngineState V d)
    (h0 : ∀ k, s.history k = s.theta) (n : ℕ) (k : Fin (d + 1)) :
    (evolve c s n).history k = (evolve c s (n + k.val - d)).theta := by
  rw [queue_is_history_trace c s h0 n, historyTrace_index]

#print axioms actual_input
#print axioms actual_coherence_step
#print axioms queue_is_history_trace
#print axioms queue_index
end
end AIEFGate.A1InputQueue
