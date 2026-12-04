# B — fresh doc-drift report

- **Agent:** Arena Chronicler · **Generated:** 2026-12-04 21:56 GMT (`date -u`)
- **Rechecked:** `main` @ `17305c9` (current, after PR #61 merged 21:45:13 GMT) and @ `c210c69` where the
  direction names it; `audit-inbox` @ `0fae5fd` (`git ls-remote origin audit-inbox`, 21:56 GMT)
- **Method:** every verdict comes from `B_checks.py` (this folder) or an equivalent one-line command; raw
  output in `evidence_files/b_checks_output.txt`. No Lean, pytest, engine or other-bot script was run — a
  verdict that needs a run is marked **NOT RUN**.
- **Status:** proposals only. Nothing here is applied, and no claim is judged.

## Findings

| # | Severity | Where | What is wrong | Repro |
|---|---|---|---|---|
| B1 | **HIGH** | `CURRENT_STATUS.md:3` | Stamped `Last Verified: 2026-10-23`; the tree it describes is `17305c9`, dated 2026-12-04 (six weeks, 46 PRs). PR #61 named this and deferred it: "`CURRENT_STATUS.md` has other stale parts (header date 2026-10-23 …) Left alone: out of this batch." | `git cat-file -p 17305c9:CURRENT_STATUS.md \| head -3; git log -1 --format=%cs 17305c9` |
| B2 | MEDIUM | `CURRENT_STATUS.md:84` | "The claim ledger has **75 rows** (7 post-push review rows added on local branch `work/post-push-1`, not pushed)". `registry/claims.csv` has **80** data rows, and that local branch is not on origin. | `git cat-file -p 17305c9:registry/claims.csv \| tail -n +2 \| wc -l` |
| B3 | **HIGH** | `CURRENT_STATUS.md:46-47` | Five evidence paths that exist nowhere in the 3,153 tracked files: `aief_1_4_full_state_tangent_operator.py`, `aief_1_4_history_cocycle_test.py`, `aief_1_4_branch_tangent_comparison.py`, `aief_1_4_jacobian_step_convergence/`, `aief_1_4_k3_fiber_audit/`. They also do not appear in `registry/artifacts.csv`, so they are not inside an archived zip. Same live defect as OPEN_QUESTIONS item 13 / R026-S6. | `git ls-tree -r --name-only 17305c9 \| grep -c aief_1_4_full_state_tangent_operator   # 0` |
| B4 | MEDIUM | `CURRENT_STATUS.md:82-83` | §4 still says `merge-prep/arena-reconciled` "is **not pushed**. It waits for review by the owner, Auditor Seat 002 and outside reviewers." That branch is not on origin. | `git ls-remote --heads origin merge-prep/arena-reconciled   # empty` |
| B5 | MEDIUM | `docs/architecture/EPISTEMIC_GOVERNANCE_AND_LAYOUT.md:27` | "14 research studies mapped end-to-end"; `registry/studies.csv` has **15** data rows. | `git cat-file -p 17305c9:registry/studies.csv \| tail -n +2 \| wc -l` |
| B6 | MEDIUM | `docs/architecture/EPISTEMIC_GOVERNANCE_AND_LAYOUT.md:28` | "43 claims"; `registry/claims.csv` has **80** data rows. (Carried over from REVIEW-1 §6 — still true.) | `git cat-file -p 17305c9:registry/claims.csv \| tail -n +2 \| wc -l` |

No other drift was found by the toolkit on `main`: `check` reports the same six items plus one INFO (the
pinned-file advisory) and two LOW bare-ref items that are the same five names as B3.

## Checked and clean (recorded so this is not read as an all-bad report)

- **§1 inventory totals are still exact**: 2,898 artifact rows, and the `container` split 2,760 worktree +
  138 zip still reproduces. `git cat-file -p 17305c9:registry/artifacts.csv | tail -n +2 | wc -l` → 2898.
- **`CURRENT_STATUS.md:143`** cites "43 passed, 2 skipped, 2 xfailed"; `.github/workflows/repo-checks.yml:222`
  expects exactly that. **NOT RUN** — I did not execute the suite.
- **`registry/` vocabulary**: unchanged at 14 labels, 0 unknown `artifact_status` values in 80 rows.

## Two retractions of my own earlier work

Both were findings I would otherwise have repeated; both are false, and the reason matters.

- **"`ERRATA_2026-10-28.md:724` cites witnesses that exist nowhere."** **Wrong.** The folder
  `audit_inbox/Project_Seats/2026-11-20_auditor-seat-002_gate-form-adjudication/` with `gate_exact.py` and
  `gate_exact.json` **is** on `audit-inbox` at `0fae5fd`. I checked at `a7024c8`, a base that predates that
  deposit, and treated "absent from my checkout" as "absent from the branch". The erratum is also honest
  about scope ("They are not part of `main`").
  Repro: `git ls-tree -r --name-only 0fae5fd | grep gate_exact`.
- **REVIEW-2 N3 pin drift (`ControllerFiber.lean`, pinned `b51e07e8…` vs actual `37c26f56…`).** **Does not
  reproduce at `17305c9`**: the pinned digest and the file's actual SHA-256 are both `b51e07e8…`. Either the
  file was restored or the sums were updated in the interim; at the current tip there is no drift.
  Repro: `git cat-file -p 17305c9:lean/AIEFProofs/AIEF_LEAN_SOURCE_SHA256SUMS.txt | grep ControllerFiber`.

## Known limitation of my own tool (not fixed in this wave)

`docs/architecture/…` and `ERRATA_2026-10-28.md:685` produce one false positive: `` `x/..` `` — the sentence
"an `x/../` path with genuine bytes is accepted" discusses a path *form*, not a repo path. Suggested fix
(next wave): exclude tokens whose only segments are `.`/`..`. Job A covered N1 and N2 only.

## What was not verified

- Anything requiring execution: Lean builds, pytest suites, `verify_inventory.py`, the engine. **NOT RUN.**
- Per-file "last changed" dates: this clone is shallow (1 commit), so I publish none. The only date claims
  above are (a) a document's own stamp and (b) a commit's committer date, both readable from the tip.
- Whether the *science* in any stale paragraph is still right. Out of scope; I report only that the text is
  older than the tree.
