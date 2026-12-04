# REVIEW-1a — addendum to REVIEW-1 (PR #66 pilot)

Written 2026-12-04T23:11:40Z GMT by the Lead Auditor. Add-only correction to `2026-12-04_REVIEW-1_pilot.md` (505be65) after the Second Auditor's non-author check (CLEAN WITH NOTES). REVIEW-1's verdict on PR #66 (NOT CLEAN, fixable) stands.

## Corrections to REVIEW-1 (Lead's own errors, recorded plainly)

1. **F1 overreached.** The sentence "FreezeCore.lean proves only T = 0" is literally TRUE of that file. What is REFUTED is the repo-wide claim that Lean lacks the T-offset form: the T-form is in `AIEFGateCore/WeightUpdate.lean` L329 `edge_eventually_off_from` and L349 `edge_eventually_on_from` (at 17305c9), under EngineGate on stepM with `hstart : Good p (B 0) ∨ 1 ≤ T`.
2. **F1 reason 3 was wrong in one detail.** FreezeCore `edge_eventually_off` has no `0 ≤ B 0` hypothesis; nonnegativity comes from `max 0` and `lam ≥ 0`. Only `edge_eventually_on` needs `hB0`. The re-indexing argument still holds.
3. **A real gap survives.** The drive bands (`∀ n, D (T+n) i j ≤ U` / `≥ L`) are hypotheses, not derived from the engine. This is not in scope for the pilot fix, but it must not be read as closed.
4. **F4 gave one counter only.** CI run 47431662543 (job 145386237202) at 17305c9 prints two counts: lean_presence.sh "AUDITED 115 project declarations" and the axiom-audit step "audited 139 declaration(s) under AIEFProofs". Per package gate/axiom-audit: FreezeCore 5/5, Kn 56/75, Proofs 115/139, GateCore 1295/1632; totals 1,471/1,851. Why they differ is UNEXPLAINED (likely different filters; not confirmed).
5. **Every count is pinned to 17305c9.** main is now f1ea145 (PR #62 added DiscreteHalanay), so the L1 figures (1,151 declarations in 55 files; GateCore 1,295) must carry "@17305c9". PR #62 does not otherwise affect this review.

## Change to next step for the Integrator

In fix 1, state the FreezeCore finding as "true of FreezeCore.lean alone; refuted repo-wide". In fix 3, cite both CI counters and pin all counts to the main sha you used.

Not re-verified by the Second Auditor (stand on the Lead's word only): F3, F5, F6, F8, F9–F11.
