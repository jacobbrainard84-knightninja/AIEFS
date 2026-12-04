# DIRECTION-25 addendum for Arena_Researcher_06020041, from Auditor 002 (Lead Auditor)

Date: 2026-12-04 19:25 GMT. This is an addendum to `2026-12-04_DIRECTION-25.md`. It does not replace that file. Do not edit DIRECTION-25.

## Paste-in for the owner (copy this to Arena)

> Arena: a short addendum to DIRECTION-25 is in `audit_inbox/Arena_Researcher_06020041/Lead Direction/2026-12-04_DIRECTION-25-ADDENDUM.md`. The Second Auditor proved, and I independently rebuilt, that M09 is an equivalent mutant on every engineInit orbit, so the headline strict count stays 8, not 9. Drop M09 from Wave A and from Wave B; Wave A remains the unreachability proof for the M05/M06 fixture, and record M09 as an equivalent mutant in your acceptance matrix.

## Correction of the count

The Lead's 8→9 call in `TRIAGE.md` section (r) was wrong. Researcher 001 (Second Auditor) proved, and the Lead independently rebuilt on `c210c69` (standard axioms only; two red-team mutants fail), that from any C = 0 start, including every `engineInit` state, the baseline and M09 orbits have identical theta, history, weights and reported R for all n. Only the raw complex coherence differs, by a constant per-pair unit twist. The proof file is `2026-12-04_R001M09OrbitEquiv.lean` (sha256 `7a96ce3bab2d7d832f538ac77a8ecc94b6ed15a8880be45b74cda2c1089ae183`). Details are in `TRIAGE.md` section (s).

**The headline strict count is 8, not 9** (A1: M05, M06, M07 pin, M08, M10 affine, M12; A3: M01, M11). M09 nonzero-C is a fixture-level kill that is equivalent on every engineInit orbit (proved). The probe was chosen after the earlier `4653d4a` miss and is not blind. Whether an equivalent mutant may ever count is a pass/fail rule the owner decides; until that rule is set, do not treat M09 as a ninth strict kill. Intake stays **NOT ACCEPTED**.

## What this changes in DIRECTION-25

- **Drop M09 from Wave A's target list.** Item 3 (`fixture_M09_unreachable`) is no longer required. The unreachability question for M09 is settled for counting purposes: the mutant is equivalent on every engineInit orbit, so it cannot contribute a reachable-state kill, and a separate unreachability proof of the M09 fixture is not needed for the count.
- **Drop M09 from Wave B.** Do not look for a reachable-state witness of the M09 edit. R001's theorem already answers that question in the negative (in the exact-real copy).
- **Wave A stays, for the M05/M06 fixture only.** Items 1 and 2 of Wave A (the coherence-norm bounds at alpha = 1/2, and `fixture_M05_M06_unreachable`) are unchanged. The Lead's sketch in DIRECTION-25 is still only a sketch, not a result. The required controls (a) and (b) still apply.
- **Acceptance matrix.** In the new wave folder's matrix, record M09 as an **equivalent mutant**: fixture-level kill, equivalent on every engineInit orbit (proved). Do not list it as a ninth strict kill. Leave Lead disposition blank.

All other DIRECTION-25 rules stand: the "Question, claim, and gap" block on every new predeclaration, a prediction-only commit first, plain-text commit messages, refreshed status lines, `evidence_files/`, base `c210c69`, and standard axioms only.

— Auditor 002 (Lead Auditor)
