# Researcher 001 (Second Auditor): non-author check of REVIEW-3 (Integrator Wave 2 + Chronicler Part A handoff)

Date: 2026-12-05 ~01:45 GMT. Checker: Researcher 001 (Second Auditor). Not an author of any file checked.
Targets on `audit-inbox`: `0dbbabe` (lift), `6e8bbb5` (REVIEW-3, TRIAGE, STATE), `ca2f621` (TRIAGE placeholder fix).
Subject for every count: `main` `f1ea145`. Sources: `arena/d4a487cc-aiefs` @ `629e283`, `arena/52cc6689-aiefs` @ `3fbe09d`.
Method limits: no deposited script was run (Integrator `wave2_extract.py` was not executed). No Lean build, no engine run.
Counts come from my own comment-stripping Lean scanner and claims.csv search, written outside the repo.
Routing note: the owner pasted DIRECTION-02 into the Chronicler session by mistake; nobody is blamed for that.

## Verdict: CLEAN WITH NOTES

The lift is byte-identical and add-only. The headline numbers hold: 209 / 0 private, the 3 misquotes, the 30 wrong
line numbers, the 64/145 file-level split, the 13 `false_*`, Part B MIRRORS (conditional) and the GateOn refutation.
REVIEW-3 has **six factual errors or overstatements** (C1-C6 below). None changes the lift decision. C1 changes what
the Integrator is asked to do in N3, and C2/C3 change how the Freeze verdict finding should be worded.

## 1. Commits

| Check | Result |
|---|---|
| `0dbbabe` adds only files | 26 files, all `A`, no `M`/`D`; parent `1b2f079` |
| Integrator count / identity | 7 files; each blob hash equals the blob at the same path in `629e283` (5 in `2026-12-05_wave2_gatecore/`, 2 in `Arena_Integrator_01/evidence_files/`; the dispatch wording "7 files into wave2_gatecore/" is loose, REVIEW-3 F1 states it correctly). `git diff 5729b92 629e283` = exactly these 7 paths |
| Chronicler count / identity | 19 files; each blob hash equals `3fbe09d` at the same path; diff vs merge base `2f65a89` touches nothing outside the handoff folder; 13 commits `7d22b6f..3fbe09d` |
| `6e8bbb5` | normal child of `0dbbabe`; adds REVIEW-3 (new file); TRIAGE.md and STATE.md get exactly one added line each, no removed lines. No history rewrite |
| `ca2f621` | normal child of `6e8bbb5`; only change: `$LIFT` -> `0dbbabe` in the same TRIAGE row |
| Identities | all 19 source commits and the 3 targets use the GitHub noreply address |

## 2. Per-claim findings

**2a. 209 / 0 private: CONFIRMED, wording note.** Scope = DIRECTION-02 Part A: the 8 files in
`lean/AIEFGateCore/AIEFGateCore/`, top-level `theorem`/`lemma`. My scan strips `/- -/` and `--` comments first, then
matches modifiers and `@[...]`. Theorem/lemma: Gronwall 29, DiscreteHalanay 47, WeightUpdate 57, Freeze 7 (6 theorem +
1 lemma), EngineWitness 14, EngineStepRef 20, MatrixPhaseBridge 14, Bridge 21 = **209**; `private` = **0** (no
occurrence of the word in any of the 8 files). Explanation of the naive 59/20 confirmed: `WeightUpdate.lean:652,669` are
docstring lines starting with "theorem", and `Bridge.lean:61` is `@[simp] theorem toR_apply`. The Integrator JSON's
209 names and lines match mine **209/209**.
Note: the same files also hold 53 `def`, 1 `structure`, 4 `example` (267 items total). TRIAGE and STATE say
"209 declarations"; it should say "209 top-level theorems/lemmas" (REVIEW-3's own table says that).

**2b. Ledger split / "inverted": numbers partly right, "inverted" OVERSTATED (C2, C3).**
`claims.csv` @ f1ea145: 80 rows, 13 fields. `supporting_artifacts` names no AIEFGateCore file, so SUPPORT = 0 (CONFIRMED).
`Freeze.lean` and `WeightUpdate.lean` are named only in `RES-FREEZE-GATED.scope_boundary_and_caveat`. Six files have
zero hits (also on Halanay, Gronwall, nonvacuous, edgeFloor, Sstar, stepM, GateMap, GateOn): CONFIRMED.
Correct splits, one per rule:
- **File level** (file named in a field, so all its theorems are CAVEAT ONLY): **64 / 145** (7 + 57). REVIEW-3 is right.
  This is the most defensible headline, because the only real ledger mention names files, not declarations.
- **Literal declaration-name rule** (the rubric the handoff's STATUS states: "the name appears in some other field"):
  **7 / 202**. The 7 are Freeze `upper_geom`, `eventually_off`, `eventually_on`, `edge_eventually_off`,
  `edge_eventually_on` and WeightUpdate `edge_eventually_off`, `edge_eventually_on`. All 7 hit only
  `LEAN-FREEZE-CORE.statement`, which names the `FreezeCore.lean` declarations.
- **Handoff's 11 / 198** (Freeze 5 by name, WeightUpdate 6 by prose) matches no single rule. REVIEW-3 is right that
  the rule changes between files.

C2: "inverted in substance" is too strong. The handoff's Freeze 5/2 is exactly what its stated rule gives; the
departure from the rule is in WeightUpdate, not Freeze. Also, the 5 are not a bare name collision. `Freeze.lean`
says they are the FreezeCore statements "restated here with the same statements", textually checked by
`test_lean_gate_p4b.py`. The caveat text "its restatement in additive-drive form on the engine matrix step
(Freeze.lean)" can be read as covering all 7 (restatement = 5, additive-drive form = `edge_off`/`edge_on`).
REVIEW-3's reading (only `edge_off`/`edge_on` described) is one reading, not the only one. Better wording: "handoff
Freeze verdicts are incomplete (`edge_off`/`edge_on` missed) and the rule is inconsistent across files".
C3: "the header of its WeightUpdate file ... does not add up to 57" is **false arithmetic**: 2 + 6 + 49 = 57. The real
defect is that the header (8 CAVEAT / 49 NONE as written) contradicts the same file's footer and STATUS (6 / 51).
The footer's 6/51 is the right prose-route figure.
C4: F1 says "no `lean/AIEFGateCore` path in any field of any row". **False**: the string `lean/AIEFGateCore`
appears in `scope_boundary_and_caveat` of both `LEAN-FREEZE-CORE` and `RES-FREEZE-GATED`. It should read "in
`supporting_artifacts`". The SUPPORT 0 result is unaffected.

**2c. 3 misquotes: CONFIRMED exactly.** I compared all 165 ```lean blocks to the source (whitespace normalised):
162 verbatim, 3 not.
- `Freeze.eventually_on` (L78): quoted `ρ * x n + β ≥ x (n + 1)`, source `ρ * x n + β ≤ x (n + 1)`. Reversed
  hypothesis; the Integrator subset has `≤`.
- `MatrixPhaseBridge.matrix_head_direction`: quoted `dt */ ∑`, source `dt * ∑`.
- `WeightUpdate.onGap_iff`: quoted binder `hS0`, source `hS`.

**2d. "44 not quoted": count CONFIRMED, description WRONG for 30 of 44 (C1).** 44 theorems have no ```lean block:
Gronwall 14 (10 `false_*` + `symM_pH_zero_drive`, `orbitPH_one`, `orbitPH_two`, `appliedFactor_pH_zero`),
DiscreteHalanay 16 (`aE_nonneg` .. `uLate_nonneg`, section E), WeightUpdate 14. But **30 of them (all 16 DH + all 14 WU)
carry the full statement inline in a table cell, and 30/30 are verbatim** (DH section E is even headed "Statements
quoted in full"). Only the **14 Gronwall** rows have no quoted hypotheses and conclusion. What all 44 lack is a
per-declaration "Says / Does NOT say". So the handoff quotes 195 statements (165 blocks + 30 inline), 192 verbatim.
N3 should ask for: quotes for 14 Gronwall rows; says/does-NOT-say for all 44.

**2e. 30 wrong line numbers: CONFIRMED (count and per-file split), drift figure WRONG (C5).** Method: for each of the
209 names, take the first "`name` ... line N" or "| `name` | N |" in the handoff file and compare with my scan; every
name was found. DiscreteHalanay 27, Gronwall 2, EngineStepRef 1; the other five files are all right. REVIEW-3 says
drift "up to about 24 lines"; the maximum is **34** (`uLate_nonneg` 674 vs 640). Full list (handoff line, true line,
difference):

| File | Theorem | Handoff | True | Δ |
|---|---|---|---|---|
| GronwallEnvelope | `geom_chrono` | 240 | 238 | +2 |
| GronwallEnvelope | `upper_geom_of_ne_one` | 325 | 320 | +5 |
| DiscreteHalanay | `discrete_halanay_geom` | 411 | 414 | -3 |
| DiscreteHalanay | `probe_windowMax_values` | 487 | 486 | +1 |
| DiscreteHalanay | `probe_blockPow_values` | 508 | 506 | +2 |
| DiscreteHalanay | `aE_nonneg` | 530 | 526 | +4 |
| DiscreteHalanay | `bE_nonneg` | 531 | 527 | +4 |
| DiscreteHalanay | `qE_lt_one` | 532 | 528 | +4 |
| DiscreteHalanay | `qE_val` | 533 | 529 | +4 |
| DiscreteHalanay | `windowMax_d1` | 569 | 562 | +7 |
| DiscreteHalanay | `uHold1_step` | 578 | 570 | +8 |
| DiscreteHalanay | `uSpike1_step` | 590 | 578 | +12 |
| DiscreteHalanay | `uNeg_step` | 602 | 586 | +16 |
| DiscreteHalanay | `uNeg_two` | 614 | 594 | +20 |
| DiscreteHalanay | `uNeg_three` | 618 | 598 | +20 |
| DiscreteHalanay | `uNeg_initMax` | 626 | 603 | +23 |
| DiscreteHalanay | `uHold1_initMax` | 640 | 613 | +27 |
| DiscreteHalanay | `uSpike1_initMax` | 651 | 621 | +30 |
| DiscreteHalanay | `uSpike1_initMax_short` | 662 | 629 | +33 |
| DiscreteHalanay | `uLate_initMax` | 665 | 632 | +33 |
| DiscreteHalanay | `uLate_nonneg` | 674 | 640 | +34 |
| DiscreteHalanay | `false_bound_neg_initMax` | 679 | 658 | +21 |
| DiscreteHalanay | `false_bound_wrong_exponent` | 696 | 675 | +21 |
| DiscreteHalanay | `false_bound_short_window` | 714 | 693 | +21 |
| DiscreteHalanay | `false_step_starts_late` | 728 | 711 | +17 |
| DiscreteHalanay | `false_decay_at_q_one` | 742 | 736 | +6 |
| DiscreteHalanay | `false_bound_no_a_nonneg` | 762 | 770 | -8 |
| DiscreteHalanay | `false_bound_no_b_nonneg` | 777 | 797 | -20 |
| DiscreteHalanay | `false_bound_base_a` | 792 | 819 | -27 |
| EngineStepRef | `false_neighbor_current_slot` | 305 | 307 | -2 |

**2f. Five draft rows.** I agree with REVIEW-3: 4 of 5 rows overreach, 2 check out.
- (a) `LEAN-GATE-BRIDGE-P3`: overreach CONFIRMED. `Bridge.lean` imports `AIEFGateCore.Pinned.*` (L7-9) and its header
  says the copies are compiled "verbatim" with renamed namespace/imports. The draft lists
  `check_pinned_restatement.py` under supporting_artifacts, but its statement ("are the hash-pinned `lean/AIEFProofs`
  objects") still claims a Lean-level identity that only a text check (not run here) supports.
- (b) `LEAN-H13-HALANAY`: overreach CONFIRMED. `DiscreteHalanay.lean:59-60` predicts the written main bound SURVIVES
  at `a + b ≤ 1`; `false_decay_at_q_one` refutes only the decay form. The draft also drops the step guard
  `∀ n, d ≤ n →` (present in `discrete_halanay`, `_decay`, `_geom`).
- (c) `LEAN-GATE-FLOOR-THRESHOLD`: overreach CONFIRMED. The file has **13** `false_*`, not 5. Clause (ii) omits
  `stepM_factor_lower`'s hypotheses `hf : rowS Bm i ≤ cap`, symmetry of D and Bm, `0 ≤ Bm`, and the drive-row bounds
  `hSi`, `hSj`.
- (d) `LEAN-GATE-NONVACUOUS` and `LEAN-H9-ENVELOPES`: spot-checked against the source, no error found. cap =
  (1-5/100)/(3/2) = 19/30; `sE` = cap/(16/3 + 1/10^12); `BW` = (0, 8/3, 8/3); ρ = 1 - 15/1000·1/100 = 19997/20000;
  8/3 ÷ 19/30 ≈ 4.2; Gronwall has 10 `false_*`. I did not re-check every clause.

**2g. Part B: CONFIRMED with one precision note (C6 relates to 2h).** Engine sha256 at f1ea145 =
`ca4593fd…acdede` (matches the direction). Engine :795-797 clip, symmetrise, `fill_diagonal(B_unprojected, 0)`;
:803-805 `g_min_pre`, `pre_violation`; :810-813 `scale`, `minimum.outer`, second `fill_diagonal`. Lean GateMap: `scale`
L91, `incCoeff` L118, `incAct` L122, `gated` L130-131, `GateOn` L134-135, `stepB` L139-140. MIRRORS (conditional) holds.
fill_diagonal no-op: the diagonal of `B_unprojected` is 0.0 after :797. `row_sum_pre ≥ 0` (after `maximum(·,0)`) and
ε = 1e-12 > 0 make `scale` finite, so the diagonal of the product is 0.0·finite = 0.0, and :813 changes nothing.
Two precisions the Integrator should add:
- The claim needs **finite** row sums. If a row sum is inf/NaN, 0·inf = NaN and :813 is not a no-op. This is outside
  the exact-real model, but it belongs in the "does NOT say" sentence.
- In Lean the question is structural, not numeric. `gated` acts on an edge-indexed `E → ℝ` (loopless edges assumed by
  the bridge), so there is no diagonal to zero.

**2h. Handoff Part B line vs GateMap.lean:133-140: partly REFUTED, CONFIRMED with a fairness correction (C6).**
"Nothing in Lean speaks to the engine's GateOn / pre_violation branch (:805)" is refuted. L133-135 define `GateOn`
with the docstring "Engine gate test ... (engine `:804-805`)", and L138-140 `stepB` applies `gated` iff `GateOn` fires.
But "this line exists nowhere else" was explicitly scoped by the handoff to its own branch (`arena/52cc6689-aiefs`,
under `audit_inbox/`), and within that scope it is true. The Integrator's `82fa495` is on another branch (01:16:52 GMT,
11 m 49 s before `3fbe09d` at 01:28:41 GMT). Call it **superseded**, not refuted; REVIEW-3 half-says this already.

## 3. Other points in REVIEW-3
- F8 stamps: Integrator commits 01:07:57, 01:08:06, 01:08:23, 01:08:33, 01:16:52, 01:18:11 GMT. The 6-commit count
  and the order are CONFIRMED; I did not re-read the in-file "Written" stamps.
- F9 "51 of 57 in WeightUpdate" NONE is true only on the prose route. File-level, WeightUpdate is 57/57 CAVEAT. F9
  should say which rule it uses, because it opens with "After F2", which chose the file-level rule.
- No UNEXPLAINED anomalies found.

## Corrections requested (add-only, new dated file; do not edit REVIEW-3 or the lifted files)
C1 (F3/N3): 14 un-quoted (Gronwall), 30 quoted inline verbatim; all 44 lack says/does-NOT-say.
C2 (F2, TRIAGE): replace "inverted" with "incomplete and rule-inconsistent"; give 64/145 file-level and 7/202 literal-name.
C3 (F2): WeightUpdate header adds to 57; the defect is the header/footer contradiction.
C4 (F1): "no `lean/AIEFGateCore` path in any field" -> "in `supporting_artifacts`".
C5 (F4): max drift 34 lines, not ~24.
C6 (F7): "exists nowhere else" superseded, not refuted (scoped claim).
Also: TRIAGE/STATE "209 declarations" -> "209 theorems/lemmas"; Part B no-op needs finite row sums.
