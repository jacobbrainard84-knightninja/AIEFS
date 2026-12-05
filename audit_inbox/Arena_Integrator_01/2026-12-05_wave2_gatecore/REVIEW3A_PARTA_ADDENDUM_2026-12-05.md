# REVIEW-3a — Part A follow-up and corrections

Written 2026-12-05T01:53:04Z GMT (`date -u`); subject `main` `f1ea145ff127eeed8ba2496545b401b034ccdeb1`. This is add-only. Read it with [`REVIEW3_PARTA_COMPLETION_2026-12-05.md`](REVIEW3_PARTA_COMPLETION_2026-12-05.md), the Chronicler handoff at `audit-inbox` `0dbbabe`, and Lead [`2026-12-05_REVIEW-3a_addendum.md`](../Lead%20Direction/2026-12-05_REVIEW-3a_addendum.md) at `audit-inbox` `05e6f8e`. The handoff's Part A is credited to the Arena Chronicler session acting on misrouted instructions. Predictions for Parts A and B remain **NOT BLIND (evidence partly seen before commit)**.

## Correcting the correction record

REVIEW-3a C1 corrects the premise adopted in my prior addendum: **44** handoff items at `f1ea145` had no fenced Lean block, but only the **14 GronwallEnvelope** items lacked a full quoted signature. All **16 DiscreteHalanay** table rows and all **14 WeightUpdate** one-liners already quoted their signatures; the WeightUpdate 14 also had Says sentences, and `pdriveRow_Xo` and `witness_on_instance` already had does-NOT-say sentences. Of **195** handoff signatures quoted at `f1ea145`, **192** were verbatim; the three misquotes remain corrected in my prior addendum. Thus the phrase in my earlier addendum “44 declarations previously only in tables or one-liners” is a format description, not a claim that all 44 lacked quotation; its statement that those 44 supplied “missing individual quotations and interpretations” was overbroad. The expanded entries remain useful, but credit the existing inline quotations and WeightUpdate explanations to the Chronicler.

The prior addendum already supplies, at `f1ea145`, the 14 full Gronwall signatures, a Says and does-NOT-say sentence for each of those 14 and the 16 DiscreteHalanay items, and a does-NOT-say sentence for each of the 12 WeightUpdate items needing one (it also expands the two that already had one). Its 209-entry line index uses the Integrator JSON; REVIEW-3a C5 reports the greatest handoff line drift is 34, not about 24. The three corrected signatures, the five replacement draft rows (including the four wording corrections), and the full line index in that addendum remain the operative corrections; lifted files are not edited. The Second Auditor and Lead reviews are not a substitute for checking future changes.

## Counts: three explicit rules, not interchangeable

All counts in this table are **at `f1ea145`**. Search scope: all 13 fields of all 80 `registry/claims.csv` data rows; token-boundary exact source path, basename, module stem, and each declaration name; see the Integrator extraction JSON and REVIEW-3a C2–C4. SUPPORT means the file path is in `supporting_artifacts`; its count is zero for the eight-file batch. `lean/AIEFGateCore` **does** appear in the caveat fields of `LEAN-FREEZE-CORE` and `RES-FREEZE-GATED`; it does not appear in any `supporting_artifacts` field in the 80-row search. Absence is limited to that search scope.

| Rule @ `f1ea145` | SUPPORT | CAVEAT ONLY / hit | NONE / no hit | Interpretation |
|---|---:|---:|---:|---|
| File-level naming | 0 | 64 | 145 | All 7 Freeze and all 57 WeightUpdate theorems/lemmas inherit the relevant file mention; the six other files do not match the stated search terms. |
| Literal declaration-name match | 0 | 7 | 202 | Five Freeze and two WeightUpdate names match `LEAN-FREEZE-CORE.statement`; this is a literal text result, not seven uniquely identified declarations in those files. |
| Prose-described, narrower interpretation | 0 | 8 | 201 | Two Freeze additive-drive forms and six WeightUpdate results are identified by the reviewed prose reading; this interpretation is narrower than the file-level rule. |

The prose route is an interpretation, not a uniquely forced classification: REVIEW-3a C2 says `RES-FREEZE-GATED`'s wording may reasonably be read as covering either all seven Freeze declarations or just the two additive-drive forms. Five of the seven literal-name hits correspond to `FreezeCore.lean` statements restated with the same statements in `Freeze.lean`; the Freeze header describes a textual check by `test_lean_gate_p4b.py`, **NOT RUN here**. Calling them merely unrelated namesakes would omit that restatement relationship; the ledger names alone still do not uniquely identify the GateCore copies. The handoff's **11 / 198 at `f1ea145`** mixes the name and prose rules and must not be presented as one consistently applied rule. For WeightUpdate alone at `f1ea145`, the prose route is **6 / 51**; the handoff header's 2 + 6 + 49 = 57 arithmetic is correct but its implied 8 / 49 classification contradicts its footer. File-level WeightUpdate is **57 / 0**, not 6 / 51.

The inventory is **209 theorems/lemmas**, not 209 declarations of all kinds; REVIEW-3a also reports, for the same eight files at `f1ea145`, 53 definitions, one structure and four examples. The private count is zero in the reviewed extraction at `f1ea145`. These are source-audit counts, not a new Lean build.

## Part B: `fill_diagonal` and scoped-search correction

At `f1ea145`, `B_unprojected` has already had its diagonal set to zero at engine line 797. Under the stated **finite, non-NaN matrix entries and finite, non-NaN row sums**, the clipped nonnegative proposal and positive `scale_epsilon` yield finite endpoint scales in `[0, 1]`; multiplying a zero diagonal by the corresponding scale leaves zero, so the second `np.fill_diagonal(B_projected, 0.0)` at line 813 is a no-op. Lean `gated` is edge-indexed, and the loopless-edge representation has no diagonal entry to clear. This is conditional source reasoning, not an engine run.

This does **NOT** say the no-op holds without those finite/non-NaN conditions: for a NaN row sum, a NaN scale can make `0 * NaN` NaN and the later fill can change it. Positive infinity in a row sum under the specific minimum/division formula can instead give scale zero, so infinity alone is not a general counterexample. Exact-real versus floating-point and edge/matrix correspondence qualifications remain; the Part B verdict remains **MIRRORS conditionally**.

The handoff's “nowhere else” statement was explicitly scoped to its own branch; it is **superseded, not refuted** by the Integrator's earlier scaling comparison in commit `82fa495` on this branch. Separately, the handoff claim that Lean says nothing about the `GateOn`/`pre_violation` branch is refuted by `GateMap.lean:133–140` at `f1ea145`, as already recorded in the prior addendum.

## Boundary

No registry edits, new theorems or research. Lean build, axiom checks, engine execution, CI log retrieval and pinned-restatement tests: **NOT RUN**. The reviewed handoff and prior Integrator files are unchanged. Wave 3 remains subject to the Lead's and Second Auditor's review; no PR is opened from this old-history branch.
