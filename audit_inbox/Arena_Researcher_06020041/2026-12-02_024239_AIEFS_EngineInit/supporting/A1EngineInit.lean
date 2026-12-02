import AIEFGateCore.A1InputQueue
/-! Exact-real initialization shape corresponding structurally to the read-only
engine initialize_state, lines 686–718; RNG and Python refinement are excluded.
`Good` is an assumption on B0, not a claim about every random draw. -/
set_option autoImplicit false
namespace AIEFGate.A1EngineInit
open AIEFGate AIEFGate.History AIEFGate.PhaseCoherence AIEFGate.WeightUpdate
open AIEFGate.EngineWitness AIEFGate.A1ComposedStep AIEFGate.A1InputQueue
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V] {d : ℕ}

def engineInit (theta0 : V → ℝ) (B0 : V → V → ℝ) : EngineState V d :=
  ⟨theta0, fun _ => theta0, fun _ _ => 0, B0⟩
def engineShaped (s : EngineState V d) : Prop :=
  (∀ k, s.history k = s.theta) ∧ (∀ i j, s.coherence i j = 0) ∧
  Good pE s.weights ∧ (∀ i, 0 ≤ s.theta i ∧ s.theta i < 2 * Real.pi)

theorem engineInit_shaped (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (hθ : ∀ i, 0 ≤ theta0 i ∧ theta0 i < 2 * Real.pi) (hB : Good pE B0) :
    engineShaped (engineInit (d := d) theta0 B0) := by
  exact ⟨fun _ => rfl, fun _ _ => rfl, hB, hθ⟩

theorem history_is_shiftAppend (c : Config V) (s : EngineState V d) :
    (engineStep c s).history = shiftAppend d s.history (phaseNext c s) := rfl

theorem queue_from_engineInit (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ) (n : ℕ) :
    (evolve c (engineInit (d := d) theta0 B0) n).history =
      historyTrace d (fun k => (evolve c (engineInit (d := d) theta0 B0) k).theta) n := by
  apply queue_is_history_trace
  intro k
  rfl

theorem queue_index_from_engineInit (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (n : ℕ) (k : Fin (d + 1)) :
    (evolve c (engineInit (d := d) theta0 B0) n).history k =
      (evolve c (engineInit (d := d) theta0 B0) (n + k.val - d)).theta := by
  apply queue_index
  intro k
  rfl

theorem init_all_weights_good (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (hB : Good pE B0) (n : ℕ) : Good pE (evolve c (engineInit (d := d) theta0 B0) n).weights := by
  exact all_weights_good c _ hB n

theorem init_all_phase_range (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (hθ : ∀ i, 0 ≤ theta0 i ∧ theta0 i < 2 * Real.pi) (n : ℕ) (i : V) :
    0 ≤ (evolve c (engineInit (d := d) theta0 B0) n).theta i ∧
      (evolve c (engineInit (d := d) theta0 B0) n).theta i < 2 * Real.pi := by
  exact all_phase_range c _ hθ n i

theorem init_all_coherence_unit (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (n : ℕ) (i j : V) :
    ‖(evolve c (engineInit (d := d) theta0 B0) n).coherence i j‖ ≤ 1 := by
  apply all_coherence_unit c _ ha0 ha1
  intro i j
  simp [engineInit]

theorem init_all_reported_bounds (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (n : ℕ) (i j : V) :
    0 ≤ reported (evolve c (engineInit (d := d) theta0 B0) n).coherence i j ∧
      reported (evolve c (engineInit (d := d) theta0 B0) n).coherence i j ≤ 1 := by
  apply all_reported_bounds c _ ha0 ha1
  intro i j
  simp [engineInit]

theorem init_all_drive_bounds (c : Config V) (theta0 : V → ℝ) (B0 : V → V → ℝ)
    (ha0 : 0 ≤ c.alpha) (ha1 : c.alpha ≤ 1) (n : ℕ) (i j : V) :
    -(3 / 100 : ℝ) ≤ driveNext c (evolve c (engineInit (d := d) theta0 B0) n) i j ∧
      driveNext c (evolve c (engineInit (d := d) theta0 B0) n) i j ≤ 1 / 25 := by
  apply all_drive_bounds c _ ha0 ha1
  intro i j
  simp [engineInit]

#print axioms engineInit_shaped
#print axioms history_is_shiftAppend
#print axioms queue_from_engineInit
#print axioms queue_index_from_engineInit
#print axioms init_all_weights_good
#print axioms init_all_phase_range
#print axioms init_all_coherence_unit
#print axioms init_all_reported_bounds
#print axioms init_all_drive_bounds
end
end AIEFGate.A1EngineInit
