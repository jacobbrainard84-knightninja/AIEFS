# Wave 2 Part A — add-only completion and REVIEW-3 corrections

Written 2026-12-05T01:44:28Z GMT (`date -u`). Subject `f1ea145ff127eeed8ba2496545b401b034ccdeb1` throughout. Prediction for Parts A and B: **NOT BLIND (evidence partly seen before commit)**. Credit: the 165 other declaration discussions and initial draft rows are the **Arena Chronicler session handoff**, produced on misrouted instructions; this addendum uses that material without editing it. Review: `audit_inbox/Arena_Integrator_01/Lead Direction/2026-12-05_REVIEW-3_wave2.md`; handoff: `audit_inbox/Arena_Chronicler_Inbox/2026-12-05_handoff_lead_int_01_partA/` at `audit-inbox` `0dbbabe`. Read the eight handoff files together with this addendum and the Integrator JSON. The handoff wording “Does NOT say: nothing about X” is a double-negative slip: read it as “does not say X.” References in the Bridge handoff to “pinned” objects mean the restated copies under `AIEFGateCore/Pinned/`, not Lean-proved identity with the original package. REVIEW-3 corrects the handoff completeness claim and the handoff is not itself a registry change.

## Coverage and interpretation rules

At `f1ea145`, search scope for every entry: all 13 fields of all 80 data rows of `registry/claims.csv`, matching each full path, basename, qualified module stem and declaration name with token boundaries, plus the distinctive terms listed in REVIEW-3 F1; see `evidence_files/wave2_parta_extraction_f1ea145.json` and REVIEW-3. An absence means absence **within this text-search scope**, not absence of related science or indirect reference. SUPPORT means the exact source path in `supporting_artifacts`; CAVEAT ONLY means the file is named elsewhere. The described-by-prose column is a separate narrower assessment, not a replacement for the file-level verdict. The 7 name collisions in REVIEW-3 are not evidence that the same-named GateCore declarations are the referenced FreezeCore declarations.

| File @ `f1ea145` | Public theorems/lemmas | Private declarations (regex) | File-level SUPPORT / CAVEAT ONLY / NONE | Described by claim prose / not described |
|---|---:|---:|---|---|
| `GronwallEnvelope.lean` | 29 | 0 | 0 / 0 / 29 | 0 / 29 |
| `DiscreteHalanay.lean` | 47 | 0 | 0 / 0 / 47 | 0 / 47 |
| `WeightUpdate.lean` | 57 | 0 | 0 / 57 / 0 | 6 / 51 |
| `Freeze.lean` | 7 | 0 | 0 / 7 / 0 | 2 / 5 |
| `EngineWitness.lean` | 14 | 0 | 0 / 0 / 14 | 0 / 14 |
| `EngineStepRef.lean` | 20 | 0 | 0 / 0 / 20 | 0 / 20 |
| `MatrixPhaseBridge.lean` | 14 | 0 | 0 / 0 / 14 | 0 / 14 |
| `Bridge.lean` | 21 | 0 | 0 / 0 / 21 | 0 / 21 |
| **Total @ `f1ea145`** | **209** | **0** | **0 / 64 / 145** | **8 / 201** |

The prose-described eight are `Freeze.edge_off`, `Freeze.edge_on`, and six `WeightUpdate` declarations (`rowM_le_upper`, `rowM_le_envelope`, `edge_eventually_off_from`, `edge_eventually_on_from`, `edge_eventually_off`, `edge_eventually_on`), as identified in REVIEW-3 F2. Text mentions of five `FreezeCore` names are collisions and do not describe their GateCore namesakes. The file-level caveat is `RES-FREEZE-GATED.scope_boundary_and_caveat`; it does not claim every declaration is individually described. All actions below are proposals only; ledger edits are not made.

## Forty-four declarations previously only in tables or one-liners

The following signatures are copied verbatim from the Integrator JSON, verified by REVIEW-3 F1/F3 against `f1ea145`; explicit hypotheses and conclusions are quoted together. Lean section `variable` binders are not resolved by the text extractor. Every entry uses the full search scope and `f1ea145` above. For Gronwall and DiscreteHalanay the file-level result is **NONE**, action **NOTE ONLY**; for WeightUpdate the file-level result is **CAVEAT ONLY** (`RES-FREEZE-GATED`), action **NOTE ONLY**. The handoff draft rows below are separate candidate proposals. No Lean build, axiom check, CI log retrieval, or engine run was performed in this addendum.

### GronwallEnvelope.lean @ `f1ea145`

#### `false_upper_no_rho_nonneg` — line 334 @ `f1ea145`

```lean
theorem false_upper_no_rho_nonneg :
    ¬ ∀ (B lam d : ℕ → ℝ) (ρ : ℝ), 0 ≤ B 0 → (∀ n, lam n ≤ 1) →
      (∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) → ∀ n,
      B n ≤ ρ ^ n * B 0 + ∑ k ∈ range n, ρ ^ (n - 1 - k) * max 0 (d k)
```

Says: The proposed universal upper envelope fails when the nonnegative rho assumption is omitted. It does not rule out every alternative bound for negative rho.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_upper_no_start_nonneg` — line 344 @ `f1ea145`

```lean
theorem false_upper_no_start_nonneg :
    ¬ ∀ (B lam d : ℕ → ℝ) (ρ : ℝ), 0 ≤ ρ → (∀ n, lam n ≤ 1) →
      (∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) → ∀ n,
      B n ≤ ρ ^ n * B 0 + ∑ k ∈ range n, ρ ^ (n - 1 - k) * max 0 (d k)
```

Says: The proposed universal upper envelope fails without nonnegativity of the initial value. It does not show all negative starts violate the envelope.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_upper_no_lam_le_one` — line 354 @ `f1ea145`

```lean
theorem false_upper_no_lam_le_one :
    ¬ ∀ (B lam d : ℕ → ℝ) (ρ : ℝ), 0 ≤ ρ → 0 ≤ B 0 →
      (∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) → ∀ n,
      B n ≤ ρ ^ n * B 0 + ∑ k ∈ range n, ρ ^ (n - 1 - k) * max 0 (d k)
```

Says: The universal upper envelope fails without the assumed upper bound on the gate factor. It does not establish failure for every gate factor above one.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_lower_no_kappa_nonneg` — line 365 @ `f1ea145`

```lean
theorem false_lower_no_kappa_nonneg :
    ¬ ∀ (B lam κ d : ℕ → ℝ) (ρ : ℝ), 0 ≤ ρ → (∀ n, κ n ≤ lam n) →
      (∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) → ∀ n,
      B 0 * ∏ i ∈ range n, (κ i * ρ) +
        ∑ k ∈ range n, κ k * d k * ∏ i ∈ Ico (k + 1) n, (κ i * ρ) ≤ B n
```

Says: The proposed universal lower envelope fails without a nonnegative floor. It does not exclude every lower bound with a negative floor.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_lower_no_rho_nonneg` — line 377 @ `f1ea145`

```lean
theorem false_lower_no_rho_nonneg :
    ¬ ∀ (B lam κ d : ℕ → ℝ) (ρ : ℝ), (∀ n, 0 ≤ κ n) → (∀ n, κ n ≤ lam n) →
      (∀ n, B (n + 1) = lam n * max 0 (ρ * B n + d n)) → ∀ n,
      B 0 * ∏ i ∈ range n, (κ i * ρ) +
        ∑ k ∈ range n, κ k * d k * ∏ i ∈ Ico (k + 1) n, (κ i * ρ) ≤ B n
```

Says: The proposed universal lower envelope fails without nonnegative rho. It does not refute all lower bounds for negative rho.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_upper_geom_rho_one` — line 393 @ `f1ea145`

```lean
theorem false_upper_geom_rho_one :
    ¬ ∀ (x : ℕ → ℝ) (ρ β : ℝ), 0 ≤ ρ → (∀ n, x (n + 1) ≤ ρ * x n + β) →
      ∀ n, x n - β / (1 - ρ) ≤ ρ ^ n * (x 0 - β / (1 - ρ))
```

Says: The stated geometric bound is not valid universally without excluding rho equal to one. It does not rule out a different bound at rho equal to one.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_upper_geom_rho_neg` — line 401 @ `f1ea145`

```lean
theorem false_upper_geom_rho_neg :
    ¬ ∀ (x : ℕ → ℝ) (ρ β : ℝ), ρ < 1 → (∀ n, x (n + 1) ≤ ρ * x n + β) →
      ∀ n, x n - β / (1 - ρ) ≤ ρ ^ n * (x 0 - β / (1 - ρ))
```

Says: The stated geometric bound is not valid universally if rho is allowed to be negative. It does not rule out all bounds for negative rho.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_envelope_gamma_dt_gt_one` — line 419 @ `f1ea145`

```lean
theorem false_envelope_gamma_dt_gt_one :
    ¬ ∀ (B D : ℕ → Fin 2 → Fin 2 → ℝ), (∀ n, B (n + 1) = stepM pH (D n) (B n)) →
      (∀ n i j, D n i j = D n j i) → (∀ i j, B 0 i j = B 0 j i) → ∀ {i j : Fin 2}, i ≠ j →
      0 ≤ B 0 i j → ∀ n, B n i j ≤ (1 - pH.γ * pH.dt) ^ n * B 0 i j +
        ∑ k ∈ range n, (1 - pH.γ * pH.dt) ^ (n - 1 - k) * max 0 (pH.dt * D k i j)
```

Says: A signed-rho matrix upper-envelope statement fails for the specified pH instance. It does not refute the separate positive-part upper envelope.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `symM_pH_zero_drive` — line 438 @ `f1ea145`

```lean
theorem symM_pH_zero_drive (X : Fin 2 → Fin 2 → ℝ) (hX : ∀ a b, 0 ≤ X a b) :
    symM pH 0 X = fun _ _ => 0
```

Says: With nonnegative input and zero drive the pH symmetric proposal is zero. It does not assert this for arbitrary negative input.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `orbitPH_one` — line 451 @ `f1ea145`

```lean
theorem orbitPH_one : orbitPH 1 = fun _ _ => 0
```

Says: The specified probe orbit is the zero matrix at step one. It does not state this for arbitrary trajectories.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `orbitPH_two` — line 456 @ `f1ea145`

```lean
theorem orbitPH_two : orbitPH 2 = fun _ _ => 0
```

Says: The specified probe orbit is the zero matrix at step two. It does not state this for arbitrary trajectories.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `appliedFactor_pH_zero` — line 463 @ `f1ea145`

```lean
theorem appliedFactor_pH_zero : appliedFactor pH (fun _ _ : Fin 2 => (0 : ℝ)) 0 1 = 1
```

Says: For the specified zero state and edge, the pH applied gate factor equals one. It does not say that the factor is one for all states.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_lower_envelope_gamma_dt_gt_one` — line 470 @ `f1ea145`

```lean
theorem false_lower_envelope_gamma_dt_gt_one :
    ¬ ∀ (B D : ℕ → Fin 2 → Fin 2 → ℝ) (κ : ℕ → ℝ), (∀ n, B (n + 1) = stepM pH (D n) (B n)) →
      (∀ n i j, D n i j = D n j i) → (∀ i j, B 0 i j = B 0 j i) → ∀ {i j : Fin 2}, i ≠ j →
      (∀ n, 0 ≤ κ n) → (∀ n, κ n ≤ appliedFactor pH (symM pH (D n) (B n)) i j) → ∀ n,
      B 0 i j * ∏ m ∈ range n, (κ m * (1 - pH.γ * pH.dt)) +
        ∑ k ∈ range n, κ k * (pH.dt * D k i j) * ∏ m ∈ Ico (k + 1) n, (κ m * (1 - pH.γ * pH.dt)) ≤
        B n i j
```

Says: The signed-rho lower-envelope formulation fails for the specified pH instance. It does not rule out every lower bound when gamma times dt exceeds one.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_variant_gate_after_drive` — line 501 @ `f1ea145`

```lean
theorem false_variant_gate_after_drive :
    ¬ ∀ (D Bm : Fin 2 → Fin 2 → ℝ), (∀ i j, D i j = D j i) → (∀ i j, Bm i j = Bm j i) →
      ∀ {i j : Fin 2}, i ≠ j → stepM pE D Bm i j =
        max 0 (appliedFactor pE (symM pE D Bm) i j * ((1 - pE.γ * pE.dt) * Bm i j) +
          pE.dt * D i j)
```

Says: The proposed formula that applies the gate factor to the decayed state but not the drive is not universally the matrix step. It does not say that the two expressions differ on every input.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

### DiscreteHalanay.lean @ `f1ea145`

#### `aE_nonneg` — line 526 @ `f1ea145`

```lean
theorem aE_nonneg : 0 ≤ aE
```

Says: The selected example coefficient aE is nonnegative. It does not constrain an arbitrary coefficient a.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `bE_nonneg` — line 527 @ `f1ea145`

```lean
theorem bE_nonneg : 0 ≤ bE
```

Says: The selected example coefficient bE is nonnegative. It does not constrain an arbitrary coefficient b.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `qE_lt_one` — line 528 @ `f1ea145`

```lean
theorem qE_lt_one : aE + bE < 1
```

Says: The sum of the selected example coefficients is strictly below one. It does not assert this for every coefficient pair.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `qE_val` — line 529 @ `f1ea145`

```lean
theorem qE_val : aE + bE = 5 / 6
```

Says: The selected example coefficient sum equals five sixths. It does not identify coefficients for the engine.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `windowMax_d1` — line 562 @ `f1ea145`

```lean
theorem windowMax_d1 (u : ℕ → ℝ) (n : ℕ) (hn : 1 ≤ n) :
    windowMax u n 1 = max (u (n - 1)) (u n)
```

Says: For a positive index, the delay-one window maximum is the maximum of the current and preceding entries. It does not assert the same formula at index zero.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uHold1_step` — line 570 @ `f1ea145`

```lean
theorem uHold1_step {n : ℕ} (hn : 1 ≤ n) :
    uHold1 (n + 1) = aE * uHold1 n + bE * windowMax uHold1 n 1
```

Says: The selected hold sequence satisfies the example delay-one recurrence from index one. It does not establish the recurrence for an arbitrary sequence or at index zero.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uSpike1_step` — line 578 @ `f1ea145`

```lean
theorem uSpike1_step {n : ℕ} (hn : 1 ≤ n) :
    uSpike1 (n + 1) = aE * uSpike1 n + bE * windowMax uSpike1 n 1
```

Says: The selected spike sequence satisfies the example delay-one recurrence from index one. It does not establish the recurrence for arbitrary sequences or at index zero.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uNeg_step` — line 586 @ `f1ea145`

```lean
theorem uNeg_step {n : ℕ} (hn : 1 ≤ n) :
    uNeg (n + 1) = aE * uNeg n + bE * windowMax uNeg n 1
```

Says: The selected negative sequence satisfies the example delay-one recurrence from index one. It does not say its initial maximum is nonnegative.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uNeg_two` — line 594 @ `f1ea145`

```lean
theorem uNeg_two : uNeg 2 = - (5 / 6)
```

Says: The negative witness has value minus five sixths at index two. It does not state an arbitrary sequence value.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uNeg_three` — line 598 @ `f1ea145`

```lean
theorem uNeg_three : uNeg 3 = - (25 / 36)
```

Says: The negative witness has value minus twenty-five thirty-sixths at index three. It does not state an arbitrary sequence value.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uNeg_initMax` — line 603 @ `f1ea145`

```lean
theorem uNeg_initMax : initMax uNeg 1 = -1
```

Says: The negative witness has initial delay-one maximum minus one. It does not satisfy the nonnegative initial-maximum hypothesis.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uHold1_initMax` — line 613 @ `f1ea145`

```lean
theorem uHold1_initMax : initMax uHold1 1 = 1
```

Says: The hold witness has initial delay-one maximum one. It does not give the initial maximum of an arbitrary sequence.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uSpike1_initMax` — line 621 @ `f1ea145`

```lean
theorem uSpike1_initMax : initMax uSpike1 1 = 1
```

Says: The spike witness has initial delay-one maximum one. It does not identify its delay-zero initial maximum.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uSpike1_initMax_short` — line 629 @ `f1ea145`

```lean
theorem uSpike1_initMax_short : initMax uSpike1 0 = 0
```

Says: The spike witness has delay-zero initial maximum zero. It does not say its delay-one initial maximum is zero.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uLate_initMax` — line 632 @ `f1ea145`

```lean
theorem uLate_initMax : initMax uLate 1 = 1
```

Says: The late witness has initial delay-one maximum one. It does not generalize to arbitrary sequences.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `uLate_nonneg` — line 640 @ `f1ea145`

```lean
theorem uLate_nonneg (n : ℕ) : 0 ≤ uLate n
```

Says: Every term of the late witness is nonnegative. It does not establish a delayed recurrence for every nonnegative sequence.
Ledger: **NONE** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

### WeightUpdate.lean @ `f1ea145`

#### `pdriveRow_Xo` — line 512 @ `f1ea145`

```lean
theorem pdriveRow_Xo {a : ℝ} (ha : 0 ≤ a) (i : Fin 2) : pdriveRow (Xo a) i = a
```

Says: For a nonnegative scalar, the specified two-node witness has positive-drive row sum equal to that scalar. It does not give the row sum of arbitrary drive matrices.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `not_gateOn_symM_Xn` — line 530 @ `f1ea145`

```lean
theorem not_gateOn_symM_Xn : ¬ GateOnX pE (symM pE (Xo 0) Xn)
```

Says: The specified symmetric proposal does not trigger the pE gate. It does not assert that all proposals leave the gate off.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `Xr_nonneg` — line 553 @ `f1ea145`

```lean
theorem Xr_nonneg (i j : Fin 2) : 0 ≤ Xr i j
```

Says: Every entry of the specified Xr witness is nonnegative. It does not say that Xr satisfies the capacity row bound.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `gateOn_Xr` — line 556 @ `f1ea145`

```lean
theorem gateOn_Xr : GateOnX pE Xr
```

Says: The specified Xr witness triggers the pE gate. It does not assert that every nonnegative matrix triggers the gate.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_trajectory_symmetric_no_start` — line 594 @ `f1ea145`

```lean
theorem false_trajectory_symmetric_no_start :
    ¬ orbit (fun _ => Xo 0) Xn 0 0 1 = orbit (fun _ => Xo 0) Xn 0 1 0
```

Says: The displayed orbit is not symmetric at its initial time. It does not refute symmetry propagation from a symmetric start.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_trajectory_diag_no_start` — line 600 @ `f1ea145`

```lean
theorem false_trajectory_diag_no_start :
    ¬ orbit (fun _ => Xo 0) (fun _ _ => 1) 0 0 0 = 0
```

Says: The displayed orbit has a nonzero diagonal at its initial time. It does not refute zero-diagonal propagation from a zero-diagonal start.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_trajectory_nonneg_no_start` — line 606 @ `f1ea145`

```lean
theorem false_trajectory_nonneg_no_start :
    ¬ 0 ≤ orbit (fun _ => Xo 0) (fun _ _ => -1) 0 0 0
```

Says: The displayed orbit has a negative entry at its initial time. It does not refute nonnegativity from a nonnegative start.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_good_no_start` — line 613 @ `f1ea145`

```lean
theorem false_good_no_start : ¬ Good pE (orbit (fun _ => Xo 0) (Xo 1) 0)
```

Says: The specified initial orbit state is not Good at pE. It does not say later states cannot become Good.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `good_zero` — line 626 @ `f1ea145`

```lean
theorem good_zero : Good pE (fun _ _ : Fin 2 => (0 : ℝ))
```

Says: The two-node zero matrix is Good at pE. It does not say every matrix is Good.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `witness_on_instance` — line 635 @ `f1ea145`

```lean
theorem witness_on_instance : ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Bon n 0 1
```

Says: The specified two-node Bon orbit eventually remains above three twenty-fifths on edge zero-one. It does not establish this for the twelve-node engine.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_on_no_gap` — line 653 @ `f1ea145`

```lean
theorem false_on_no_gap : ¬ ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Boff n 0 1
```

Says: The displayed Boff witness does not eventually stay above three twenty-fifths. It does not refute the ON theorem when its gap assumptions hold.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_on_no_gap_from` — line 660 @ `f1ea145`

```lean
theorem false_on_no_gap_from : ¬ ∃ N, ∀ n ≥ N, (3 / 25 : ℝ) < Boff (1 + n) 0 1
```

Says: The shifted Boff witness does not eventually stay above three twenty-fifths. It does not refute the shifted ON theorem under its full assumptions.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_off_no_gap` — line 670 @ `f1ea145`

```lean
theorem false_off_no_gap : ¬ ∃ N, ∀ n ≥ N, Bon n 0 1 < (3 / 25 : ℝ)
```

Says: The displayed Bon witness does not eventually stay below three twenty-fifths. It does not refute the OFF theorem when its gap assumptions hold.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

#### `false_off_no_gap_from` — line 677 @ `f1ea145`

```lean
theorem false_off_no_gap_from : ¬ ∃ N, ∀ n ≥ N, Bon (1 + n) 0 1 < (3 / 25 : ℝ)
```

Says: The shifted Bon witness does not eventually stay below three twenty-fifths. It does not refute the shifted OFF theorem under its full assumptions.
Ledger: **CAVEAT ONLY** (all 13 fields, 80 rows, exact terms and scope above, `f1ea145`). Proposal: **NOTE ONLY**.

## Three misquotes: corrected signatures

These verbatim signatures and JSON line numbers supersede the handoff quotations; other explanations remain attributed to the handoff subject to REVIEW-3. In particular the `Freeze` hypothesis is `≤`, the matrix derivative has `dt * ∑`, and the WeightUpdate binder is `hS`.

### `Freeze.lean` / `eventually_on` — line 78 @ `f1ea145`

```lean
theorem eventually_on (x : ℕ → ℝ) (ρ β Bc : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hstep : ∀ n, ρ * x n + β ≤ x (n + 1)) (hgap : Bc < β / (1 - ρ)) :
    ∃ N, ∀ n ≥ N, Bc < x n
```

### `MatrixPhaseBridge.lean` / `matrix_head_direction` — line 113 @ `f1ea145`

```lean
theorem matrix_head_direction (n d : ℕ) (dt omega Omega theta : ℝ)
    (W : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => matrixHead n d dt omega W
      (EngineStepRef.orbitPath n dt Omega theta v t) i)
      (v 0 i + dt * ∑ j : Fin n,
        W i j * (Real.cos ((d : ℝ) * dt * Omega) * (v d j - v 0 i))) 0
```

### `WeightUpdate.lean` / `onGap_iff` — line 451 @ `f1ea145`

```lean
theorem onGap_iff (S : ℝ) (hS : 0 ≤ S) : 3 / 25 < onGap S ↔ S < Sstar
```

## Authoritative line index for all eight files

These 209 line numbers at `f1ea145` come from the Integrator extraction JSON; they supersede every line number in the handoff, including the 30 erroneous ones identified by REVIEW-3 F4. Each name links conceptually to the matching handoff section; the 44 entries above supply the missing individual quotations and interpretations. The extractor is text-based, not Lean elaboration.

### `GronwallEnvelope.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `gronwall_const` | 78 |
| `scalar_envelope_upper` | 93 |
| `scalar_envelope_lower` | 119 |
| `scalar_envelope_upper_pos` | 143 |
| `edge_recurrence` | 172 |
| `stepM_edge_envelope_upper` | 181 |
| `stepM_edge_envelope_lower` | 195 |
| `stepM_edge_envelope_upper_pos` | 215 |
| `pE_rho` | 235 |
| `geom_chrono` | 238 |
| `stepM_edge_envelope_pE` | 253 |
| `probe_envelope_pE_orbit` | 279 |
| `upper_geom_via_gronwall` | 292 |
| `upper_geom_statement_eq` | 309 |
| `upper_geom_of_ne_one` | 320 |
| `false_upper_no_rho_nonneg` | 334 |
| `false_upper_no_start_nonneg` | 344 |
| `false_upper_no_lam_le_one` | 354 |
| `false_lower_no_kappa_nonneg` | 365 |
| `false_lower_no_rho_nonneg` | 377 |
| `false_upper_geom_rho_one` | 393 |
| `false_upper_geom_rho_neg` | 401 |
| `false_envelope_gamma_dt_gt_one` | 419 |
| `symM_pH_zero_drive` | 438 |
| `orbitPH_one` | 451 |
| `orbitPH_two` | 456 |
| `appliedFactor_pH_zero` | 463 |
| `false_lower_envelope_gamma_dt_gt_one` | 470 |
| `false_variant_gate_after_drive` | 501 |

### `DiscreteHalanay.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `intervalMax_le` | 95 |
| `le_intervalMax` | 100 |
| `initMax_le` | 106 |
| `le_initMax` | 109 |
| `windowMax_le` | 113 |
| `le_windowMax` | 117 |
| `u_le_windowMax` | 121 |
| `initMax_eq_windowMax` | 124 |
| `step_le_window` | 137 |
| `stay_nonpos` | 151 |
| `future_le_of_window_nonneg` | 192 |
| `block_end_succ` | 239 |
| `discrete_halanay` | 246 |
| `discrete_halanay_of_nonneg` | 337 |
| `discrete_halanay_d0` | 352 |
| `windowMax_delay_zero` | 367 |
| `initMax_delay_zero` | 370 |
| `discrete_halanay_d0_of_initMax` | 376 |
| `discrete_halanay_decay` | 395 |
| `discrete_halanay_geom` | 414 |
| `probe_initMax_spike` | 471 |
| `probe_windowMax_values` | 486 |
| `probe_blockPow_values` | 506 |
| `aE_nonneg` | 526 |
| `bE_nonneg` | 527 |
| `qE_lt_one` | 528 |
| `qE_val` | 529 |
| `windowMax_d1` | 562 |
| `uHold1_step` | 570 |
| `uSpike1_step` | 578 |
| `uNeg_step` | 586 |
| `uNeg_two` | 594 |
| `uNeg_three` | 598 |
| `uNeg_initMax` | 603 |
| `uHold1_initMax` | 613 |
| `uSpike1_initMax` | 621 |
| `uSpike1_initMax_short` | 629 |
| `uLate_initMax` | 632 |
| `uLate_nonneg` | 640 |
| `false_bound_neg_initMax` | 658 |
| `false_bound_wrong_exponent` | 675 |
| `false_bound_short_window` | 693 |
| `false_step_starts_late` | 711 |
| `false_decay_at_q_one` | 736 |
| `false_bound_no_a_nonneg` | 770 |
| `false_bound_no_b_nonneg` | 797 |
| `false_bound_base_a` | 819 |

### `WeightUpdate.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `pdrive_nonneg` | 111 |
| `pdriveRow_nonneg` | 116 |
| `preM_eq_affine` | 120 |
| `symM_eq_clip` | 126 |
| `symM_eq_source_proposal` | 139 |
| `symM_entry_upper` | 148 |
| `rowM_le_upper` | 164 |
| `rowM_le_envelope` | 176 |
| `gateM_eq_mul_appliedFactor` | 187 |
| `stepM_eq_mul_appliedFactor` | 197 |
| `stepM_scalar_recurrence` | 204 |
| `appliedFactor_le_one` | 212 |
| `appliedFactor_nonneg` | 219 |
| `appliedFactor_lower` | 231 |
| `envelope_nonneg` | 244 |
| `edgeFloor_pos` | 249 |
| `edgeFloor_le_one` | 256 |
| `stepM_factor_lower` | 262 |
| `good_step` | 279 |
| `trajectory_symmetric` | 286 |
| `trajectory_zero_diag` | 294 |
| `trajectory_nonneg` | 302 |
| `trajectory_feasible_from_first` | 310 |
| `trajectory_good_of_start` | 315 |
| `edge_eventually_off_from` | 329 |
| `edge_eventually_on_from` | 349 |
| `edge_eventually_off` | 374 |
| `edge_eventually_on` | 387 |
| `onGap_of_ge` | 420 |
| `onGap_of_lt` | 438 |
| `onGap_iff` | 451 |
| `onGap_N12_fails` | 472 |
| `onGap_N12_value` | 476 |
| `onGap_five_neighbours` | 481 |
| `onGap_six_neighbours_fail` | 486 |
| `false_gap_at_threshold` | 491 |
| `pdriveRow_Xo` | 512 |
| `false_rowM_upper_no_hh1` | 516 |
| `symM_pE_Xn` | 526 |
| `not_gateOn_symM_Xn` | 530 |
| `false_recurrence_no_symm` | 536 |
| `Xr_nonneg` | 553 |
| `gateOn_Xr` | 556 |
| `false_factor_lower_no_rowbound` | 561 |
| `false_factor_lower_no_drivebounds` | 577 |
| `false_trajectory_symmetric_no_start` | 594 |
| `false_trajectory_diag_no_start` | 600 |
| `false_trajectory_nonneg_no_start` | 606 |
| `false_good_no_start` | 613 |
| `good_zero` | 626 |
| `witness_on_instance` | 635 |
| `witness_off_instance` | 644 |
| `false_on_no_gap` | 653 |
| `false_on_no_gap_from` | 660 |
| `false_off_no_gap` | 670 |
| `false_off_no_gap_from` | 677 |
| `witness_trajectory_not_good_at_zero` | 685 |

### `Freeze.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `upper_geom` | 40 |
| `eventually_off` | 58 |
| `eventually_on` | 78 |
| `edge_eventually_off` | 89 |
| `edge_eventually_on` | 117 |
| `edge_off` | 144 |
| `edge_on` | 158 |

### `EngineWitness.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `engineGate_pE` | 51 |
| `prop_BE` | 54 |
| `sE_lt_one` | 59 |
| `sc_BE` | 62 |
| `gateOn_BE` | 68 |
| `clip_BE` | 71 |
| `hc1_BE` | 81 |
| `engine_nonvacuous` | 108 |
| `engine_false_no_gamma` | 136 |
| `ctrlX_mem` | 164 |
| `prop_BW` | 167 |
| `prop_BW_plus` | 170 |
| `sc_two_le` | 176 |
| `engine_rel_strictly_weaker` | 191 |

### `EngineStepRef.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `orbit_invariant` | 52 |
| `neighbor_derivative` | 78 |
| `head_derivative_raw` | 98 |
| `head_derivative_block` | 120 |
| `phase_step_head` | 137 |
| `history_derivative` | 146 |
| `two_node_probe` | 160 |
| `self_coupling_probe` | 172 |
| `adjacent_history_probe` | 183 |
| `clipping_probe` | 194 |
| `probe_clippedWeight_values` | 211 |
| `probe_phaseHead_value` | 220 |
| `probe_phaseHead_negative_weight` | 227 |
| `probe_phaseStep_values` | 237 |
| `probe_orbitPath_value` | 249 |
| `false_orbit_backward` | 253 |
| `false_orbit_no_frequency` | 268 |
| `false_block_no_pos` | 282 |
| `false_history_no_shift` | 295 |
| `false_neighbor_current_slot` | 307 |

### `MatrixPhaseBridge.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `matrix_to_scalar` | 47 |
| `matrix_circle_bridge` | 94 |
| `matrix_head_direction` | 113 |
| `probeW_mean` | 143 |
| `probeW_nonuniform` | 148 |
| `nonuniform_counterexample` | 152 |
| `inconsistent_counterexample` | 161 |
| `probe_matrixHead_value` | 195 |
| `probe_engineStep_shift` | 199 |
| `probe_engineStep_head` | 208 |
| `probe_refInput_values` | 217 |
| `false_bridge_no_consistent` | 222 |
| `false_scalar_no_uniform` | 234 |
| `false_head_direction_no_cos` | 243 |

### `Bridge.lean` @ `f1ea145`

| Declaration | Line |
|---|---:|
| `toR_apply` | 61 |
| `incCoeff_eq_inc` | 66 |
| `incAct_toR_eq_mulVec` | 76 |
| `incAct_toR_eq_zero_iff` | 83 |
| `G3_eq_pinned` | 92 |
| `G3_loopless` | 94 |
| `vRay_eq_pinned` | 97 |
| `vRay_two_eq_vCtrl` | 103 |
| `incAct_G3_ctrlRow` | 108 |
| `CtrlJ01.forced` | 120 |
| `ctrlJ01_001` | 135 |
| `ctrlJ01_101` | 138 |
| `ctrlJ01_ctrlPlus_two` | 141 |
| `inCtrlKer_iff_rows` | 145 |
| `inCtrlKer_iff_CCtrl` | 161 |
| `inCtrlKer_iff_exists_smul_vCtrl` | 177 |
| `inCtrlKer_iff_smul_vCtrl` | 184 |
| `sc_ctrl_eq_of_PPerp_eq` | 196 |
| `stepB_add_smul_vCtrl` | 216 |
| `false_bridge_wrong_vector` | 233 |
| `false_bridge_any_ctrl` | 244 |

## Replacement draft rows — proposals only

These supersede the handoff wording; the project seats decide identifiers, evidence scope and artifact status. No `artifact_status` is proposed and no registry is edited. They describe source-level statements at `f1ea145`, not a claim that Lean or Python was run here.

**`LEAN-GATE-BRIDGE-P3` (replacement draft).** The Lean bridge relates the gate incidence action and selected K3 controller/ray objects to **verbatim restated copies compiled under `AIEFGateCore/Pinned/`**, and states a gate perturbation result along the restated controller direction under its listed hypotheses. Equality of those copies to the `lean/AIEFProofs` originals is a textual-check matter for `tools/ci/check_pinned_restatement.py`, not an equality proved by this Lean bridge; that check is **NOT RUN** here. K3 and the stated controller restrictions apply; no claim is made that the engine selects that controller or perturbation. Proposed evidence: `lean/AIEFGateCore/AIEFGateCore/Bridge.lean`.

**`LEAN-H13-HALANAY` (replacement draft).** Given the precise hypotheses of `discrete_halanay` including nonnegative `a`, `b`, `a+b < 1`, nonnegative initial window maximum and the delayed step inequality **for every `n ≥ d`**, the scalar sequence obeys the stated block-power bound; the exponential decay and pointwise-nonnegative variants are separate corollaries. `false_decay_at_q_one` refutes the **decay corollary** at `q=1`; it does not refute the main bound at `a+b ≤ 1`, whose extension is not established here. These statements concern abstract exact-real scalar sequences, not verified engine trajectories. Proposed evidence: `lean/AIEFGateCore/AIEFGateCore/DiscreteHalanay.lean`.

**`LEAN-GATE-FLOOR-THRESHOLD` (replacement draft).** The formalized row and gate-factor bounds in `WeightUpdate.lean` are conditional on their individual theorem hypotheses, including a feasible state and applicable drive-row bounds for the edge-floor result; the file also gives a frozen-parameter ON-gap threshold and specified two-node ON/OFF witnesses. Its **13 `false_*` declarations at `f1ea145`** show failures of stated variants in their respective witnesses, not that every hypothesis in every result is logically necessary. Drive bands and gate-floor conditions are not shown to hold along actual engine trajectories. Proposed evidence: `lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean`.

**`LEAN-H9-ENVELOPES` (replacement draft).** Under the stated nonnegativity, gate and recurrence hypotheses, the file gives exact-real scalar and matrix-edge envelopes, including a positive-part upper-bound variant and a frozen-parameter example; its ten `false_*` declarations at `f1ea145` refute the particular weakened statements shown, not all conceivable alternatives. The arbitrary drive assumptions are not proved for the coupled engine. Proposed evidence: `lean/AIEFGateCore/AIEFGateCore/GronwallEnvelope.lean`.

**`LEAN-GATE-NONVACUOUS` (retained, proposal only).** `EngineWitness.lean` supplies specified exact-real instances for the gate and a witness that no endpoint controller satisfies the all-edge kernel condition in that instance; this is non-vacuity of the stated formal examples, not evidence that the engine enters those states. Proposed evidence: `lean/AIEFGateCore/AIEFGateCore/EngineWitness.lean`.

## Part B addendum: diagonal and handoff correction

At `f1ea145`, the engine zeros the unprojected diagonal at `aief_experiment_engine_v1.py:797`; if the subsequent endpoint scales are finite, multiplying a zero diagonal entry by the scale minimum leaves it zero, so `np.fill_diagonal(B_projected, 0.0)` at line 813 is a no-op in that case. This is a source-level conditional argument, not a guarantee about NaN or infinite arithmetic; engine NOT RUN. The Part B scaling verdict remains **MIRRORS conditionally** under the edge/matrix and arithmetic qualifications. The handoff claim that Lean says nothing about the `GateOn`/`pre_violation` branch is superseded: `GateMap.lean:133–140` defines `GateOn` and applies it in `stepB`; the Integrator Part B already records that correspondence.

## Review boundary

This addendum completes the 44 previously unexpanded entries in conjunction with the handoff and resolves the identified quotation, line, coverage and draft issues. The other 165 interpretations are attributed to the handoff and are not newly certified declaration-by-declaration here; REVIEW-3 reports its own spot-check limits. Second Auditor review remains required before Wave 3. NOT RUN: Lean build, axiom checks, engine execution, pinned-restatement script. No new theorems, research, registry edit, or PR.
