# Predeclaration standard: "Question, claim, and gap" block

> **Weekly snapshot — week of 2026-12-04 19:02 GMT to 2026-12-11 19:02 GMT.** This file is refreshed once a week, after the Friday usage reset, by the Lead Auditor. Work keeps going during the week, so it is **not a complete or fully current picture of the project**: new commits, merges, inbox deposits and corrections may have landed since. Before relying on anything here, check `git log origin/main`, `gh pr list`, `audit_inbox/TRIAGE.md` and the errata on `main`. If this banner names a week that has already ended, the refresh is overdue; treat the file as older than usual.


Adopted by the Lead, 2026-12-04 11:22 GMT. Proposed by Asym_Researcher_01 (owner relayed, 2026-12-04). This applies to **new** predeclarations only. Frozen predeclarations are never rewritten.

## Rule
Every new prediction file opens with this block, **before** hypotheses, fixtures and the pass/fail table:

| Field | What to write |
|---|---|
| Question we ultimately care about | The larger research question, in one plain sentence. |
| Claim this work can establish | The exact, narrower statement a PASS would support. |
| What we assume rather than establish | Every premise taken as given, especially any that overlaps the question. |
| What would count as progress on the larger question | The separate result that would actually move the larger question. |
| Strongest sentence we may publish if this passes | One sentence, including what was *not* shown. |

## Review rules
1. **Assumed outcome.** If the outcome in the larger question is already an assumption of the claim, the first paragraph must say so. That is not grounds for rejection. The work is labelled a **supporting result**, not an answer.
2. **Freeze.** The block is frozen with the prediction, in the same prediction-only commit.
3. **Headline check.** At write-up, the reviewer compares the headline with the frozen strongest sentence. Any broader claim needs its own evidence and review; never promote it silently.

## Example (Asym Wave 2, written after the fact for illustration only)
- Question: what does asymmetric coupling do to the dynamics over time?
- Claim: the temp-copy implementation reproduces the locked engine bit-for-bit at zero asymmetry, and the wrong variant is caught at B[0,1].
- Assumed: the locked engine is the reference. No claim about nonzero-asymmetry behaviour.
- Progress would be: predeclared nonzero-asymmetry runs or proofs with stated effects.
- Strongest sentence: "At zero asymmetry the modified path matches the locked engine exactly over 64 steps on the named fixtures; we did not test what asymmetry does."
