# Wave 2 predeclaration — corrections to Wave 1

- **Written:** 2026-12-04T22:13:59Z GMT (`date -u`, this file's own commit)
- **Answers:** `Lead Direction/2026-12-04_DIRECTION-02.md` @ `37e6869`; review `Lead Direction/2026-12-04_REVIEW-3_wave1.md` @ `37e6869`
- **Facts re-checked at writing** (`git ls-remote`, `gh pr list`, 22:13 GMT): `main` = `17305c9`; `audit-inbox` =
  `37e6869`; open PRs = **#62 only**; #63 merged into `audit-inbox` 22:09:58 GMT, #64 at 22:10:54 GMT.
- This commit contains **no runs and no results**. Everything below is a prediction; the work follows in later commits.

## Question, claim, and gap

| Field | This wave |
|---|---|
| Question we ultimately care about | Can a documentation-checking toolkit be trusted to report what is stale and to stay quiet about what is fine? |
| Claim this work can establish | The two defects REVIEW-3 found are real and are now fixed in a copy that fails the old way and passes the new way: one dead test made live, seven documented false positives turned into rejecting tests, with every row's before/after reported. |
| What we assume rather than establish | That REVIEW-3's re-implementation and my toolkit implement the same intent; that `main` `17305c9` is the right reference for doc drift; that the Lead's commit times are the record for stamps. |
| What would count as progress on the larger question | A toolkit whose every accepted behaviour is pinned by a test that fails on the previous code — i.e. no claim about the checker that is only prose. |
| Strongest sentence we may publish if this passes | "Two Wave-1 defects are closed with tests that fail on the old code and pass on the new; the seven false positives REVIEW-3 listed are now suppressed, and the four rows, `See `STATE.md`.` and eight assertive probes it must keep reporting still are; no drift claim about `main` is made beyond what a named-ref run shows." |

Assumed outcome: the wave is a *supporting* result for the checker's reliability, not a demonstration that the
checker is correct in general. Nothing here audits claims.

## What I will check, and what would count as a false positive

**(a) The N2 test.** I will put a fixed copy of the toolkit in `A_toolkit/` and move
`test_history_depth_counts_the_ref_under_test` into a test class, building a temporary repository where `HEAD` and a
second ref have **different** commit counts (plan: 4 commits on the trunk, a branch left at the 4th, then the trunk
reset to the 2nd; `HEAD` = 2, `other` = 4). It must assert `history_depth("other")["commits"] == 4`.
- **PASS** = the test fails against Wave 1's `facts.py` (the `HEAD`-counting version) and passes against the fixed one,
  with both raw outputs in `evidence_files/`.
- **False positive** = it passes on the old code (the test does not discriminate), or the fixture has equal counts so
  the assertion cannot distinguish the refs, or the test is again not collected (`Ran 0 tests`-style silent no-op).

**(b) The seven false positives.** Cause per REVIEW-3: `in`, `at`, `from` in `ASSERT_CUE` override a nearby
write/create/emit cue; `e.g.` never matches because of the `\b` wrapper after a `.`.
- **PASS** = all 7 rows suppressed, and all of these still reported: N1's four rows, `See `STATE.md`.`, and the Lead's
  eight assertive probes ("lives in", "described in", "refer to", "Full details:", "the canonical list is", an earlier
  "write" in the sentence, and the two `Do not write …` forms).
- **False positive** = any row reported that should be suppressed. **Worse** (false negative) = any must-report row
  suppressed; that alone fails the item.
- One line of justification instead of a fix is allowed for any row I cannot fix without breaking a probe; I predict I
  will not need it, but I will not fake a fix by special-casing a filename.

**(c) Stamps.** `C_stamp_corrections.md` will give each Wave 1 file's stamp, its commit time (`git log --format=%cI`,
converted to GMT), and the cause. **PASS/FALSE POSITIVE** has no numeric form: a correction that names a later time than
the commit is itself the defect, so every corrected value must be `<= ` the commit time.

**(d) B corrections.** Drop the irreproducible "46 PRs" or replace it with a command and its output; six weeks / 42
days, not seven; re-run the toolkit **stating the ref in the output** on `17305c9` and the current `audit-inbox` tip;
include the `README.md:8` and `registry/README.md:11` DOC-AGED rows; give the command for the label claim or mark it
**UNVERIFIED**; re-rate B3 MEDIUM/tracked citing `tools/ci/study_paths_baseline.json`; fix attribution.
- **False positive** = a "rerun" that does not name its ref, or a count whose command is not shown.

**(e) D corrections.** `E_status_rollup_2026-12-04.md`, stamped by `date -u` at its commit, with open PRs and live
tips re-queried. The 19:50 stamp was wrong: the direction was written 21:50 GMT, and #61 merged 21:45:13 GMT, i.e.
**before** it.
- **False positive** = a rollup fact not re-queried in this wave.

**(f) E corrections.** New patch against `17305c9`, with "frequency lock (assuming a locked pair)" and the module count
stated as **40** `.lean` files in `lean/AIEFGateCore/AIEFGateCore/` (41 with the root file). `git apply --check`
recorded in `evidence_files/`. Proposal only.
- **False positive** = a patch that does not apply, or a count I did not produce with a command.

**(g) Test counts.** Predict the collected count after this wave = **45**, decomposed as 40 (Wave 1 baseline) + 2 (Wave 1
N1) + 1 (real N2) + 2 (rejecting tests for the seven rows). PASS = the collected count equals my shown sum and every
added test fails on the pre-wave code. Wave 1's "three new tests" was a miscount of *definitions* rather than
*collected* tests; the explanation goes in the summary, not in an edit to Wave 1.
