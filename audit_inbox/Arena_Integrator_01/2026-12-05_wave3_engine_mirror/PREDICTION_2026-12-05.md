# PREDECLARATION_STANDARD — Wave 3

| Field | Predeclaration |
|---|---|
| Question we ultimately care about | How faithfully do the project's Lean models describe the locked engine dynamics? |
| Claim this work can establish | Source-level, explicitly scoped inventories of eight named GateCore modules and conditional comparisons of four named Lean and Python operations at `2c4a460`; not a proof of whole-engine equivalence. |
| What we assume rather than establish | The specified locked engine and Git revision are the reference; correspondences between represented states, time indices and parameters must be checked or explicitly assumed. Lean statements are interpreted as source, not re-proved here. |
| What would count as progress on the larger question | An independently checked linkage of state representations, update order and all relevant engine executions to Lean under stated numerical assumptions, or a concrete mismatch. |
| Strongest sentence we may publish if this passes | At `2c4a460`, the eight specified Lean files have the reported source-level ledger coverage and the four specified operations have the stated conditional mirror verdicts; no full trajectory equivalence, floating-point equivalence or scientific validity was established. |

**Written:** 2026-12-05T02:20:59Z GMT (`date -u`). **Subject:** main `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; verified `origin/main` at this revision before committing. This is a supporting audit, not an answer to the larger question.

## Prediction and evidence already seen

The Lead supplied expected per-file sizes **27, 3, 9, 7, 9, 8, 7, 9** (total **79** at `2c4a460`), and reported no supporting-artifact paths or file-name mentions for these modules; these size and file-coverage expectations are **NOT BLIND (direction evidence seen before commit)**. The module names and engine line summaries were also supplied, so mirror predictions below are **NOT BLIND**. I have not independently inspected the Wave 3 files or the ledger before this commit. Wave 2 already exposed GateMap's `pre`, `prop`, and edge-vector representation and the gate/scale bridge; M1 is additionally informed by that prior reading.

Predicted coverage at `2c4a460`, assuming the Lead's anticipated **79** theorems/lemmas (these are not verified counts):

| Rule | SUPPORT | CAVEAT ONLY / hit | NONE / no hit | Prediction qualification |
|---|---:|---:|---:|---|
| File-level path/basename or module mentions | 0 | 0 | 79 | Informed by the Lead's direction. |
| Literal declaration-name matching | 0 | 0 | 79 | Lower confidence: bare-name collisions in unrelated rows may change this. |
| Described-by-prose | 0 | 0 | 79 | Lower confidence: descriptions may be indirect or ambiguous. |

I will search all 13 fields and all rows of `registry/claims.csv` at `2c4a460`, report each rule separately and adjudicate unrelated same-name hits as collisions rather than coverage. Every absence is scoped to the terms searched.

Predicted bridge verdicts at `2c4a460`:

| Question | Prediction | Qualification |
|---|---|---|
| M1 B-proposal | **MIRRORS conditionally** | A faithful symmetric zero-diagonal edge-to-matrix correspondence is needed; symmetrisation is not automatic for arbitrary inputs. |
| M2 EMA | **MIRRORS conditionally** | I expect a mathematical recurrence matching the engine under stated coefficient and representation assumptions; exact real/complex versus float64 can differ. |
| M3 history/delay | **MIRRORS conditionally** | I expect a functional buffer model for the intended indexing, but aliasing and floating point may differ. |
| M4 wrap | **MIRRORS conditionally** | I expect real arithmetic modulo a full turn, not bitwise float64 equivalence. |

Red-team checks: reverse clip/symmetrise order, alter alpha, change delay buffer size by one, and replace modulo convention; determine whether the Lean statements would still permit these variants. Predictions are not independent of the Lead's prompt.

## Boundaries

No engine execution or edit, no Lean build or axiom check, no deposited script execution, no registry edit. Anything not run will be labelled **NOT RUN**; unexplained observations will be **UNEXPLAINED**. Proposal text is not a registry change. Stop after Parts A and B; no PR.
