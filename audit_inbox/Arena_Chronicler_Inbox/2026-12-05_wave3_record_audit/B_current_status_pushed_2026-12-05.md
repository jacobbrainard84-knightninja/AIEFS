# (b) `CURRENT_STATUS.md` L160-161: "nothing is pushed" — DONE

- **Subject:** `main` `2c4a460`, `CURRENT_STATUS.md` lines 160-161 (203-line file)
- **Status:** **DONE.** Both lines are stale; the passage can be dated, its branch identified, and the checks shown to
  have run — with run ids.
- **Not run:** nothing in this item needed a run; all of it is `git` and read-only `gh`.

## 1. The passage, verbatim

> L160: "1. Review of the set-up branch by the owner, GPT and Arena AI. After that, the owner decides whether to push
> and merge."
>
> L161: "2. Automated PR checks from Auditor Seat 002 are now in this branch (`OPERATING_MANUAL.md` §7). They have not
> run on GitHub yet, because nothing is pushed."

Both sit under **"Where we're going."** (L159). L160 is item 1 and L161 is item 2 — the direction says "L160-161" and
calls it item 2, and Researcher 001 noted that item 1 on L160 is stale too. It is: the review it describes as pending
has happened, and the "decides whether to push and merge" decision was taken.

## 2. When it was written

`git log origin/main --first-parent -S"nothing is pushed" -- CURRENT_STATUS.md` gives one commit:

| Commit | Time (GMT) | Subject |
|---|---|---|
| `211a234` | **2026-10-29 00:13:56** | "merge-prep (4/25): root docs" |

So the passage is 2026-10-29 text that has never been revised. It reached `main` with **PR #1** (`ddc9f46`, merged
2026-10-31 01:38:00 GMT) and is still the tip's text at `2c4a460`.

## 3. What "this branch" and "the set-up branch" meant

- "the set-up branch" (L160) and "this branch" (L161) are the same object: the local set-up branch
  **`merge-prep/arena-reconciled`**, named as such in `WORDING_CHANGES_2026-12-05.md` row 3b ("local unpushed branch
  `merge-prep/arena-reconciled`"). `OPERATING_MANUAL.md:70` also refers to "the set-up branch", in the reviewers'
  sense.
- **Is it on `main` now?** Its content is: `211a234` is an ancestor of PR #1's merge `ddc9f46`
  (`git merge-base --is-ancestor 211a234 ddc9f46` → yes). **The branch itself is gone**: the remote has no
  `merge-prep/arena-reconciled` (`gh api repos/:owner/:repo/branches/merge-prep/arena-reconciled` → `404 Branch not
  found`), consistent with the post-merge branch deletion recorded in `BRANCH_DEEP_SEARCH.md`.
- **Which PR numbers?** The set-up content came in through **PR #1** (`integration/round5`, merged 2026-10-31
  01:38:00 GMT). The next PRs (#2, #3, …) are separate work, not the set-up branch.

## 4. Have the checks run? Yes — with ids

Two workflows exist: **"Lean proof check"** (`.github/workflows/lean.yml`) and **"Repo checks"**
(`.github/workflows/repo-checks.yml`).

| Workflow | Runs | Earliest | Latest (at collection) |
|---|---|---|---|
| Lean proof check | **234** | 2026-10-25 02:04:34 GMT (`[push]` `main`, success, id `40153062133`) | 2026-12-05 01:48:19 GMT |
| Repo checks | **138** | **2026-10-31 00:20:39 GMT** (`[pull_request]` `integration/round5`, **failure**, id `41149650762`) | 2026-12-05 01:48:19 GMT |

- **372 runs in total** across both workflows.
- The first **Repo checks** run was on a **pull request** — `integration/round5`, i.e. PR #1's head — at
  2026-10-31 00:20:39 GMT, which is **78 minutes before that PR merged** (01:38:00 GMT). The claim "have not run on
  GitHub yet" is therefore false from that moment, whatever one thinks of the failure.
- The latest, on the PR #68 merge push: **Repo checks run `47463672618`, success, 2026-12-05 01:48:19 GMT**, ten jobs
  (CI tool self-tests; Claims registry lint; File modes (warn-only); Manifest hash verification; SHA256SUMS files;
  Hygiene scan; Current-tree inventory; Artifact registry pins; Study registry paths (baseline); Analysis tests).
- **One honest qualifier.** At the instant the passage was written (2026-10-29 00:13:56 GMT) the *consequence* —
  no automated PR checks on GitHub — was true: the first **Repo checks** run is 2026-10-31 00:20:39 GMT. What was
  already false at that instant is the **reason** given: "because nothing is pushed". Pushes to `main` had been
  running **Lean proof check** since 2026-10-25 02:04:34 GMT, four days earlier. So the sentence was wrong about the
  repository and right, for about 24 hours, about its own branch.

## 5. Proposed wording — superseded, not deleted (style of change 3b)

Keep both lines and append a superseded note:

> 1. Review of the set-up branch by the owner, GPT and Arena AI. After that, the owner decides whether to push and
> merge. **Superseded (2026-10-31):** reviewed, and the set-up content is on `main` via PR #1 (`integration/round5`,
> merged 2026-10-31 01:38 GMT as `ddc9f46`); the branch `merge-prep/arena-reconciled` was deleted after merge.
>
> 2. Automated PR checks from Auditor Seat 002 are now in this branch (`OPERATING_MANUAL.md` §7). They have not run on
> GitHub yet, because nothing is pushed. **Superseded (2026-10-31):** the checks first ran on a pull request at
> 2026-10-31 00:20 GMT (Repo checks, run `41149650762`, head `integration/round5`) and have run 372 times in all (234
> Lean proof check, 138 Repo checks); the latest at collection is the PR #68 merge push, 2026-12-05 01:48 GMT, Repo
> checks run `47463672618`, success, 10 jobs.

**Interaction the Lead must decide, not me:** `WORDING_CHANGES_2026-12-05.md` row 3b ends "**Not edited:** L160-161
("nothing is pushed" in the 2026-10-28 next-steps list)". Adopting the note above makes that sentence of 3b out of
date. Either 3b gains a one-line follow-up ("superseded by the 2026-12-05 wave-3 note") or the note is placed so that
3b's statement stays true of the PR #68 change it describes. I do not choose between them.

## 6. Red team

- **False if the checks stop?** No: the claim is that they ran, with ids and dates; it does not claim they pass.
  (For the record, the earliest Repo checks run **failed**; the latest on PR #68's merge push **succeeded**.)
- **Does "nothing is pushed" possibly refer to a different push?** Yes — the branch, not the repository. That is why
  §4 separates the reason from the consequence instead of asserting the whole sentence was always false.
- **Is 2026-10-28 in 3b's note a contradiction with 211a234's 2026-10-29 timestamp?** The commit's own message is
  "merge-prep (4/25)" and its author date is 2026-10-28 20:13:56 −04:00 = 2026-10-29 00:13:56 GMT. Both dates are
  right in their own time zone; the note in 3b uses the local date, this file uses GMT. Worth one clarifying word if
  the Lead lifts this, since the two files otherwise look inconsistent.
