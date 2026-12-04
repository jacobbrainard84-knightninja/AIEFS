# DIRECTION-20: follow-up mutation predeclaration — DRAFT, NOT DEPOSITED

Base main: `4325e45856ba4b54a60c267d0c994717d265c678`. This is a proposed prediction-only inbox commit, not a results commit. It must be reviewed and placed in a **new** inbox folder in its own commit, pushed with owner permission, before the new mutation tests below are run. The results must go in a later commit. Local creation does not establish inbox timing. Today’s UTC date, 2026-11-29, already names the deposited folder; do not overwrite it. Wait until `date -u +%F` supplies a new date for a distinct dated folder.

## Prior knowledge and exclusions

DIRECTION-20 reports the earlier A3 deposit at `0ef1442`. M01, M02, M03, M04 and the two M11 interface variants have already been tested; their results are known. They cannot be represented as fresh blinded predictions. M04’s cutoff 2 is post-hoc: the baseline and exploratory ratio were known before the cutoff was selected. Do not count M04 as a clean pre-results declaration. Existing A1 probe and hand-coded Fraction variants, baseline Lean theorems, and one-step wrap-invariance results are also already known. Those hand-coded comparisons are not Lean mutation kills. The following are predictions for **as-yet-unrun formal mutation tests**, made with that prior knowledge; no claim of blindness to baseline or exploratory information is made.

## Predicted killed — previously unrun tests

Use isolated Lean candidate/interface copies and unchanged separately built consumers wherever applicable. Never alter or run a modified locked engine. A kill requires a compiled mutated producer where relevant and a failure at the identified unchanged semantic assertion, not an unrelated syntax/import failure. Report invalid or inconclusive tests separately, and preserve all outcomes.

| ID | Proposed mutation | Intended unchanged observation | Prediction |
|---|---|---|---|
| M05 | Read pre-update B rather than post-gate B in phase coupling. | Independently compiled post-gate phase-order pin and exact probe values. | Killed |
| M06 | Use stale pre-update coherence/R for the B drive instead of updated coherence/R. | Independently compiled updated-R order pin and probe weights. | Killed |
| M07 | Remove phase wrapping. | Unconditional next-phase range assertion with a concrete crossing case. | Killed |
| M08 | Use newest rather than oldest history slot. | Delay-index pin plus a probe with distinct queue endpoints. | Killed |
| M09 | Omit the pairwise frequency-delay offset in the coherence phasor. | Offset pin plus unequal-frequency exact probe coherence values. | Killed |
| M10 | Substitute arbitrary feedback for bounded reported coherence while retaining universal drive upper bound. | Concrete dropped-hypothesis control / unchanged drive upper-bound assertion. | Killed |
| M12 | Replace `(η+μ)R−μ` with `ηR−μ`. | Independent formula pin and exact probe drive/weights. | Killed |

These seven are A1 formal tests, not an assertion that A1 is ready for intake. Some targets and pins still need to be constructed; if a target cannot be meaningfully implemented, mark it unrun or inconclusive rather than reporting a kill. M06 fixes the previously ambiguous description of wrong R as stale pre-update coherence; document this refinement in results. Because A1 baseline and hand-coded variant results are already known, this is forward timing for the formal tests only, not a pre-baseline declaration.

## Predicted survivors

| ID | Proposed mutation and restricted target | Prediction |
|---|---|---|
| S01 | Change only diagonal phase-coupling weights and restrict the target to states with `oldest s i = s.theta i` for every i, so each delayed self sine is zero. This restriction is necessary: a delayed self term need not vanish in general. | Survives |
| S02 | Replace weights by transpose at the phase-coupling use site, restricting the target to symmetric weights. | Survives |

A survivor must compile and prove its unchanged restricted target without `sorry`, extra axioms or `native_decide`. Do not infer a general equivalence beyond the stated target. If a mutant does not meet the construction or target rules, report it invalid/inconclusive.

## Reporting and scope

Report all listed outcomes, including unexpected survivors/kills, invalid tests and unrun cases, with exact changes, build commands, diagnostics, and standard-axiom checks. Count distinct mutants, not multiple failing goals, and distinguish prior known outcomes and interface pins from newly run semantic tests. No acceptance is presumed. A3 trajectory reachability from engine initialization, coherence realization of D, Python refinement and floating-point correspondence remain open. A1 requires an engine-shaped initial state, block-order pins, all-time lifted/wrapped equivalence, false controls and the complete mutation/statement-pin suite before submission. A2 and other DIRECTION-19 exclusions remain deferred.
