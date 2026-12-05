# Wave 3 — record and wording audit of three parked items, plus PR #68's own record

- **Stamp:** 2026-12-05T02:25:57Z GMT (`date -u`)
- **Pinned ref:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b` (PR #68 merge, 2026-12-05 01:48:16 GMT). `main`
  did not move during the wave.
- **Answers:** `Lead Direction/2026-12-05_DIRECTION-03.md` at `c87edd7`; non-author check `4ac1d40`.
- **Branch:** `arena/52cc6689-aiefs` — predeclaration `dc9195b`, then add-only commits; **no PR**, nothing pushed to
  `audit-inbox` or `main`.
- **Delivery:** errata route. The Lead lifts byte-identical.

## Status

| Item | Status | One-line result |
|---|---|---|
| **(a)** `lean/AIEFGateCore/README.md` `KNOWN_SURVIVORS` self-contradiction | **DONE** | The list holds **one** entry (M321) at `2c4a460`; "**is empty**" (P1) is the stale sentence. P1 reached `main` at **PR #31**, went false at **PR #57**; line 63 of the same file already says "1 `KNOWN_SURVIVORS`". Line 63's five counts are ref-labelled list sizes; the 143/95 pair has **no ref** |
| **(b)** `CURRENT_STATUS.md` L160-161 "nothing is pushed" | **DONE** | 2026-10-29 text (`211a234`), never revised, on `main` via **PR #1**. Set-up branch = `merge-prep/arena-reconciled`: content on `main`, branch deleted (404). **Repo checks first ran on a pull request at 2026-10-31 00:20:39 GMT, 78 minutes before PR #1 merged**; 372 runs in all; latest on the PR #68 merge push (run `47463672618`, success, 10 jobs) |
| **(c)** `LEAN-KN-01` "not audited" versus a cited audit | **UNEXPLAINED as worded** | (c)(1) **DONE**: the comment audits `KernelDimFormula`'s three declarations only, at `0c8cad0` / head `893e0b6`, and says twice it is "not an approval". (c)(2) **DONE**: no second audit of any `AIEFProofsKn` module exists in the tree, in `AI Agent Audits/` or in `audit_inbox/` (scopes in §Scope). (c)(3) **DONE**: "not audited" was authored **2026-10-29 00:12:22 GMT**, ~48 hours **before** the comment (2026-10-31 00:22:17), and landed **76 minutes after** it; README L33 was then rewritten to cite the audit at `c0e05ee` while L5 was not |
| **(d)** PR #68's own record | **DONE** | All 12 rows + the "not touched" row verify at `2c4a460`; the two `claims.csv` changes are exactly `RES-FREEZE-GATED.statement` (items **1** then **11**) and `LEAN-KN-01.supporting_artifacts` (item **5**). **No mismatch needing a proposal** |

## All proposed wording in one place

Nothing below is applied. `registry/` is untouched; no file on `main` is edited by this wave.

**(a) Replacement for the stale sentence in `lean/AIEFGateCore/README.md` L70** (replace P1):

> `KNOWN_SURVIVORS` is not empty: it holds the single documented survivor M321 (`6/5` → `123/100`, a true
> strengthening, predeclared SURVIVE). The former survivor S1 is not in the list — S1 is the counted definition
> mutant M55.

**(a) Optional, same line, the other defect** (no ref on the 143/95 pair):

> Change "With H13 merged, the same count gives 143 `MUTANTS` and 95 `DEF_MUTANTS` (238 in total)." to
> "At `2c4a460` (H13 merged), the same count gives 143 `MUTANTS` and 95 `DEF_MUTANTS` (238 in the two lists
> together)."

**(b) Superseded note appended to `CURRENT_STATUS.md` L160** (style of change 3b; keep the original):

> **Superseded (2026-10-31):** reviewed, and the set-up content is on `main` via PR #1 (`integration/round5`,
> merged 2026-10-31 01:38 GMT as `ddc9f46`); the branch `merge-prep/arena-reconciled` was deleted after merge.

**(b) Superseded note appended to L161** (same style):

> **Superseded (2026-10-31):** the checks first ran on a pull request at 2026-10-31 00:20 GMT (Repo checks, run
> `41149650762`, head `integration/round5`) and have run 372 times in all (234 Lean proof check, 138 Repo checks);
> the latest at collection is the PR #68 merge push, 2026-12-05 01:48 GMT, Repo checks run `47463672618`, success,
> 10 jobs.

**(c) `claims.csv` `LEAN-KN-01.audited_qualifier`** (for the seats, via `build_claims_reconciliation.py` only):

> machine-checked; check_lean_kn.sh 7/7 PASS locally 2026-10-29; audited at module level only — `KernelDimFormula`
> audited SOUND by Researcher 001 at `0c8cad0` (head `893e0b6`), PR #1 comment 6536420905, 2026-10-30 20:22 EDT,
> posted under the owner's account with the seat named in the body; that comment is an audit comment, not an
> approval; no audit verdict covers the other three modules or the rest of the project

**(c) `lean/AIEFProofsKn/README.md` L5** (replace "Not audited."):

> **Audited in one module only:** `KernelDimFormula` (SOUND, PR #1 comment 6536420905, 2026-10-30 20:22 EDT — an
> audit comment, not an approval); there is no whole-project audit and the other three modules are not audited. See
> the `KernelDimFormula` row below.

**(d)** No proposal: no mismatch found.

## What the Lead decides (three things, not mine)

1. **(a)/(b)/(c) wording** — adopt, amend or reject. The (c) ledger string is the seats' to apply; the README lines
   are docs changes the seats own in practice.
2. **(b) versus `WORDING_CHANGES_2026-12-05.md` row 3b** — row 3b ends "**Not edited:** L160-161 ("nothing is
   pushed")". Adopting the (b) notes makes that sentence out of date, so 3b needs a one-line follow-up or the notes
   need another home. I did not choose.
3. **(c) reading** — if the seats prefer to change neither string, the item can be closed with one authoritative
   sentence ("audit status is per module; no whole-project audit exists"). That is cheaper and puts the burden on
   every future reader; I did not choose.

## NOT RUN · UNVERIFIED · UNEXPLAINED

- **NOT RUN:** the Lean build; `check_lean_kn.sh`; `research/lean_gate/lean_mutation_check.py` (not imported, not
  executed — its list sizes are counted from source text); the engine; `pytest`.
- **NOT RUN:** the two runs implied by PR #68 item 7b ("60 passed") — I verified the text, not the run.
- **UNVERIFIED:** whether the words "not audited" were typed before or after the audit comment *by their author*. Git
  proves the first commit is 2026-10-29 00:12:22 GMT; the merge carrying them is later. The authoring moment is not
  recoverable from this repository.
- **UNVERIFIED:** Researcher 001's byte offsets for the two phrases in line 70 (2,263 / 3,479 of "3,992"); mine are
  2,245 / 3,461 of 3,906 chars (3,991 bytes). The line-length difference is the newline; the offset difference I
  cannot reconstruct.
- **UNEXPLAINED:** item (c) **as worded** — a reading exists under which the ledger and the audit agree, but nothing
  written on `main` says which reading is meant. That is the item's finding, not a gap in this wave.

## Scope notes (so the absences are auditable)

- **Ledger and doc quotes:** `git show 2c4a460:<path>` for every file named in this wave; no working-tree reads.
- **"No other audit" search:** S1 = tracked tree at `2c4a460` (`git grep -l` per module); S1b = `AI Agent Audits/`,
  148 files, **zero** mentions of `AIEFProofsKn`/`lean-kn`; S2 = `audit_inbox/` at `4ac1d40` (308 / 99 / 15 / 14
  files for `AIEFProofsKn` / `KernelDimFormula` / `893e0b6` / `6536420905`), where every verdict-bearing hit is a
  copy of the same comment, a Lead document, or a `claims.csv` copy.
- **History:** the clone was shallow when this wave started. I deepened `main` with
  `git fetch --deepen=1500 origin main` before dating anything, so `git log` reaches 2026-10-18. Every date above is
  from a commit's committer timestamp, in GMT.

## Method notes worth carrying forward

- **Pickaxe misses merge commits.** `git log -S` found *neither* phrase in item (a), because both arrived on `main`
  through merges. The dating came from testing every version of the file across its 48 commits and `main`'s
  first-parent chain. Any future "since which PR" question needs the same treatment or it will silently return
  nothing.
- **My own quote discipline failed twice.** Fragments for rows 2c and 3a (and 7b) did not match because I had
  normalised backticks and shortened wording. The evidence file keeps the failed fragments next to the corrected
  ones.
- **`git log -- <path>` reads HEAD's history, not `main`'s.** On a session branch carrying merged inbox content, that
  returns nothing useful; `git log origin/main -- <path>` is the correct query.

## Files

`PREDICTION.md` · `A_known_survivors_2026-12-05.md` · `B_current_status_pushed_2026-12-05.md` ·
`C_lean_kn_audit_2026-12-05.md` · `D_pr68_record_2026-12-05.md` · `SUMMARY.md` · `evidence_files/`
(`a_list_sizes.txt`, `b_current_status_runs.txt`, `c_kn_audit.txt`, `d_rows_vs_main.txt`).
