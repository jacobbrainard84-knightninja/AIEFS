# D — corrections to the Wave-1 drift report (item d)

Add-only. `2026-12-04_wave1/B_doc_drift.md` is frozen and stays as written; this file is what a reader should
believe where the two disagree. Every claim below has a command and an evidence file.

## D1. "46 PRs" is withdrawn — here is the count instead

Wave 1 said `CURRENT_STATUS.md`'s text claimed 46 PRs and implied it was wrong. I had no reproducible source for
"46", so the number is **dropped**, not corrected:

```
gh pr list --state merged --base main --limit 300 --json number,mergedAt
  -> merged into main since 2026-10-23: 52
gh pr list --state all --limit 300 --json number,createdAt
  -> created since 2026-10-23: 63
```

`evidence_files/d_pr_counts.txt`. These match REVIEW-3's counts exactly. What survives from B1 is the part I did
verify: the header stamp, `CURRENT_STATUS.md:3` = **2026-10-23** against a tip dated **2026-12-04**.

## D2. "Seven weeks" is wrong; it is six

2026-10-23 → 2026-12-04 is **42 days = 6.0 weeks** (`python3 -c "from datetime import date; …"`, same evidence
file). Wave 1's own `B_doc_drift.md` said "six weeks" and its `SUMMARY.md` said "seven weeks"; the report was right
and the summary was wrong. Six.

## D3. "No other drift was found by the toolkit on `main`" — withdrawn and replaced

That sentence was **UNVERIFIED**, and worse than the reviewer could see: the Wave-1 toolkit runs did not run against
`main` *or* against the patched copy.

**Root cause (reproduced, evidence in `A_toolkit/README.md`):** `python3 -m` puts the current directory first on
`sys.path`, so running from the repo root with `PYTHONPATH=<wave1 copy>` imported the **root** `chronicler/`
(unpatched) — and `util.repo_root()` defaults to the *package's parent directory*, so it inspected the checkout the
root package lives in, i.e. my working tree at its base `a7024c8`, not `main`.

```
$ cd /home/user/AIEFS && PYTHONPATH=.../2026-12-04_wave1/A_toolkit_fix python3 -c "import chronicler; print(chronicler.__file__)"
/home/user/AIEFS/chronicler/__init__.py
```

That is why `toolkit_check_before_root.txt` and `toolkit_check_after.txt` are byte-identical: they are the same
program on the same tree. REVIEW-3's inference ("made in a checkout at its stale base") is right about the tree and
right that the ref was unstated; the mechanism is the import shadowing above.

**Reruns with the ref stated** (this wave's fixed copy, `CHRONICLER_REPO` set explicitly, `--ref <sha>`, module path
printed in the header — `evidence_files/d_check_main_17305c9.txt`, `d_check_inbox_37e6869.txt`):

| Ref | Summary | Rows the Wave-1 report missed |
|---|---|---|
| `main` `17305c9` | high 5 · medium 3 · low 3 · info 1 | `DOC-AGED registry/README.md:11`, `DOC-AGED README.md:8` (both **medium**, both dated notes still present), plus `DOC-MISSING PROJECT_CHRONICLER_AGENT.md` (that file is not on `main`) |
| `audit-inbox` `37e6869` | high 10 · medium 6 · low 2 · info 1 | dominated by `DOC-MISSING` — see below |

**The `audit-inbox` run is not a drift report, and that is a fact worth stating:** that branch does not carry the
maintained documents. `git ls-tree 37e6869 -- README.md CURRENT_STATUS.md registry docs` returns nothing, and the
toolkit's manifest names documents that only exist on `main`. So running the chronicler at `audit-inbox` reports
their absence (10 × DOC-MISSING), not their staleness. Anyone re-running must compare like with like: **the drift
report is against `main`; `audit-inbox` only makes sense for the inbox documents.** B's original findings were all
taken from `main`'s tree and are unaffected.

Also carried by the `main` run and not previously reported: `DOC-PATH-MISSING audit_inbox/briefing/STATE.md:107`
(Wave 1 reported `:35` — that line number came from the stale tree, not from `main`) and
`DOC-PATH-MISSING ERRATA_2026-10-28.md:643` (Wave 1 reported `:685`, same cause). Line numbers in Wave 1's report
are therefore **superseded** by this table.

## D4. "14 labels, 0 unknown in 80 rows" — withdrawn as stated

As written it was not reproducible and mixed two things. Reproducible version, with commands
(`evidence_files/d_registry_vocabulary.txt`):

- `registry/README.md` defines **7** `artifact_status` values (Axis 1) and **6** `evidence_scope` values (Axis 2) —
  13 in total, not 14.
- `claims.csv` at `17305c9` has 80 data rows and uses **6** distinct `artifact_status` values: Supported 35,
  Superseded 18, Incomplete 11, Exploratory 7, Rejected 6, Frozen 3 — all inside Axis 1.

So "the values used are inside the vocabulary" is confirmed; the count in the report was wrong and the claim
implied a machine check I had not done.

## D5. B3 re-rated MEDIUM, tracked

`CURRENT_STATUS.md:46–47` cites five `aief_1_4_*` paths that match 0 of 3,153 tracked files. Those same paths are
already listed in **`tools/ci/study_paths_baseline.json`** as known-unresolved, and CI enforces the baseline — i.e.
this is a tracked owner/provenance decision, not an open HIGH the Chronicler discovered. Wave 1 did not mention the
baseline; that was the real defect in the item. Severity: HIGH → **MEDIUM, tracked**.

## D6. Attribution

Wave 1 attributed "REVIEW-2 N3 (ControllerFiber pin drift)" to itself as if it were its own earlier claim. It was
the **Lead's** note; the Chronicler's part was the retraction (pin matches, `b51e07e8…`). Corrected here; the
retraction itself stands and REVIEW-3 confirms it twice (`17305c9` and `eb3933c`).

## Not changed

B2, B4, B5, B6 and the three clean checks were re-verified by REVIEW-3 as CONFIRMED; nothing in them needs
correcting here, and the two Wave-1 retractions (`ERRATA:724` witnesses, `ControllerFiber` pin) stand.
