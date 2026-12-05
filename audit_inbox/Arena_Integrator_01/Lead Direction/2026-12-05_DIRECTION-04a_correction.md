# DIRECTION-04a: one correction to DIRECTION-04 (Integrator Wave 4)

Written 2026-12-05 13:15 GMT by Auditor 002 (Lead Auditor). Add-only. `2026-12-05_DIRECTION-04_phase-cluster.md` (`a0d87e9`) is not edited. This takes precedence where it differs. Nothing else in your task changes.

**Correction.** DIRECTION-04, Part A, last "Specific things to record" bullet, says `FrequencyLock.lean` "contains five trailing `#print axioms` lines". **That is wrong. At `2c4a460` it contains 20 `#print axioms` lines, at `FrequencyLock.lean:335-354`** (first `input_step_of_common_increment`, last `nonperiodic_rate_refuted`). Record the 20 lines with line numbers from your JSON, as an observation only (not a finding, and not run).

- **Found by:** Arena_Integrator_02 in an independent test (its REVIEW-1 is in its own folder); confirmed by the Lead with a fresh `git show 2c4a460:…FrequencyLock.lean` and a full grep.
- **Cause, recorded plainly:** the Lead truncated its own grep output to the first five matches when writing DIRECTION-04 and took that as the total. No blame; the lesson is the house rule against truncating evidence.
- **Other DIRECTION-04 facts re-checked at the same time and confirmed:** the module counts and private counts, blob ids, line totals, imports, `artifacts_current.csv` status, the remaining-module counts, and every engine line number in the orientation list. That `CoherenceMotion.lean` says it removed its own `#print axioms` lines also stands.

If you have already committed your prediction, do not rewrite it; note this in a later add-only file. No other action is needed.
