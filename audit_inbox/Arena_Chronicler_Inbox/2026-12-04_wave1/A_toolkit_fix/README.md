# A — toolkit fixes (REVIEW-2 N1 and N2)

- **Agent:** Arena Chronicler · **Date:** 2026-12-04 GMT (`date -u`)
- **Subject:** `project-chronicler`, copy in `A_toolkit_fix/chronicler/` (the November deposit and root `chronicler/` are untouched)
- **Direction:** `2026-12-04_DIRECTION-01.md` job A @ `b7564c9`
- **Tests:** **40 before → 42 after**, all passing (`evidence_files/toolkit_tests_after.txt`)

## N1 (MEDIUM) — `DOC-BARE-REF` over-suppressed

**Cause.** Two independent filters, both too loose. `MENTION_CUE` allowed its cue up to 60 non-backtick
characters away, so an unrelated "write" earlier in a sentence silenced a later "see"; and it listed
`named` and `output(s)` as hypothetical cues when both point *at* files. `GENERIC_REF` fired on any
"a/an + up to three words", so "in a separate `results_final.json`" was treated as a prescription.

**Fix.** Assertion now beats mention, in one clause:

1. `CLAUSE_SEP` cuts the text at the nearest clause boundary on each side of the name, so a cue in the
   previous clause does not count. The text after the name is captured too (`docs.extract_paths` now
   returns a `suffix`, alongside the existing `prefix`).
2. `ASSERT_CUE` (see, in, at, from, contains, holds, lives, stored, listed, summarized, named, separate, …)
   applied to that clause. If anything points at the name, the name is reported and no cue may suppress it.
3. `MENTION_CUE` lost `named` and `output|outputs`, and now requires its cue within three words of the
   name (`(?:\W+\w+){0,3}\W*$`).
4. `GENERIC_REF` narrowed from three words after the article to two, and consulted last.

**Behaviour, as required by N1** (each row is a test; `A_toolkit_fix/chronicler/tests/test_chronicler.py`,
`test_n1_assertive_references_are_reported` and `test_n1_non_assertive_mentions_stay_suppressed`):

| Sentence | Reported? | Required |
|---|---|---|
| ``Do not write anything here; see `missing_doc.md` for the plan.`` | yes | yes |
| ``The file named `ledger_v9.csv` holds every claim.`` | yes | yes |
| ``Results are in a separate `results_final.json`.`` | yes | yes |
| ``Outputs are summarized in `summary_table.csv`.`` | yes | yes |
| ``See `STATE.md`.`` | yes | yes |
| ``Write `FAILED_manifest.json` on failure.`` | no | no |
| ``… so a planted `hashlib.py` beside it defeats the hash check`` | no | no (kept from REVIEW-1) |
| ``… and a machine-readable `provenance.json` `` | no | no (kept from REVIEW-1) |

**Honest result on the current tree:** this changes **no** finding on `main` today — before and after both
report `high 4 · medium 5 · low 2 · info 1` (`evidence_files/toolkit_check_{before_root,after}.txt`). That
matches REVIEW-2's own note: the over-suppression happened to hide nothing here, so the value of the fix is
the four rejecting tests, not a new finding. It would have mattered on the next status document.

## N2 (LOW) — `history_depth()` counted `HEAD`

`history_depth()` took no argument and ran `git rev-list --count HEAD`. A clone whose `HEAD` is 40 commits
deep, but which holds an older ref with 130 reachable commits, was marked unreliable for that ref purely
because of `HEAD`. It now takes `ref`, counts `git rev-list --count <ref>`, falls back to `HEAD` for an
unknown ref instead of raising, and records which ref it counted (`history["ref"]`).
`facts.collect` passes the ref under test.

Test: `test_history_depth_counts_the_ref_under_test` (asserts the recorded ref, and that a bogus ref falls
back with a non-zero count rather than zero).

## How to run

```bash
python3 -m unittest discover -s chronicler/tests -v          # 42 tests, from A_toolkit_fix/
PYTHONPATH=A_toolkit_fix python3 -m chronicler check         # from the repo root
```

`evidence_files/toolkit_tests_after.txt` is the full verbose run; `toolkit_check_after.txt` and
`toolkit_check_before_root.txt` are the same check before and after.
