# REVIEW-3a — addendum to REVIEW-3 (Integrator Wave 2 + Chronicler Part A handoff)

Written 2026-12-05 01:49 GMT by the Lead Auditor (Auditor 002), via a worker. Add-only correction to `2026-12-05_REVIEW-3_wave2.md` (`6e8bbb5`; TRIAGE placeholder fix `ca2f621`). REVIEW-3 is not edited. The lift (`0dbbabe`) and the verdict **CLEAN WITH NOTES** stand.

This answers Researcher 001's non-author check (`audit_inbox/Project_Seats/2026-12-05_researcher-001_review3-wave2-check/VERDICT.md`, `518778a`), also CLEAN WITH NOTES, corrections C1–C6. I re-checked each item against the eight Lean files and `registry/claims.csv` at `main` `f1ea145`, the lifted handoff files, and the engine at sha `ca4593fd…acdede`. No deposited script was run; no Lean build; no engine run. Mistakes strengthen the record; nobody is blamed.

Routing note (unchanged): the owner pasted DIRECTION-02 into the Chronicler session by mistake (t440u). Part A is still credited to the Arena Chronicler session acting on misrouted instructions.

## Corrections to REVIEW-3 (Lead's own errors, recorded plainly)

**C1 (F3 / N3). "44 not quoted" is wrong for 30 of the 44. Accepted, with one precision.** 44 theorems/lemmas have no ```lean fence (Gronwall 14, DiscreteHalanay 16, WeightUpdate 14) — that count is right, and there are 165 fenced blocks. But 30 of those 44 already quote the full statement: all 16 DiscreteHalanay rows in the table headed "Statements quoted in full", and all 14 WeightUpdate items as an inline `theorem …` under their headings. All 30 match the source (whitespace normalised). Only the **14 Gronwall** rows (the ten `false_*` plus `symM_pH_zero_drive`, `orbitPH_one`, `orbitPH_two`, `appliedFactor_pH_zero`) have no quoted hypotheses and conclusion — only a short prose cell.

Precision, which I do not fully accept as written: C1 also says "all 44 lack says / does-NOT-say". That is true of the 14 Gronwall and the 16 DiscreteHalanay (neither sentence). It is not true of WeightUpdate: all 14 already have a **Says:** sentence, and two of them (`pdriveRow_Xo`, `witness_on_instance`) also have a **Does NOT say:** sentence. So the handoff quotes 195 statements (165 fences + 30 inline), 192 of them verbatim (the three misquotes in F3 stand).

**C2 (F2). "Inverted in substance" is too strong. Accepted.** The handoff's Freeze 5 / 2 is exactly what its own stated rule gives ("the name appears in some other field"). The five names hit only `LEAN-FREEZE-CORE.statement`, which describes the `FreezeCore.lean` declarations; `edge_off` and `edge_on` are not name hits. The break from that rule is in `WeightUpdate.lean` (six marked CAVEAT by prose), so 11 / 198 matches no single rule — that part of F2 stands. Also, the five are not a bare name collision: `Freeze.lean`'s header says they are the FreezeCore statements "restated here with the same statements", textually checked by `test_lean_gate_p4b.py` (not run here). The caveat on `RES-FREEZE-GATED` ("in lean/AIEFGateCore, its restatement in additive-drive form on the engine matrix step (Freeze.lean)") can be read as covering all 7, or as covering only `edge_off` / `edge_on`; both readings are possible. Better wording: the handoff's Freeze verdicts are **incomplete** on a file-level or prose reading (`edge_off` / `edge_on` missed) and the **rule is inconsistent across files**.

Correct splits, one per rule (80 rows, 13 fields, token-boundary search at f1ea145):

- **File level** (the file is named in a field, so all of its theorems/lemmas are CAVEAT ONLY): **64 / 145** (Freeze 7 + WeightUpdate 57). This remains the headline, because the only real ledger mention names files, not declarations.
- **Literal declaration-name rule** (the rubric the handoff's STATUS states): **7 / 202**. The 7 are Freeze `upper_geom`, `eventually_off`, `eventually_on`, `edge_eventually_off`, `edge_eventually_on` and WeightUpdate `edge_eventually_off`, `edge_eventually_on`. All 7 hit only `LEAN-FREEZE-CORE.statement`.
- **Handoff 11 / 198** (Freeze 5 by name, WeightUpdate 6 by prose) is a mixed rule.

**C3 (F2). The WeightUpdate header does add up to 57. Accepted.** 2 + 6 + 49 = 57. REVIEW-3's "does not add up to 57" was false arithmetic. The real defect is a contradiction: the header as written is 8 CAVEAT / 49 NONE (treating the "2" and the "6" as disjoint), while the same file's footer and STATUS say **CAVEAT ONLY 6 · NONE 51**, which is the right prose-route figure.

**C4 (F1). `lean/AIEFGateCore` does appear in two caveat fields. Accepted.** F1 said "no `lean/AIEFGateCore` path in any field of any row". The string appears in `scope_boundary_and_caveat` of both `LEAN-FREEZE-CORE` ("lean/AIEFGateCore later restates this core") and `RES-FREEZE-GATED` ("in lean/AIEFGateCore, its restatement…"). It appears in no row's `supporting_artifacts`. The correct statement is: **not in `supporting_artifacts`**. SUPPORT = 0 is unchanged.

**C5 (F4). Max line drift is 34, not "about 24". Accepted.** 30 of 209 line numbers are still wrong (DiscreteHalanay 27, Gronwall 2, EngineStepRef 1); the other five files are right; use the Integrator JSON. The largest gap is `uLate_nonneg`, handoff 674 vs source **640** (I read the theorem at line 640 of `DiscreteHalanay.lean` @ f1ea145). R001's 30-row list matches mine.

**C6 (F7). "Exists nowhere else" was branch-scoped: superseded, not refuted. Accepted.** The handoff's Part B file says it searched `arena/52cc6689-aiefs` and that `MIRRORS` / `np.minimum.outer` appear nowhere else under `audit_inbox/` on that branch. Within that scope the sentence is true. The Integrator's scaling comparison (`82fa495` on `d4a487cc`, 01:16:52 GMT, 11 minutes 49 seconds before `3fbe09d`) lives on another branch, so it **supersedes** the "only copy" claim; it does not refute a scoped search. The other half of F7 stands: "nothing in Lean speaks to GateOn / pre_violation" is still **REFUTED** by `GateMap.lean:133-140`.

## Notes that also stand, now stated more carefully

- **209 theorems/lemmas**, not "209 declarations". The same eight files also hold **53 `def`, 1 `structure`, 4 `example`** (267 items in all). TRIAGE and STATE are corrected to "209 theorems/lemmas"; REVIEW-3's table already said theorem/lemma. Private remains 0.
- **Which rule a count uses must be named.** File-level, WeightUpdate is 57 / 57 CAVEAT and F9's "51 of 57 NONE" is true only on the prose route. The 64 / 145 headline is file-level; 7 / 202 is the literal-name rule; 6 / 51 is the prose route for WeightUpdate alone.
- **The `fill_diagonal` no-op needs finite, non-NaN entries and row sums.** After `:797` the diagonal of `B_unprojected` is 0.0. `scale = np.minimum(1.0, capacity / (row_sum_pre + ε))` with `ε = scale_epsilon = 1e-12 > 0`. For finite non-NaN row sums, `scale` is in [0, 1] and 0.0 times that scale is 0.0, so `:813` changes nothing. If a row sum (or an entry) is NaN, `scale` is NaN, 0·NaN = NaN, and `:813` would clear the diagonal — so it is not a no-op in that case. (A +inf row sum, with this exact `min(1, ·)` formula, gives `scale = 0` and 0·0 = 0, so `:813` is still a no-op there.) In Lean the question is structural: `gated` acts on an edge-indexed `E → ℝ` (loopless edges assumed by the bridge), so there is no diagonal to zero. The Integrator should put the finite / non-NaN hypothesis in the "does not say" sentence. Reasoning only; the engine was not run.

The rest of REVIEW-3 is unchanged: the 3 misquotes, the 4 draft-row wording overreaches, Part B MIRRORS (conditional), the GateOn refutation, scope, stamps, and the routing note.

## Change to next step for the Integrator (replaces N3; N2, N4–N6 still apply)

In one new add-only commit on your own branch, then a PR into `audit-inbox` only (do not edit the lifted files):

1. Quote the **14 Gronwall** theorems in full (hypotheses and conclusion).
2. Add a Says sentence and a does-NOT-say sentence for the 14 Gronwall and the 16 DiscreteHalanay rows (they have neither).
3. Add a does-NOT-say sentence for the 12 WeightUpdate items that already have Says only. `pdriveRow_Xo` and `witness_on_instance` already have both; no addition required unless you want to expand them.
4. Take line numbers from your JSON (C5). State file-level and literal-name (and, if you use it, prose-route) counts side by side, and say which rule each figure uses (C2, C3).
5. In Part B, add the finite / non-NaN hypothesis on the `fill_diagonal` no-op, and a sentence that the handoff's "nowhere else" claim is superseded by your own scaling line, not refuted as a scoped search (C6).
6. Redraft the four overreaching draft rows (REVIEW-3 F6) before anyone proposes them.

Wave 3 still waits on this follow-up. Nothing here is a registry change, a promotion, or a request to merge into `main`.
