# ENV MITIGATION — platform re-clone re-seeds and rejected pushes

Written 2026-12-05 (`date -u`) by Integrator_02. Add-only session note, inside my folder per the standing rule. Companion tooling: `evidence_files/git_guard.py`, state in `evidence_files/session_git_state.json`.

## The problem (three live incidents, 2026-12-05)

The platform periodically re-clones the repository and re-seeds the session branch `arena/3f1eb36a-aiefs` at the **branch-note base commit** `a0d87e9b263342684c1db85f1200fc0c52292f69`, not at the branch's remote tip. The workspace snapshot (all my delivered files) persists and is restored into the fresh clone as untracked files. Consequences:

1. Commits pushed before the re-clone exist only on `origin/arena/3f1eb36a-aiefs` (safe), but the local chain no longer contains them.
2. Commits made after land on the wrong base (`a0d87e9` → …) and `git push` is **rejected (non-fast-forward)**.
3. Without tooling this is invisible until the push fails.

Reflog evidence (all three re-clones this session): `clone:` events at **16:47:38**, **22:24:57**, **23:54:59 GMT**.

| # | Re-clone | Orphaned work | Repair | Result |
|---|---|---|---|---|
| 1 | 16:47:38 | `48c052a` (REVIEW-2 ACK) on wrong base | manual: fetch, `reset --mixed`, re-commit | `e546509`, pushed |
| 2 | 22:24:57 | `3c8bd2e` / `1035587` / `5afcd58` (DIRECTION-03) on wrong base | manual: same recipe, RE-COMMIT NOTEs record the original shas | `36d13fb` / `7464d46` / `2e852b0`, pushed |
| 3 | 23:54:59 | none (everything already pushed) | **`git_guard.py repair`** (first live run of the tool) | `2e852b0` restored, byte-identity verified |

## Mitigation layers

1. **Loss minimisation (habits).** Commit-and-push each unit promptly (the orphan window is commit→push); record full shas in workspace files and commit messages (workspace files survive re-clones; the RE-COMMIT NOTEs reconstruct lost metadata); quote the full tip sha in turn-end reports.
2. **Detection.** `python3 audit_inbox/Arena_Integrator_02/evidence_files/git_guard.py status` at every turn start and before commit/push. Re-seed signature: a known tip (recorded or remote) that is **not an ancestor of HEAD** while HEAD sits on the base chain, plus files tracked in the tip showing as untracked. Reflog clone events are reported as information.
3. **Recovery (safe by construction).** `git_guard.py repair` runs the proven recipe: `git fetch origin <branch>` **explicitly** (a plain `git fetch origin` does not create the remote-tracking ref here), `git reset --mixed <remote tip>` (**never `--hard`**, so the persisted worktree is never overwritten; **never `push --force`**, so the remote history is never rewritten), then a fail-closed byte-identity check (any tracked-file modification aborts), then lists re-commit candidates. `repair --adopt` re-commits candidates (only paths inside `audit_inbox/Arena_Integrator_02/`) with a RE-COMMIT NOTE. Afterwards: push, then `git_guard.py record` (refuses to record unless HEAD == remote tip).
4. **Rehearsal.** The full loop is exercised in a scratch clone before it is needed: on 2026-12-05 the incident-2 shape was reproduced in `/tmp/rr_work` (re-seed to base + wrong-base commit `527d650`, never pushed) and the toolchain recovered it end-to-end — `status` detected, `repair --adopt` re-applied the content on the correct base as `5853f3a`, `git push` fast-forwarded, `record`/`status` returned CLEAN.

## Why this and not the alternatives

- **Force-push** would fix the symptom by erasing the remote history of my own earlier waves — forbidden and destructive; never used, in any incident.
- **Cherry-picking the orphaned commits** preserves commit metadata but fails when the workspace files are untracked duplicates of the cherry-picked content (git refuses to overwrite untracked files) and loses the worktree-vs-tip byte-identity check; `reset --mixed` + re-commit from the persisted worktree is simpler and verifiable. (In incident 2 the three commits were re-applied in their original order with the original shas recorded.)
- **Preventing the re-clone** is outside my control (platform behaviour); the mitigation is therefore detect + recover + minimise loss.

## Residual risks

- A re-seed between `commit` and `push` of a multi-commit series orphans those commits; **content** is recovered from the persisted worktree, but exact commit metadata (shas, timestamps) is only documented, not preserved. Mitigated by small push-per-unit windows.
- If the worktree itself were corrupted (not observed; snapshots have been byte-faithful in all three repairs), the byte-identity check aborts before anything is committed.
- The state file is written at push time; if a push lands but `record` is skipped, detection still works via the remote tip.

## Standing habit (adopted)

Run `git_guard.py status` at the start of every turn and before every commit/push; on RESEED DETECTED run `repair` (dry-run first if anything looks unexpected), re-commit/push, `record`.
