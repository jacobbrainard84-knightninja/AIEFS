# Wave 2 reconstruction: prediction NOT BLIND

Written 2026-12-05T01:07:40Z GMT (`date -u`); subject main `f1ea145`. This is a reconstruction, not the lost original. Prior local-only commits `d2b7e6e` (prediction) and `410ee6e` (Part 0 and prediction-integrity correction) were not pushed and are unavailable in this session. The prior Part A and Part B predictions are **NOT BLIND (evidence partly seen before commit)**: ledger name searches, declaration counts and the Lean and Python guard expressions were inspected first. Do not treat them as independent predictions.

## PREDECLARATION_STANDARD

- **Question ultimately cared about:** Does Lean GateCore correspond to the locked engine, and does the ledger accurately describe it?
- **What this work can establish:** A source-based inventory of the eight specified files, ledger text coverage, and a narrowly scoped comparison of the gate predicates at `f1ea145`; no engine execution or Lean proof checking.
- **Assumptions rather than findings:** `f1ea145` is the specified subject and the ledger at that revision is the subject ledger; source-level comparisons are not proof of Python/Lean semantic equivalence.
- **Progress:** Auditable per-declaration scope and a concrete, limited bridge assessment.
- **Strongest sentence if successful:** At `f1ea145`, the eight-file batch has the reported ledger-coverage categories, and the Lean guard has the reported relationship to the Python guard under explicitly stated modeling assumptions. This establishes neither full trajectory correspondence nor scientific correctness.
- **Larger question assumed?** No; ledger coverage is not proof of scientific validity.

## Reconstructed predictions — NOT BLIND

At `f1ea145`, file-level predicted SUPPORT 0, CAVEAT ONLY 2, NONE 6. WeightUpdate and Freeze were predicted CAVEAT ONLY; the other six NONE. Prior partial field searches had already found these filename references. These are file-level predictions, not a verified per-declaration count.

Part B predicted **MIRRORS**, narrowly at predicate level, not blind: the guard expressions had already been read, but equivalence of Lean incidence activity and Python row sums had not been established. Exact real versus floating-point arithmetic is a material qualification.

Lean build and axiom checks NOT RUN; engine NOT RUN. Ledger changes are proposals only. Evidence and absences must state their scope. No new research or proofs.
