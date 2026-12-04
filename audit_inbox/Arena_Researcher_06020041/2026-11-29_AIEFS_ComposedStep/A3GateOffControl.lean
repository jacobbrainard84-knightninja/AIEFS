import AIEFGateCore.Capacity
import AIEFGateCore.EngineWitness

/-! Exact-real gate-off control at the frozen engine parameters. It assumes nonnegative,
symmetric input, a nonpositive symmetric drive, and feasible input rows; it does not
assert trajectory reachability or floating-point correspondence. -/
set_option autoImplicit false
open scoped BigOperators
namespace AIEFGate.A3GateOffControl
open AIEFGate.MatrixForm AIEFGate.Capacity AIEFGate.EngineWitness
noncomputable section
variable {V : Type*} [Fintype V] [LinearOrder V]

omit [Fintype V] in
theorem sym_le_input (D B : V → V → ℝ) (hn : ∀ i j, 0 ≤ B i j)
    (hs : ∀ i j, B i j = B j i) (hd : ∀ i j, D i j ≤ 0) (i j : V) :
    symM pE D B i j ≤ B i j := by
  have hclip (a b : V) : clipM pE D B a b ≤ B a b := by
    apply max_le
    · dsimp [preM, pE]
      have hb := hn a b
      have hdrive := hd a b
      nlinarith
    · exact hn a b
  unfold symM
  split_ifs with h
  · exact hn i j
  · have h1 := hclip i j
    have h2 := hclip j i
    rw [← hs i j] at h2
    linarith

theorem nonpositive_drive_gate_off (D B : V → V → ℝ)
    (hn : ∀ i j, 0 ≤ B i j) (hs : ∀ i j, B i j = B j i)
    (hd : ∀ i j, D i j ≤ 0) (hf : ∀ i, rowS B i ≤ pE.cap) :
    ¬ GateOnM pE D B := by
  change ¬ GateOnX pE (symM pE D B)
  rw [gateOnX_iff pE engineGate_pE]
  push Not
  intro i
  calc
    rowS (symM pE D B) i ≤ rowS B i := by
      unfold rowS
      exact Finset.sum_le_sum fun j _ => sym_le_input D B hn hs hd i j
    _ ≤ pE.cap := hf i

theorem gate_off_entry_lipschitz (D B C : V → V → ℝ)
    (hsD : ∀ i j, D i j = D j i)
    (hsB : ∀ i j, B i j = B j i)
    (hsC : ∀ i j, C i j = C j i)
    (hB : ¬ GateOnM pE D B) (hC : ¬ GateOnM pE D C)
    (i j : V) :
    |stepM pE D B i j - stepM pE D C i j| ≤
      |1 - pE.γ * pE.dt| * |B i j - C i j| := by
  simp only [stepM, if_neg hB, if_neg hC]
  by_cases hij : i = j
  · subst j
    simp [symM]
    positivity
  · have hb : clipM pE D B j i = clipM pE D B i j := by
      simp only [clipM, preM, hsD j i, hsB j i]
    have hc : clipM pE D C j i = clipM pE D C i j := by
      simp only [clipM, preM, hsD j i, hsC j i]
    simp only [symM, if_neg hij, hb, hc]
    have h := abs_max_sub_max_le_abs (preM pE D B i j) (preM pE D C i j) 0
    change |max (preM pE D B i j) 0 - max (preM pE D C i j) 0| ≤ _ at h
    have hp : preM pE D B i j - preM pE D C i j =
        (1 - pE.γ * pE.dt) * (B i j - C i j) := by
      simp only [preM]
      ring
    rw [hp, abs_mul] at h
    simpa only [clipM, add_self_div_two] using h

#print axioms nonpositive_drive_gate_off
#print axioms gate_off_entry_lipschitz
end
end AIEFGate.A3GateOffControl
