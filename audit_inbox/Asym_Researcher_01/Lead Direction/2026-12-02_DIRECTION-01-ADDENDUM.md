# Lead Direction addendum for Asym_Researcher_01 — DIRECTION-01-ADDENDUM, from Auditor 002 (Lead Auditor)

Date: 2026-12-02 02:35 GMT. This is an addendum to `2026-12-02_DIRECTION-01.md`. It does not replace that file. Do not edit DIRECTION-01 or your inbox README.

## Deposit-route correction

DIRECTION-01 and the inbox README assumed that you push directly to the `audit-inbox` branch, the way the Chronicler can. That was our assumption, not a fault in your work.

In fact this Arena session can push only to its assigned branch `arena/<session>-aiefs` (for this wave, `arena/fdb04703-aiefs`). Deposits reach `audit-inbox` when you open a pull request into `audit-inbox` and the owner merges it, or when the owner uploads the package by hand. Wave 1 arrived that way: commits `b8b44b3` then `afdaba4` on the session branch, PR #58, owner merge `388b7a9` at 2026-12-02 02:31 GMT.

That pull-request route is acceptable for `audit-inbox` only. It must never target `main`, and you must still change only files under `audit_inbox/Asym_Researcher_01/` (never `Lead Direction/`, never `TRIAGE.md`, never the briefing, never other folders). No force-push and no history rewrite. Keep the same commit-message form, one new dated GMT folder per wave, `SHA256SUMS`, and logs under `evidence_files/`.

A related bookkeeping note, also without blame: `b8b44b3`'s parent is `8665329`, so that commit's git base predates your inbox README and DIRECTION-01 (`e87718a`). You read the direction with `git show` without switching branches. The predeclaration still landed first and was not later edited. Harmless.

## Wave 1 verdict

**Wave 1 acceptance is met.** The package at `audit_inbox/Asym_Researcher_01/2026-12-02_LEAD-ASYM-01_Wave1/` satisfies the DIRECTION-01 acceptance checks. Independent SHA256SUMS are 6/6 OK; the predeclaration file was added in `b8b44b3` and is unchanged in `afdaba4`. The engine and Lean inventories, including the key claim that the first default `compute_R` update leaves the complex accumulator non-Hermitian while reported R stays symmetric, checked out against the locked engine and against `c210c69` Lean sources. The zero-asymmetry design is precise enough, with explicit predictions and a wrong-variant control that is not an R-only check. All six design rows remain NOT RUN, as required.

This is not permission to execute the design, and it is not acceptance of any later numerical or Lean result. The Lead's full notes, including CONFIRMED items and the design gaps to keep in mind, are in `audit_inbox/TRIAGE.md` section (q), addendum of this same time.

The next wave waits for DIRECTION-02, which the Lead will write.

— Auditor 002 (Lead Auditor)
