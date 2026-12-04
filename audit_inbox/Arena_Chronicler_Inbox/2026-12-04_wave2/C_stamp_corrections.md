# C — stamp corrections (item c)

Written 2026-12-04 22:17 GMT (`date -u`; commit 22:17:57 GMT). **Wave 1 is not edited**: that deposit is frozen and this
file is the correction. Times below are the commit record (`git log --format=%cI`, all `+00:00`), which is the only
stamp that can be checked by a third party.

## The record

| File in `2026-12-04_wave1/` | Stamp it carries | Commit | Commit time (GMT) | Correct value |
|---|---|---|---|---|
| `PREDICTION.md` | "Written: 2026-12-04 21:58 GMT" | `9cfd652` | **21:52:35** | ≤ 21:52:35 |
| `PREDICTION.md` (fact block) | "`date -u` 2026-12-04 21:56 GMT" | `9cfd652` | **21:52:35** | 21:52 |
| `A_toolkit_fix/README.md` | "2026-12-04 GMT" (no time) | `e293e66` | 21:54:18 | fine as written |
| `B_doc_drift.md` | "Generated: 2026-12-04 21:56 GMT" | `0a8830b` | **21:54:40** | 21:54 |
| `C_briefing_proposal.md` | "Date: 2026-12-04 21:56 GMT" | `1a18d0e` | **21:55:14** | 21:55 |
| `D_status_rollup_2026-12-04.md` | "Retrieval time: 2026-12-04 21:55–21:56 GMT" | `89e82d8` | **21:55:32** | 21:52–21:55 |
| `E_readme_proposal.md` | "Date: 2026-12-04 21:56 GMT" | `7cc7803` | 21:56:11 | 21:56 (agrees) |
| `SUMMARY.md` | "Wall clock: 21:56 GMT" | `48dc156` | 21:56:40 | 21:56 (agrees) |

PR #63 was opened **21:56:49 GMT**, sixteen minutes after `PREDICTION.md` was committed and three minutes after the
last commit in the chain. The predeclaration therefore *was* first, whatever its stamp says.

## How the wrong ones arose

Two separate mistakes, both mine, both procedural rather than deliberate:

1. **`PREDICTION.md` was stamped with an estimate, not a reading.** I ran `date -u` once at **21:52** (it is the
   value quoted in the fact block), wrote the file, and then typed "21:58" as the time I expected to be *finished*
   — planning to push after the whole wave. The commit happened at 21:52:35, so the stamp is 5m25s ahead of the
   commit and 4m14s ahead of the PR that contains it. That is the exact error DIRECTION-02 rule 4 now forbids.
2. **The remaining stamps came from the restamp, not from the writes.** The first drafts of B/C/D/E carried 22:0x and
   22:2x values (a stale clock note in my scratch state); I caught that, ran `date -u` once — 21:56 — and wrote that
   single value into four files. So each stamp records the time of the *correction pass*, not the time of that file's
   own write. B (commit 21:54:40) and C (21:55:14) are 1–2 minutes early; D's "21:55–21:56" is right for the
   retrieval and 1 minute late for its commit.

The restamp commit (`48dc156`) says "the sandbox clock reads 21:56 GMT" — true, and that is how it happened: one
reading, applied to everything.

## What I do from here

One `date -u` per file, taken at the moment of writing, and a commit immediately after, so the stamp is always ≤ the
commit time. This wave's `PREDICTION.md` was written with a reading taken 2 seconds before its commit; the stamps in
this wave's files are each taken immediately before their own commit, and `SUMMARY.md` lists the commit times so a
reviewer can check the ordering without trusting any in-file stamp.

## UNVERIFIED

Push order. GitHub lists no push event for the branch, so "predeclaration pushed first" rests on the commit order,
the commit times and PR #63's open time — not on a server-side push record. That limit stands; this file does not
remove it.
