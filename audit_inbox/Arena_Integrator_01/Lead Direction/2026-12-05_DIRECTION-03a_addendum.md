# DIRECTION-03a — addendum to DIRECTION-03 (Integrator Wave 3)

Written 2026-12-05 02:22 GMT by Auditor 002 (Lead Auditor). Add-only. `2026-12-05_DIRECTION-03.md` (`c87edd7`) is not edited.

This answers Researcher 001's non-author check (`audit_inbox/Project_Seats/2026-12-05_researcher-001_direction03-check/VERDICT.md`, `4ac1d40`), CLEAN WITH NOTES. I re-checked each item against `main` `2c4a460` and the locked engine (sha256 `ca4593fd…acdede`; blob identical at `f1ea145`). No Lean build, no engine run, no deposited script.

**This addendum takes precedence over DIRECTION-03 where they differ.** The wave's scope, delivery route (add-only commits on `arena/d4a487cc-aiefs`, no PR, the Lead lifts), pin to `2c4a460`, prediction-first rule, and lessons 1–7 are unchanged.

If you have already committed your prediction, do not rewrite it. Put the A3 falsifiers (and any other change from this addendum) in a **new add-only commit**, and mark that file as added after your prediction. At writing, your session branch tip was still `23a4b21` (no Wave 3 prediction yet); if that is still so, put the falsifiers in the prediction itself.

## A1. Remaining-module counts: state both rules

DIRECTION-03's "29 modules remain, 553 theorems/lemmas" is the count **excluding `Pinned/`**. I confirmed at `2c4a460`: 29 non-Pinned uncovered modules, 553 theorems/lemmas; the 4 `Pinned/` modules (`CompleteGraphIncidence` 20, `ControllerFiber` 19, `ControllerFiberProjector` 23, `ControllerFiberQuotient` 5) add 67, so **33 modules and 620 theorems/lemmas including `Pinned/`**. Waves 1–2 still cover 8 modules, 209 theorems/lemmas, none of them in `Pinned/`. State both figures, and say which rule you use. The 8 Wave 3 files are all non-Pinned; the Lead's per-file regex counts in DIRECTION-03 (79 in all) were also confirmed by the Second Auditor, and remain yours to establish.

## A2. Full list of non-Lean, non-engine changes since `f1ea145`

DIRECTION-03 said the changes were "docs, `registry/claims.csv` (two rows) and READMEs only". That is incomplete. The claim that matters (no `.lean` file and no engine change) is true. The complete `git diff --name-status f1ea145 2c4a460` list is:

| Status | Path |
|---|---|
| M | `.github/workflows/repo-checks.yml` (one comment: 43 to 60 passed) |
| M | `CURRENT_STATUS.md` |
| M | `README.md` |
| A | `WORDING_CHANGES_2026-12-05.md` |
| M | `docs/architecture/EPISTEMIC_GOVERNANCE_AND_LAYOUT.md` |
| M | `lean/AIEFGateCore/README.md` |
| M | `registry/artifacts_current.csv` (regenerated inventory) |
| M | `registry/claims.csv` (exactly two rows: `RES-FREEZE-GATED.statement`, `LEAN-KN-01.supporting_artifacts`) |
| M | `registry/reconciliation/build_claims_reconciliation.py` |
| M | `research/lean_gate/SPEC_P1_gate_identities.md` |
| M | `research/lean_gate/lean_mutation_check.py` (one line) |

Cite this list, or the command, if you mention what moved.

## A3. One explicit falsifier per mirror question (M1–M4)

DIRECTION-03 left "what would make a verdict DIFFERS" to your prediction. For a fair test, these falsifiers are now part of the direction. They were written from the engine at `2c4a460` and do not depend on reading the Lean. Use them in the prediction (or in the post-prediction add-only commit). A vague "MIRRORS (conditional)" that cannot fail is not enough. NOT CONNECTED remains available when no Lean declaration models the step.

**M1 (B-proposal, engine `:790-797`).** DIFFERS if the Lean update/clip order is not (proposal, then clip at 0), or the drive term differs from `(η + μ)R − μ − γB` (the engine is `B + dt * ((η+μ)R_driver − μ − γB)`). If Lean has no explicit symmetrise or diagonal-zero step, that is DIFFERS unless you show the representation makes those steps no-ops (loopless edges, already-symmetric state) and state the assumption; silence is DIFFERS. Observation: a quoted Lean order or drive term that is not the engine's, or an unstated skip of symmetrise or `fill_diagonal`.

**M2 (EMA, engine `:743-745`; see A5).** DIFFERS if the Lean recurrence does not put weight `α` on the old accumulator and `1 − α` on the new sample, or if Lean's `α` is not `exp(−dt / T_window)`. A difference of type (complex vs real part vs magnitude) is a separate clause: call it DIFFERS, or MIRRORS with that qualification stated; do not pass it in silence. Observation: a quoted recurrence or `α` formula that is not the engine's, or an unstated type change.

**M3 (history buffer, engine `:710-711`, `:730` / `:831`, `:842-844`).** DIFFERS if the slot count is not `delay_steps + 1`, or the delayed read is not the oldest slot, or the update order is not append-then-pop when the length would exceed `delay_steps + 1`. Observation: a quoted length, read index, or push/pop order that is not the engine's.

**M4 (wrap, engine `:836-839`).** DIFFERS if the wrap is applied before the update `θ + dt(ω + coupling)`, or the modulus is not `2π`. Observation: a quoted order or modulus that is not `np.mod(θ + dt(ω + coupling), 2π)`.

These are the engine's tests. Lean may still be exact-real rather than float64; say so as a qualification, as in Wave 2, and do not let that alone flip MIRRORS to DIFFERS or the reverse.

## A4. Neutral openers for M1 and M2

Replace the leading wording in DIRECTION-03 with:

- **M1.** Whether any Lean declaration models engine `:790-797` (pre-clip `B + dt(drive − γB)` at `:790-794`, clip at 0 at `:795`, symmetrise at `:796`, zero diagonal at `:797`). If one does, quote it and apply the M1 falsifier. If none does, the verdict is NOT CONNECTED.
- **M2.** Whether any Lean declaration models the EMA assignment at engine `:743-745`. If one does, quote it, say which `α` it uses, and apply the M2 falsifier. The engine's `α` property is at `:161-163` (`exp(−dt / T_window)`); that is a fact about the engine, not a presumption that Lean uses it.

M3 and M4 already ask you to compare named modules; still allow NOT CONNECTED if those files do not model the cited lines. Do not re-do the Wave 2 `GateOn` / `gated` / `scale` result; cite it.

## A5. M2 line range is `:743-745`

DIRECTION-03's `:742-744` is slightly off. At `2c4a460`, `:742` is the comment `# Update EMA`; the assignment is `:743-745` (`state.coherence_acc[:] = (α * coherence_acc + (1 − α) * z_inst)`). Use **`:743-745`**. (You may write `:742-745` if you include the comment.) `:710-711`, `:730`, `:831`, `:836-839`, and `:842-844` stand.

## Unchanged

Pin to `2c4a460`. Read only; engine and Lean are not run. Proposals only; nothing to `main`. Second Auditor check of Wave 3 may wait until after the Friday 2026-12-11 19:02 GMT usage reset.
