# H13 refresh merge: `main` `c210c69` into `research/h13-discrete-halanay` `da49e2c` (2026-12-04 GMT)

Merge commit (no rebase, no force-push). Author: Lead Auditor (Auditor Seat 002), task AS-5. To be audited by the
Second Auditor (non-author) against both parents; reaches `main` only through the owner's merge.
Merge base: `daa977a`. Before the merge the branch was 5 ahead and 29 behind `main`.

Rule used everywhere: keep both sides. `main`'s text is kept verbatim. Branch (H13) text is kept verbatim except that
references to H13's own SPEC section are renumbered `§18` -> `§19` (main already has two `## 18.` sections,
H17 and H9(b)/H16, so H13 is appended after them as `## 19.`). Count pins are recomputed from the merged lists by
importing `lean_mutation_check.py` (`len(MUTANTS)`, `len(DEF_MUTANTS)`), not by arithmetic: 143 statement, 95
definition, 238 total (main 135 + 91 = 226; branch 113 + 89 = 202; base 105 + 85 = 190; 238 = 226 + 202 - 190).
Mutant numbers are disjoint (main M191-M201, M300-M321, M700-M703; branch M800-M811). `KNOWN_SURVIVORS` stays
main's `[M321]` only. `DiscreteHalanay.lean` stays out of `FILE_OPENS`.

## Conflicted files (9) and how each was resolved

1. `lean/AIEFGateCore/AIEFGateCore.lean` (1 hunk, base empty): main's three imports (`WrapBridge`,
   `GronwallEnvelope`, `GateContraction`) followed by the branch's `import AIEFGateCore.DiscreteHalanay`.
2. `lean/AIEFGateCore/AIEF_LEAN_GATE_SOURCE_SHA256SUMS.txt` (2 hunks): not hand-merged. Regenerated with the
   command documented in `check_lean_gate.sh` (step 2). Result equals `main`'s file except the root
   `AIEFGateCore.lean` hash (new import list) and the added `AIEFGateCore/DiscreteHalanay.lean` line.
3. `lean/AIEFGateCore/README.md` (2 hunks):
   - hunk 1 (table rows): main's three lines (its edited Arena-bundle row, the `WrapBridge` row, the
     `GronwallEnvelope`/`GateContraction` row), then the branch's `DiscreteHalanay` row (`SPEC §18` -> `§19`).
     The branch's copy of the Arena-bundle row was identical to the base, so main's edit wins without loss.
   - hunk 2 (one long mutant paragraph): both sides inserted text at the same point (after "...because the bundle
     reuses short names."). Result: base text + main's H9(b)/H16 insertion + the branch's H13 insertion
     (`§18` -> `§19`) + rest of base text. The branch sentence "total 199 (110+89)" is kept as written (it was
     already historical on the branch).
4. `registry/artifacts_current.csv` (5 hunks): not hand-merged. Regenerated with
   `python3 registry/reconciliation/build_current_inventory.py` after `git add` of the resolved tree.
5. `research/lean_gate/SPEC_P1_gate_identities.md` (1 hunk, base empty): main's content intact (§17.7, `## 18.`
   H17, `## 18.` H9(b)/H16 with §18.1-§18.9), then the branch's H13 section appended, renumbered: heading
   `## 18. Discrete Halanay` -> `## 19.`, `### 18.1`-`### 18.11` -> `### 19.1`-`### 19.11`, and every `§18`/`§18.x`
   cross-reference inside the H13 section -> `§19`/`§19.x`. No other word changed. The heading's
   "numbered after §17" is kept as written (historical).
6. `research/lean_gate/lean_mutation_check.py` (4 hunks):
   - hunk 1 (statement `MUTANTS`, base empty): main's M191-M201, M700-M703, M300-M312, M317, M318 entries, then the
     branch's M800-M804, M809-M811 entries (comments `SPEC §18` -> `§19`).
   - hunk 2 (value probes, base empty): main's `VP_H16`, `VP_H9`, then the branch's `VP_H13`.
   - hunk 3 (`VALUE_PROBES` dict): main's line (`GateContraction`, `GronwallEnvelope`), `**VP_ARENA,`, then the
     branch's `"DiscreteHalanay.lean": VP_H13}`.
   - hunk 4 (`DEF_MUTANTS`, base empty): main's M313-M316, M319, M320, then the branch's M805-M808 (comment
     `§18` -> `§19`; the branch's trailing blank line kept).
   - Also (auto-merged region, branch text): in the module docstring's H13 paragraph, `SPEC §18` / `§18.6` /
     `§18.7` -> `§19` / `§19.6` / `§19.7`. The sentence "the arena-bundle pin range(131, 191) must stay unchanged"
     is kept as written; on main that pin is now `range(131, 202)` and H13 still does not touch it.
7. `research/lean_gate/tests/test_lean_gate_c016.py` (1 hunk): main's block (bundle M131-M201, H9/H16 M300-M320,
   H17 M700-M703) + the branch's H13 check `sorted(h13) == list(range(800, 812))` (comment `§18` -> `§19`); pins
   recomputed: `238`, `(143, 95)`.
8. `research/lean_gate/tests/test_lean_gate_p4b.py` (2 hunks): main's comment lines + one added comment line for
   H13 (+8 statement mutants); exact pin `len(names) == 143`. File set: main's set (with `WrapBridge.lean`,
   `GronwallEnvelope.lean`, `GateContraction.lean`) plus `DiscreteHalanay.lean`.
9. `research/lean_gate/tests/test_lean_gate_p5.py` (5 hunks): docstring = main's history text (its final
   "Merged: 135 + 91 = 226." sentence moved to the end) + the branch's two H13 lines (`§18` -> `§19`) + one new
   line "Merged on main (H17, H9(b)/H16): 135 + 91 = 226; with H13 (SPEC §19, M800-M811): 143 + 95 = 238.";
   `N_STATEMENT_MUTANTS = 143`, `N_DEF_MUTANTS = 95` (main's comments + H13 ranges), `TOTAL_MUTANTS` comment
   prefixed with the merge history, exact pin `(238)`; unedited-file set = main's set plus `DiscreteHalanay.lean`;
   `KNOWN_SURVIVORS` assertion = main's (`["M321"]`, not a P5 file).

## Non-conflicted files changed in the merge commit (beyond the two parents' auto-merge)

- `research/lean_gate/tests/test_lean_gate_h9h16.py` (main's file): two count pins, comments extended. Required: the
  merged lists have 238 entries. `(len(MUTANTS), len(DEF_MUTANTS)) == (135, 91)` -> `(143, 95)`; definition mutants
  proper `len(DEF_MUTANTS) - len(STATEMENT_PIN_MUTANTS) == 89` -> `93` (95 - 2; the second pin was found by the
  first pytest run failing, `assert (95 - 2) == 89`).
- `research/lean_gate/tests/test_lean_gate_h13.py` (branch file): renumbering only, 6 lines: docstring `§18.7`,
  `§18.6` -> `§19.x`; SPEC text pins `"## 18. Discrete Halanay"`, `"### 18.7 ..."`, `"### 18.6 ..."` -> `19`;
  harness text pin `"CORRECTION (2026-11-27, SPEC §18.7; audit B2)"` -> `§19.7` (matches item 6).
- `lean/AIEFGateCore/AIEFGateCore/DiscreteHalanay.lean` (branch file): one comment line, `SPEC §18.6` -> `§19.6`.
  No code change; its hash in the regenerated SHA256SUMS changes accordingly.
- This note (new file).

## How to check faithfulness

`git show <merge> --cc` shows only the combined hunks. Per parent: `git diff c210c69 <merge>` should show only H13
additions plus the pin/comment edits above; `git diff da49e2c <merge>` should show only main's 29 commits plus
the same edits. Run results are in the merge commit message.

## Second merge of main (PR #61), 2026-12-04 22:11 GMT — add-only

- Merge commit f26b22c: origin/main 17305c9 (PR #61 wording fixes) merged into research/h13-discrete-halanay e426e88 with a normal merge commit (no rebase, no force-push).
- Only conflict: registry/artifacts_current.csv. Resolved by regenerating with registry/reconciliation/build_current_inventory.py (3514 rows), not by hand. lean/AIEFGateCore/README.md auto-merged.
- README check: #61's sentence gives list sizes on main c210c69 (135/91), which stays true as a dated statement. One sentence added after it: with H13 merged the lists are 143 MUTANTS and 95 DEF_MUTANTS (238), checked by importing lean_mutation_check.py.
- No .lean, lakefile or toolchain file changed in the merge, so the full AIEFGateCore Lean build was not rerun; CI's lean job covers it.
- registry/claims.csv: reconciliation script rerun on the merged tree reproduces it byte-for-byte.
- Fast checks on the merged tree: CI tool self-tests OK; lint_claims, hygiene, manifest, SHA256SUMS (8 files, 107 entries), artifact pins, modes --strict, current inventory, study paths, pinned restatement, verify_inventory_current all PASS; research/lean_gate/tests 244 passed; v4.1 held-event + trust-anchor 45 passed; tests_modular 60 passed, 2 skipped, 2 xfailed.
- Author: Lead Auditor. Non-author check by the Second Auditor still needed.
