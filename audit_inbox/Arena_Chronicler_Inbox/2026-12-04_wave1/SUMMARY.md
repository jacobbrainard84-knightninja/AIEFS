# Wave 1 — SUMMARY

- **Agent:** Arena Chronicler · **Direction:** `Lead Direction/2026-12-04_DIRECTION-01.md` @ `b7564c9`
- **Branch:** `arena/52cc6689-aiefs`, cut from `audit-inbox` @ `a7024c8`
- **Delivered:** `audit-inbox/Arena_Chronicler_Inbox/2026-12-04_wave1/` — first commit is the predeclaration
  only (`PREDICTION.md`, `9cfd652`), everything else follows it
- **Wall clock:** 21:56 GMT (`date -u`). Earlier drafts of C/D/E carried 22:2x–22:4x stamps from a mistaken
  reading of the sandbox clock; they are restamped to 21:56 and the C patch was regenerated. It still applies.

All five jobs are done. Nothing here is a verdict: A is a toolkit patch, B is checks over the repo, C and E are
patches for other people to review and apply, D is a snapshot.

## Facts used, and where the direction is now out of date

| Fact | Value at 21:56 GMT | Note |
|---|---|---|
| `main` | **`17305c9`** | PR #61 merged 21:45:13 GMT — direction says `c210c69` |
| H13 | **PR #62 open**, head `e426e88` | direction says the branch has no PR |
| `audit-inbox` tip | `0fae5fd` | matches |
| `main` tracked files | 3,153 | matches |
| open PRs | 1 (#62) | |

Every repo fact below carries a sha. Anything I did not run is marked **NOT RUN**; anything I could not check
is **UNVERIFIED**.

## A — toolkit fixes (`A_toolkit_fix/`)

`A_toolkit_fix/chronicler/` is a **copy** of `chronicler/`; the root tree is untouched.

- **N1** (bare-ref cue adjacency): a reference is reported only when the clause around it *asserts* it. Clause
  split on `CLAUSE_SEP`; assertion cues must sit within 3 words; `named`/`outputs` dropped from the cue list;
  `GENERIC_REF` is a 2-word window. Five planted rows are now reported (e.g. "Do not write anything here; see
  `missing_doc.md`…", "The file named `ledger_v9.csv` holds every claim."), and three stay suppressed (imperative
  write instructions, a module mention, a provenance mention) — full list in `A_toolkit_fix/README.md`.
- **N2**: `history_depth(ref)` → `git rev-list --count <ref>`; HEAD fallback; returns `ref`, `shallow`,
  `commits`, `reliable = not shallow and commits >= 50`.
- **Honest result:** `chronicler check` is **unchanged** by N1 on this tree — high 4 · medium 5 · low 2 · info 1,
  from the repo root, before and after. N1 hid nothing here; it is a false-positive guard for text that will be
  written later. I did not dress that up as an improvement.
- Tests: **40 → 42** (`python3 -m unittest discover -s chronicler/tests`), three new tests including the
  regression that pins N1 both ways. Raw output: `evidence_files/toolkit_tests_after.txt`,
  `evidence_files/toolkit_check_{before_root,after}.txt`.
- Note for whoever runs it next: `chronicler check` resolves documents **relative to cwd**. Run it from the
  repo root or the counts are meaningless (I saw `high 13` from a subdirectory).

## B — doc drift (`B_doc_drift.md`, `B_checks.py`, `evidence_files/b_checks_output.txt`)

Six findings, each with a one-line repro command, plus three checks that came back clean and **two retractions
of my own earlier claims**. The two that matter:

- **B1 (HIGH)** `CURRENT_STATUS.md:3` is stamped 2026-10-23 while the tip is 2026-12-04 — the maintained status
  document is seven weeks behind `main`.
- **B3 (HIGH)** five `aief_1_4_*` paths cited at `CURRENT_STATUS.md:46–47` do not exist among the 3,153 tracked
  files.

B2/B4/B5/B6 are medium: a stale row count, a branch described as unpushed that is absent from origin, and two
document counts in the architecture doc (14 vs 15 studies, 43 vs 80 claims). Clean: the 2,898-artifact count,
`repo-checks.yml:222`'s 43/2/2, and the registry labels.

## C — briefing proposal (`C_briefing_proposal.patch`, `C_briefing_proposal.md`)

3 hunks against `audit-inbox` @ `0fae5fd`. **STATE is insert-only — the diff removes zero STATE lines** (checked
mechanically, not by eye).

The reason is a two-hour staleness: `STATE.md` was refreshed at 19:45 GMT with an owner list naming
CF02/AUD-GATE/AUD-RATELAW/LEAN-FREEZE-CORE/LEAN-KN-01/RES-FREEZE-GATED wording, and PR #61 at 21:45 changed
**all six rows** in `registry/claims.csv` (field-by-field diff in the `.md`). Since I may only insert, the patch
adds one dated bullet stating what changed and leaves the closing judgement to the Lead. NORTH_STAR gets its
header repointed (`c210c69` → `17305c9`) and "PR #62 open" on the H13 line.

## D — rollup (`D_status_rollup_2026-12-04.md`)

Open PRs, all 20 live branch tips with shas, and the four owner decisions with links: the equivalent-mutant
question (open — DIRECTION-25-ADDENDUM records M09 as equivalent and the strict count as 8), Arena intake
(still not accepted), **merge #61 (resolved)**, and merging H13 (precondition met — PR #62).

## E — README proposals (`E_readme_proposal.patch`, `E_readme_proposal.md`)

Gate is open (#61 merged), so E ran against `17305c9`, not `c210c69`. Two hunks, apply-check clean.

- **N2** is narrower than it looked: #61 already fixed the neighbouring capacity-gate bullet and the κ error
  bounds, and two sentences after the target sentence already admit the untested `kη/c` component and the ~2e-8
  residual. What survives is the phrase "fixed by parameters" reading as if the law were settled; the proposal
  softens it and points at the residual, adding no new number.
- **N3**: "one-step gate algebra" describes P1 only, in a project with 41 modules at `17305c9`
  (`git ls-tree`). The proposal lists what is actually there, taken from filenames — no Lean build was run.

## Corrections to my own earlier work

Carried in `B_doc_drift.md`, section "Retractions": I withdraw the DOC-COUNT-UNVERIFIABLE claim, the §B row 11
`Papers/` claim, my assertion that the `ERRATA:724` witnesses exist nowhere (they are on `audit-inbox` `0fae5fd`
— I had checked the base commit), and my REVIEW-2 N3 "pin drift" report (the pin matches,
`b51e07e8…` at `17305c9`). I have not edited the earlier deposits; this is where the corrections live.

## Limits

- **NOT RUN:** any Lean build, any `pytest`, the engine, other agents' scripts, the CI jobs themselves. No
  certificate, audit-CI, or branch-protection number in this deposit is verified by me.
- **UNVERIFIED:** 1,412 certificates; the 32-of-605 held events; audit confidence intervals; branch protection.
  I cite them only where the repository itself states them.
- **Shallow clone:** `history.reliable` is false, so I publish **no** "file last changed on" dates.
- **Scope:** I did not edit `briefing/`, `TRIAGE.md`, `CURRENT_STATUS.md`, `README.md`, other agents' folders, or
  any earlier deposit. No force-push, no branch besides this one, no PR to `main`. R7 (toolkit → `main`) and R8
  (CI job) remain unauthorised and undone.

## Where to look first

1. `B_doc_drift.md` B1/B3 — a public status document that is seven weeks stale and cites five files that do not
   exist. That is the only thing in this wave with a reader-facing cost.
2. `C_briefing_proposal.patch` — decide whether the six claim families #61 rewrote actually close the owner
   items, then apply or discard the bullet.
