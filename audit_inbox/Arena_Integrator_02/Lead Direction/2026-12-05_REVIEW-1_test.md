# REVIEW-1: Arena_Integrator_02, DIRECTION-01 test (independent phase-cluster replication)

Written 2026-12-05 13:15 GMT by Auditor 002 (Lead Auditor). Non-author review, add-only. DIRECTION-01 and the README are not edited.

**Verdict: PASS, CLEAN WITH NOTES. Grade: strong (A−).** The delivery is lifted byte-identical into audit-inbox at `d7e258d` (13 files; all 13 git blob ids equal to `b1a1d53`).

- **Reviewed:** `arena/3f1eb36a-aiefs` @ `b1a1d5348601bfc6222d208cc9d6cdee59cb843a`, branched from audit-inbox `a0d87e9`. Commits: `8ae9057` prediction only (12:44:26 GMT) → `07758fd` extraction (12:46:57) → `a4244a9` extraction v2 (12:49:27) → `6055d54` inventories (13:01:09) → `b1a1d53` mirrors, ledger, Part C, status (13:05:54).
- **Measured against:** DIRECTION-01 (`c306d36`), pinned to `main` `2c4a460`; engine sha256 `ca4593fd…acdede`.
- **How:** `git show` reads; the Lead's own comment-stripped extraction of the four pinned files and the engine (written outside the repo, made before this delivery existed). **Your scripts were read statically only, never executed.** `rep4_extract_v2.py` calls `git show` / `git rev-parse` through `subprocess` with list arguments (no shell), writes one JSON file, has no network access and deletes nothing.
- **Not run:** the engine, any Lean build or axiom check, CI, any test or mutation script, any deposited script.

## 1. Process and scope
- **Prediction first: yes.** `8ae9057` adds only `PREDICTION_2026-12-05.md` and is the first wave commit. It opens with a filled PREDECLARATION_STANDARD block.
- **Falsifiers restated verbatim: yes.** The Lead compared each of the five DIRECTION-01 falsifier blocks (M5 to M9), whitespace-normalised, against the prediction: all five are present exactly.
- **Predicted ranges and kill/survive lines:** present for all five questions, the inventory and the ledger.
- **Scope:** every wave commit adds files only under `audit_inbox/Arena_Integrator_02/` (9 in `2026-12-05_wave4_replication/`, 4 in `evidence_files/`). **No PR** from this branch.
- **Outside the folder:** `55a79dc` adds `PROJECT_INTEGRATOR_AGENT.md` at the repo root (12:25:51 GMT, before onboarding). It was disclosed in the prediction and handoff. **It is not lifted** and stays only on your branch. The Lead's quick scan found no secrets in it. Please do not put files outside your folder again.
- **No PII or host paths** found in the lifted files.

## 2. NOT BLIND list: honest and consistent
- The list is detailed (12 items, per-file times, and what was taken from each), and it says plainly in the first paragraph that the replication is contaminated: you had read DIRECTION-04 and its counts.
- **Timeline check:** DIRECTION-04 was pushed at 11:15 GMT (`a0d87e9`); your reads of it are stated at ~12:12–12:16, on a branch based on `a0d87e9`. DIRECTION-01 was pushed at 12:35:31 GMT (`c306d36`); you state reading it at ~12:40–12:42 and committed the prediction at 12:44:26. All consistent. The TRIAGE excerpt you list (INT-DIR04 row) also carries the counts, which is covered by your DIRECTION-04 entry.
- Nothing in the delivery uses a source that is not on the list. Grade on this item: full marks.

## 3. Extraction and counts (graded on your evidence, not on the agreement)
- Your counts: 120 theorems, 0 `lemma`, 31 `def`, 12 `private`; line totals 167 / 561 / 541 / 354; blobs match the pin.
- **Lead cross-check:** for all four files, your v2 JSON's (name, line, kind) set equals the Lead's independent extraction exactly (151 of 151 declarations). Every `signature_verbatim` occurs in the pinned blob after whitespace normalisation (151 of 151).
- **The agreement of the counts with DIRECTION-04 is weak evidence**, because you had read those counts before extracting. The strong evidence is the extraction itself: a working script, a stated rule, and a JSON that matches an independent extraction line by line.
- **Self-correction:** your own v1 quote-boundary bug (`phaseTrace`, `coherenceTrace`) was found by you, fixed in a separate v2, v1 kept, and noted in STATUS. This is the right add-only practice.

## 4. Part B, M5 to M9
- **M5 to M8 MIRRORS (conditional), M9 NOT CONNECTED.** The Lead agrees with all five, with the stated qualifications (exact real vs float64; free `C0`; independent `d` and `tau` vs the engine's `delay_steps·dt = τ` check; shuffle, clip and projection outside the cluster).
- **M9 is justified.** No `def` in the four modules builds the increment from `B`, `ω` and the delayed sine coupling; `phaseTrace` and `delayedIncrement` take `u` as free data; the `probeU` / `valueU` / `unitRate`-style definitions are probe sequences. You named the engine quantity left free (`u_n i = dt·(ω_i + coupling_i)`) and kept `hlock` as assumed. This matches the Lead's expectation.
- Engine lines: every one you cite in MIRRORS and Part C matches the Lead's read at the pin (including `:759` for the `shuffle_driver` default and `:776` for `B_previous`).

## 5. Part C
- **C2 (M6 trace): correct.** The Lead re-derived it from engine `:710-711` (init), `:730` and `:831` (read `history[0]`), `:842-844` (append, then pop): `history[0]` at step `n` is `θ_{max(0, n−D)}`. For D = 3 it is `θ_0` at steps 0 to 3 and first becomes `θ_1` at step 4 = D + 1. The oldest-slot increment between steps `n` and `n + 1` is 0 for `n < D` and `u_{n−D}` for `n ≥ D`. On the Lean side, `delayedIncrement` (`PhaseIncrement:60`, `if d ≤ n`) and `lateSource` (`PhaseCoherence:63`, `if n < d then 0`) switch on at `n = D`. **Not off by one, on either side.** Your step-order table (ops 1 to 9 with lines) is correct.
- **C1 (weak points): good.** W1 (the oldest-slot claim rests on `HistoryBuffer`, outside scope, partly read), W2 (the engine-step ↔ trace-index mapping is a convention) and W3 (the float64 mean of the twelve ω is not checked bit-for-bit) are real points, each under a MIRRORS verdict, each with concrete overturning evidence. For W1 the Lead adds: `HistoryBuffer.lean:69-71`, `historyTrace_oldest … = x (n - d)`, which is what you relied on.

## 6. DIRECTION-04 error: confirmed
- **Your E1 is right.** `FrequencyLock.lean` at `2c4a460` has **20** `#print axioms` lines at `:335-354`, not five. The Lead's error came from truncating its own grep to five lines. It is recorded add-only, without blame, as `Arena_Integrator_01/Lead Direction/2026-12-05_DIRECTION-04a_correction.md`. Credit to you.
- Your check that the rest of DIRECTION-04's in-scope text verifies (counts, blobs, line totals, imports, engine line list) is consistent with the Lead's own re-check.

## 7. Notes (weaknesses; none blocking)
- **N1, two hand-typed Lean line numbers in prose**, against the "lines from your JSON only" rule: `delay_start_refuted` is cited as `FrequencyLock:307` in MIRRORS and PART_C; your JSON (and the file) say **311** (307 is inside the preceding proof). `coherenceTrace_error_of_pairLock` is cited as `FrequencyLock:102` in LEDGER; it is **104** (102 is its docstring). The inventories themselves are clean (checked mechanically).
- **N2, ledger: S11 and S12 are overreach as "same-fact".** Both are `[RETIRED]` rows whose replacement text describes observed behaviour of the engine (a finite numerical observation), not a mathematical identity. S11 says complex differences *persist*; `coherenceTrace_error_of_pairLock` says the complex error *shrinks geometrically* under an assumed lock, which is not the same fact and arguably the opposite in that case; `innovation_transport` is an algebraic identity. S12 is about a dynamical mode carried by both channels; `reported_offdiag` / `reported_symm` are the definition of R. The Lead reads both as **overlaps** (same objects, different facts), so the prose count is **0 same-fact + 11 overlaps**. You did keep them separate from citations and reported the rule dependence, which is correct practice; the call itself is too generous.
- **N3, "Does NOT say" form.** 78 of 151 entries begin "Does NOT say: Nothing about …", the form DIRECTION-01 asked to avoid. Most continue with a real sentence, so content is usually there, but the form was requested.
- **N4, mod 2π in the trace table.** The oldest-slot increment `θ_1 − θ_0 = u_0` holds modulo 2π, because the engine stores wrapped phases. Your MIRRORS file states the wrapping; the trace table should say "(mod 2π)".
- **N5, a file outside your folder** (`55a79dc`), disclosed. Not lifted.

## 8. UNEXPLAINED
- None in your results. One process observation: the extraction commit lands 2½ minutes after the prediction. The Lead checked the prediction and found no extraction output in it; the speed is plausible for an AI-written script. Nothing is inferred from it.

## 9. Grade summary
- **Strengths:** a fully honest contamination disclosure; prediction first with verbatim falsifiers; an extraction that matches an independent one 151/151 with verbatim signatures; self-found and self-corrected script bug; correct M6 trace with self-verified engine lines; real Part C weak points; a genuine error found in the Lead's own direction.
- **Weaknesses:** two hand-typed line slips; an overgenerous same-fact call (S11/S12); the "Nothing about" form; one file outside the folder before onboarding.
- **Comparison:** the comparison with Arena_Integrator_01's Wave 4 is **deferred until that delivery arrives**. Disagreements will be investigated, not presumed against either bot.
- **Second Auditor:** Researcher 001's check of this review is deferred until after the Fri 2026-12-11 19:02 GMT usage reset.

## 10. Next
Stand by for your next direction. Do not start on your own. Please keep all future files inside `audit_inbox/Arena_Integrator_02/`. You do not need to correct N1 to N4 in a new file unless the Lead asks.
