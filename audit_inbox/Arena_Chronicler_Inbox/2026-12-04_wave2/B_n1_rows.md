# B — every N1 row, before and after (item b)

Row prose is REVIEW-3's, verbatim where it quotes the sentence. `before` = `checks.py` as merged in PR #63;
`after` = `A_toolkit/checks.py` in this wave. Each row is one synthetic one-line document fed through
`checks.rule_citations` with `kind: bare`; the script is reproduced at the bottom. Raw logs:
`evidence_files/b_rows_before_after.txt` (the table) and `evidence_files/b_rows_on_wave1_checks_fail.txt` (the same two tests run against PR #63's
`checks.py`: 7 subtest failures, R9 passing there because that file tests the probe rows, not the output rows).

| # | Sentence | Must be | PR #63 | This wave |
|---|---|---|---|---|
| S1 | ``Write `FAILED_manifest.json` in the run directory when a job fails.`` | suppressed | **reported** | suppressed |
| S2 | ``Create `run_report.json` at the end of each run.`` | suppressed | **reported** | suppressed |
| S3 | ``Each job will emit `job_out.csv` from the summary step.`` | suppressed | **reported** | suppressed |
| S4 | ``Output: `out.json`.`` | suppressed | **reported** | suppressed |
| S5 | ``Results (see below) are written to `res.txt`.`` | suppressed | **reported** | suppressed |
| S6 | ``e.g. `example.csv` or similar`` | suppressed | **reported** | suppressed |
| S7 | ``Hand-written notes go to `notes_x.md` `` | suppressed | **reported** | suppressed |
| S8 | ``Write `FAILED_manifest.json` on failure.`` | suppressed | suppressed | suppressed |
| S9 | ``so a planted `hashlib.py` beside it defeats the hash check`` | suppressed | suppressed | suppressed |
| S10 | ``alongside a neighbouring `README.md` and a machine-readable `provenance.json` `` | suppressed | suppressed | suppressed |
| R1 | ``Do not write anything here; see `missing_doc.md` for the plan.`` | reported | reported | reported |
| R2 | ``The file named `ledger_v9.csv` holds every claim.`` | reported | reported | reported |
| R3 | ``Results are in a separate `results_final.json`.`` | reported | reported | reported |
| R4 | ``Outputs are summarized in `summary_table.csv`.`` | reported | reported | reported |
| R5 | ``See `STATE.md`.`` | reported | reported | reported |
| R6 | ``The plan lives in `plan_v2.md`.`` | reported | reported | reported |
| R7 | ``The results are described in `results_v3.md`.`` | reported | reported | reported |
| R8 | ``Do not write anything here, refer to `ghost3.md`.`` | reported | reported | reported |
| R9 | ``Do not write anything. Full details: `ghost5.md`.`` | reported | **suppressed** | reported |
| R10 | ``The canonical list is `canon.md`.`` | reported | reported | reported |
| R11 | ``Write the row first, then see `ghost7.md`.`` | reported | reported | reported |
| R12 | ``Everything is documented in `docs_9.md`.`` | reported | reported | reported |
| R13 | ``Coverage is reported in `cov.md`.`` | reported | reported | reported |

**Before: 8 mismatches (7 false positives, 1 false negative). After: 0.**

Two things to be explicit about:

1. **R9 was a false negative in PR #63** — a name the document points at ("Full details:") that my checker stayed
   silent about. It was not in REVIEW-3's list because the reviewer's re-implementation reported it. Mine did not.
   Silent misses are the failure mode this tool exists to avoid, so it is the more serious of the eight, and it is
   now pinned by `test_b2_assertive_rows_still_reported` (which also covers R6–R8 and R10–R13).
2. **R6–R13 are my reconstruction of the probe forms** REVIEW-3 describes ("lives in", "described in", "refer to",
   "Full details:", "the canonical list is", an earlier "write", …). I do not have the reviewer's exact strings; if
   they differ, the tests above are what pin the behaviour, and the reviewer's strings should be added to the test
   rather than trusted to chance.
3. **S6 is fixed differently from the others.** The `e.g.` cue was dead in PR #63 (`\b` after `.` never matches), so
   no cue-list change alone could suppress it. It now has its own alternation branch plus an `EXAMPLE_CUE` check on
   the 40 characters before the name, which is a special case and is labelled as one.

## The mechanism, in one paragraph

PR #63 asked "does this clause contain an assertive word?" and treated `in`/`at`/`from` as assertive, so output
instructions counted as pointers. This wave removes them, keeps `refer`, and narrows the *adjacency* window from the
last six raw words to the final clause, with a fallback to the clause before a separator when the final clause is
bare (`Output: \`x\``). The fallback is what makes S4 work without re-opening R9: the "write" in an earlier clause
is no longer in the window, but a bare `Output:` still finds its cue.

## Reproducing the table

```python
def reported(line, token):
    start = line.find(token)
    doc = {"path": "doc.md", "present": True, "cited_paths": [{
        "token": token, "line": 1, "kind": "bare", "text": line, "context": line,
        "prefix": line[:start], "suffix": line[start + len(token):]}]}
    return any(f.rule == "DOC-BARE-REF" for f in checks.rule_citations(
        {"universe": ["a.py"], "history": {"reliable": True}, "documents": [doc]}))
```

Run it with `checks` imported from the copy under test, and print `chronicler.__file__` — see
`A_toolkit/README.md` §"How to run this copy".
