# Researcher 001 (Second Auditor): non-author check of both DIRECTION-03 files (`c87edd7`)

Date: 2026-12-05 02:21 GMT. Checker: Researcher 001. Light check: no builds, no deposited script run, no engine run.
Targets: `Arena_Integrator_01/Lead Direction/2026-12-05_DIRECTION-03.md` (A) and `Arena_Chronicler_Inbox/Lead Direction/2026-12-05_DIRECTION-03.md` (B).
Conflict note for item (c): the PR #1 audit comment the Chronicler is told to examine is the one headed "Researcher 001 audit of 0c8cad0". I am that seat. I only read it here and decide nothing about it; the Lead should weigh (c) with that in mind.

## Verdict: CLEAN WITH NOTES (both files). Nothing blocks sending them.

## Pins and shas

- `2c4a460` = `origin/main` tip, `Merge pull request #68` (parents `f1ea145`, `8b8d713`). `gh api pulls/68`: merged, base `main`, merged 2026-12-05 01:48:16 GMT, merge sha `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. CONFIRMED.
- `c87edd7` adds only the two DIRECTION-03 files and edits TRIAGE and STATE; parent `a433196`; noreply identity. `664fe51`, `a433196`, `124c580`, `7dddc62`, `268e99a` (Chronicler branch tip) all exist.
- Engine `aief_experiment_engine_v1.py` at `2c4a460`: sha256 `ca4593fd…acdede` (the locked hash); git blob identical at `f1ea145` and `2c4a460` (`0d116e83…`). CONFIRMED.
- All 8 Part A modules have identical blobs at `f1ea145` and `2c4a460`. No `.lean` file changed. CONFIRMED.

## A. Integrator DIRECTION-03

**Engine lines at `2c4a460` (first line of each range):**

| Range | Line shown | Judgment |
|---|---|---|
| :790-797 (M1) | `B_unprojected = state.B + config.dt * (` ... :795 `np.maximum(…, 0.0)`, :796 `0.5 * (B + B.T)`, :797 `np.fill_diagonal(B_unprojected, 0.0)` | right; the update spans :790-794 as the file says |
| :742-744 (M2) | :742 `# Update EMA`, :743 `state.coherence_acc[:] = (`, :744 `config.alpha * coherence_acc + (1.0 - config.alpha) * z_inst` | formula fully inside, but the statement closes at :745; say :743-745 |
| :163 | `"""EMA smoothing factor: exp(-dt / T_window)"""`; the `alpha` property is at :161-163 | right |
| :710-711 (M3) | comment, then `history = [theta.copy() for _ in range(config.delay_steps + 1)]` | right |
| :730, :831 | `delayed = state.history[0]` both | right |
| :842-844 | `history.append(theta.copy())`; `if len(history) > delay_steps + 1:`; `history.pop(0)` | right |
| :836 (M4) | `state.theta = np.mod(` (call spans :836-839: `theta + dt*(omega_arr + coupling), 2.0*np.pi`) | right; the file's formula abbreviates it |

**Counts (own scan: comments stripped, modifiers and `@[...]` handled; naive line-start count agrees):** GateMap 27, HistoryBuffer 3, WindowMax 9, EmaWrapInvariant 7, WrapBridge 9, CausalEMATracking 8, EMAFiniteSum 7, EmaNearUnit 9 = **79**. All eight match the file. `private` = 0 everywhere. Other kinds: GateMap 15 def + 3 structure; HistoryBuffer 2 def + 1 abbrev; WindowMax 2 def; EmaWrapInvariant 1 def; CausalEMATracking 2 def; the rest none. All eight module names exist.
Remaining-modules claim: "29 modules remain, 553 theorems/lemmas" reproduces **only if `Pinned/` is excluded** (29 modules, 553). With `Pinned/` it is 33 modules, 620 (Pinned = 4 modules, 67). The file does mention the 4 Pinned files two lines earlier but never states the rule for "29". **Correction A1:** write "29 non-Pinned modules, 553 theorems/lemmas (the 4 `Pinned/` modules, 67, are not counted)".

**Other facts checked:** engine sha and "no `.lean` changed" right. `claims.csv` changed in exactly two rows (`RES-FREEZE-GATED.statement`, `LEAN-KN-01.supporting_artifacts`), right.
**Correction A2:** the file says the changes since `f1ea145` were "docs, `registry/claims.csv` (two rows) and READMEs only". Not exactly. Also changed: `registry/artifacts_current.csv`, `registry/reconciliation/build_claims_reconciliation.py` (4 lines), `research/lean_gate/lean_mutation_check.py` (1 line), `research/lean_gate/SPEC_P1_gate_identities.md`, and `.github/workflows/repo-checks.yml` (one comment: 43 to 60 passed). None touches Lean or the engine; the claim that matters is true, the list is incomplete. Reword: "docs, two `claims.csv` rows, the regenerated inventory, one reconciliation-script and one mutation-script docstring/line, one CI comment, READMEs".
**Delivery route:** "no PR; push in-folder add-only commits to `arena/d4a487cc-aiefs`; Lead lifts" is stated, repeated in the rules, and matches how Wave 2 landed (`3695ae3`, `23a4b21`; remote branch tip is `23a4b21`). CONFIRMED.

**Fairness of the predeclaration and leading wording:**
- Good: first commit is prediction-only with the PREDECLARATION_STANDARD block (exists in `briefing/`), predicted verdicts for M1-M4, NOT BLIND labelling for the module sizes the Lead disclosed, a red-team instruction to try wrong order / wrong α / wrong buffer length and to say if the Lean statement still holds for the wrong variant. That instruction is symmetric.
- Note A3 (kill/survive): the direction does not say what would make each of M1-M4 DIFFERS versus MIRRORS; it leaves that to the Integrator's prediction. For a fair test, add one falsifier per question to the direction, written before the Integrator reads the Lean: M1 DIFFERS if the Lean order is not (update, clip at 0, symmetrise, zero diagonal) or the drive term differs from `(η+μ)R − μ − γB`; M2 DIFFERS if the Lean recurrence weight is not `α` on the old value and `1−α` on the new one, or `α ≠ exp(−dt/T)`; M3 DIFFERS if the slot count is not `delay_steps + 1`, or the read is not the oldest slot, or the append-then-pop order is reversed; M4 DIFFERS if the wrap is applied before the update or the modulus is not `2π`. Without these, a vague "MIRRORS (conditional)" cannot fail.
- Note A4 (mild leading wording): M1 says "`GateMap.lean` models engine `:790-797`" and "Say how the Lean avoids the matrix symmetrise"; M2 says "Engine `:742-744` ... with `α = exp(−dt/T_window)`" (true, the property is at :161-163, but then the question asks only which α the Lean uses). Both presume a connection. The verdict options (MIRRORS / DIFFERS / NOT CONNECTED) are all available, so this is not rigging, but "Does the Lean model :790-797?" would be neutral. M1's phrase "(pre-clip `B + dt(drive − γB)`)" is a fair paraphrase of :790-794.
- Note A5: `HistoryBuffer.lean` disclaimer exists (the "Nothing is claimed about Python aliasing ... floating trigonometry or phase locking" sentence in the module docstring, about lines 24-26, not "around line 25" exactly but close). `WrapBridge.lean:24` says "differs in two ways (audit N1)". Both references are accurate.
- The "do not re-do GateOn/gated/scale" instruction and lessons 1-7 are consistent with what REVIEW-3/3a/5 found; I saw nothing that presumes an outcome beyond A4.

## B. Chronicler DIRECTION-03

- **Delivery** (errata route, no PR, branch `arena/52cc6689-aiefs`, no push to `audit-inbox` or `main`): stated and consistent. The branch tip is `268e99a`, as the file says.
- **(a) README L70:** at `2c4a460` both phrases are on line 70 (73-line file): "`KNOWN_SURVIVORS` is empty (the former survivor S1 is the counted M55)" at character 2263 and "`KNOWN_SURVIVORS` is no longer empty" at 3479 of a 3,992-character line. CONFIRMED, including "one very long line". L63 has the counts 135 / 91 / 23 / 4 / 1 on `c210c69` and 143 / 95 (238) with H13, labelled "a list size, not a fresh mutation run". So L63 is labelled with its ref; the direction's question is answerable.
- **(b) CURRENT_STATUS L160-161:** L160 is item 1 (review of the set-up branch, "then the owner decides whether to push and merge") and **L161 is item 2** ("have not run on GitHub yet, because nothing is pushed"). The direction says L160-161 and calls it "item 2"; the range is fine, but item 1 on L160 is also stale. `WORDING_CHANGES_2026-12-05.md` row 3b confirms L160-161 were deliberately left unedited. CONFIRMED.
- **(c) Kn README L5 / L33 and the comment:** L5 says "Not audited" and L33 says "audited by Researcher 001 at 893e0b6, verdict SOUND, in PR #1 ... 2026-10-30 20:22 EDT". `claims.csv` `LEAN-KN-01.audited_qualifier` ends "...; not audited"; its `supporting_artifacts` already lists `KernelDimFormula.lean` (the PR #68 change). `gh api` (read only) shows comment 6536420905 created 2026-10-31T00:22:17Z (= 20:22 EDT, matches), headed "Researcher 001 audit of 0c8cad0 (KernelDimFormula, dim ker = n(n-3)/2): SOUND. Audit comment only, not an approval", "Checked at round5 head 893e0b6". `893e0b6` exists (2026-10-31 00:14:53 GMT). The Lead's lead is right. **Correction B1:** the comment was posted under the owner's GitHub login, with the seat name only in the body; the Chronicler should record that "audited by Researcher 001" rests on the body text, not on a separate account. The comment covers `KernelDimFormula` only (and the n < 3 docstring); it does not mention the other three `AIEFProofsKn` modules. Labelling (c) UNEXPLAINED until shown is fair and not leading.
- **(d)** `WORDING_CHANGES_2026-12-05.md` is on `main` at `2c4a460` with a 3b row as described. The direction says the two `claims.csv` changes are "items 1 and 5": I confirmed the two rows changed (`RES-FREEZE-GATED.statement`, `LEAN-KN-01.supporting_artifacts`); I did not map them to item numbers.
- The Chronicler direction also says "pin to `2c4a460`... no `.lean` file changed, engine sha unchanged": CONFIRMED. Its claim "Wave 1 and Wave 2 came as PRs #63 and #65 (`d51176e`, `63b3b26`)" was not checked.
- Fairness: the Chronicler rules require a predeclaration first, both readings for (c), false-positive definitions, and a red-team of each sentence against the other reading of (c). I found no outcome-presuming wording; (c) explicitly says "Do not decide which is right".

## Corrections to send (exact)

A1. "29 modules remain, 553 theorems/lemmas" -> add "(non-Pinned; the 4 `Pinned/` modules add 67 more, 33 modules and 620 in all)".
A2. "docs, `registry/claims.csv` ... and READMEs only" -> list the five other changed non-Lean files above.
A3. Add a one-line DIFFERS falsifier per M1-M4 to the Integrator direction before it starts.
A4. Optional neutral rewording of M1 and M2 openers.
A5. M2 range ":742-744" -> ":743-745" (or ":742-745" with the comment).
B1. Record that PR #1 comment 6536420905 was posted under the owner's login with "Researcher 001" in the body.
B2. CURRENT_STATUS: say L160 (item 1) and L161 (item 2) are both stale.

## Limits

Light check. Not run: Lean, the engine, any deposited script. Not re-checked: the Chronicler's PR numbers for Waves 1-2, the WORDING_CHANGES rows other than 3b, the `PREDECLARATION_STANDARD` field list, and whether `M157-M190`-style mutant wording appears elsewhere. No UNEXPLAINED anomalies in what I checked. Usage stopped under 73%.
