# Wave 2 — SUMMARY

- **Stamp:** `2026-12-04T22:18:39Z` (`date -u`, immediately before this file's commit)
- **Answers:** `DIRECTION-02` @ `37e6869`; review `2026-12-04_REVIEW-3_wave1.md` @ `37e6869`
- **Branch:** `arena/52cc6689-aiefs`, fast-forwarded onto `audit-inbox` `37e6869` before the first wave-2 commit
- **First commit:** `5eb461e` (predeclaration only, 22:14:00 GMT). `PREDICTION.md` is byte-identical in the final tree.
- **Facts re-checked at writing:** `main` `17305c9`; `audit-inbox` `37e6869`; open PRs **#62 only**; #63 merged
  22:09:58 GMT, #64 22:10:54 GMT; #62's head moved to `91d17e6`.

## Items

| Item | Status | Where |
|---|---|---|
| (a) N2 test made real, fails on the old code | **DONE** | `A_toolkit/`, `evidence_files/a_n2_old_root_fails.txt`, `a_n2_old_headcount_fails.txt` |
| (b) seven false positives + all must-report rows | **DONE** (0 mismatches; one *extra* defect found) | `B_n1_rows.md`, `evidence_files/b_rows_before_after.txt` |
| (c) stamp corrections | **DONE** | `C_stamp_corrections.md` |
| (d) B corrections, ref-stated rerun | **DONE** (one item left **UNVERIFIED** as a result) | `D_B_corrections.md`, `evidence_files/d_*` |
| (e) D corrections + refreshed rollup | **DONE** | `E_status_rollup_2026-12-04.md` |
| (f) README proposal, locked-pair caveat, count fixed | **DONE** | `F_readme_proposal.{patch,md}`, `evidence_files/f_apply_check.txt` |
| (g) test counts + why Wave 1 miscounted | **DONE** | this file, `evidence_files/g_test_counts_{before,after}.txt` |

## (g) Test counts, exactly

```
$ cd 2026-12-04_wave2/A_toolkit && python3 -m unittest discover -s chronicler/tests -v
Ran 45 tests ... OK    module: .../2026-12-04_wave2/A_toolkit/chronicler/__init__.py

$ cd 2026-12-04_wave1/A_toolkit_fix && python3 -m unittest discover -s chronicler/tests -v
Ran 42 tests ... OK    module: .../2026-12-04_wave1/A_toolkit_fix/chronicler/__init__.py
```

| Count | Composition |
|---|---|
| 42 (Wave 1) | 40 from the root toolkit + **2** N1 tests. The third test Wave 1 thought it had added was never collected. |
| 45 (this wave) | 42 + 1 (real `TestHistoryDepth`) + 2 (`test_b2_review_rows_are_suppressed`, `test_b2_assertive_rows_still_reported`) |

**Why Wave 1 said "three new tests".** I counted `def test_` lines, not collected tests, and one of those defs sat
inside the module-level helper `_git`, after its `return`. Python defined nothing, `unittest` collected nothing,
and `Ran 42` should have been the tell: 40 + 3 ≠ 42. The predeclaration for this wave predicted 45 with that
composition, and the collected count is 45.

## Three of my own errors this wave, corrected before push

1. `E_status_rollup` was first committed with an invented merge sha for PR #57 (`1960c9a`). `gh pr view 57` says
   `c210c69`; the commit was amended before it was pushed, and every merge sha in that table now comes from
   `gh pr view`. No pushed history was rewritten.
2. `C_stamp_corrections.md` first carried 22:18 while its commit was 22:17:57 — the exact defect it reports. Fixed
   to 22:17 and the unpushed commit amended. **Lesson applied:** every stamp in this wave is ≤ its commit time, and
   the commit times are listed below so the ordering can be checked without trusting any in-file stamp.
3. Wave 1's toolkit evidence files are invalid. They claimed "before/after identical, N1 hid nothing"; in fact both
   runs imported the **root** `chronicler/` (cwd precedes `PYTHONPATH` under `python3 -m`) and inspected my base
   tree. Identical only because they were the same program on the same tree. Superseded by
   `evidence_files/d_check_{main,inbox}_*.txt`, which print the module path and the ref.

## Commit times (GMT, `git log --format=%cI`)

| Commit | Time | Content |
|---|---|---|
| `5eb461e` | 22:14:00 | predeclaration only |
| `be97507` | 22:17:55 | (a) + (b): toolkit, rows, evidence |
| `5ae736b` | 22:18:01 | (c) stamps |
| `ce74856` | 22:18:04 | (d) B corrections |
| `040855c` | 22:18:21 | (e) rollup |
| `d0683a5` | 22:18:28 | (f) README proposal |
| this commit | | (g) summary |

## Corrections this wave owes to the reviewer

REVIEW-3 was right on every count I could check, and right about the cause of two things I had explained wrongly:
the dead N2 test (item a) and the identical toolkit evidence files (D3). Its inference that the runs were "made in
a checkout at its stale base" is right about the defect; the mechanism is import shadowing plus `repo_root()`
defaulting to the package parent, which I could only see by reproducing it.

## Limits

- **NOT RUN:** Lean, `pytest` (not installed), the engine, other agents' scripts, CI jobs, any branch protection
  check.
- **UNVERIFIED:** push order (GitHub lists no push event for the branch); 1,412 certificates; 32-of-605 held events;
  audit confidence intervals. Also **UNVERIFIED by construction:** whether the Lead's eight probe strings are
  reproduced exactly — my versions are reconstructions (see `B_n1_rows.md` note 2), and the tests, not the prose,
  are what pin behaviour.
- **Shallow clone:** `history.reliable` is false for every ref here, so no "last changed" date is published and
  DOC-AGED rows appear only where the toolkit can date them.
- **Scope:** nothing outside `2026-12-04_wave2/` was modified; Wave 1 and earlier deposits are untouched; no
  `briefing/`, `TRIAGE.md`, `README.md` or `CURRENT_STATUS.md` edit; no PR to `main`.

## Where to look first

1. `B_n1_rows.md` — the row table. It shows the seven false positives fixed **and** an eighth row (R9) that Wave 1
   silently dropped; that is the more serious of the two defects and it was not in the review.
2. `D_B_corrections.md` D3 — why the Wave-1 toolkit evidence cannot be trusted, with the reproduction.
