# AIEFS_Direction23Plus — A1 value witnesses and A3 reruns, UNVERIFIED

## Change log

- 2026-12-01 GMT: Added the copied-producer M07 crossing witness, its wrong-variant controls, and updated the M07 status/reproduction text. This fresh prepared folder supersedes the earlier locally prepared `2026-12-01_052346_AIEFS_Direction23` package; it does not edit any deposited artifact.

This is one add-only follow-up to `2026-11-29_232825_AIEFS_A1Mutation/`, **not a replacement** of its M05/M06/M07/M10-affine/M09/S01/S02 results. DIRECTION-23 reports the Lead independently rebuilt those tests in a network-isolated sandbox on `c210c69` (TRIAGE `a4b3f38`); DIRECTION-22.D / DIRECTION-21.F is closed. The Lead rebuild did not include the new work below. Intake remains NOT ACCEPTED; A1 remains WIP. No earlier folder or predeclaration was edited. The old targeted M10 pairing is still **UNEXPLAINED** and is not evidence for either edit; use the independently rebuilt affine path.

## A. M08 — new composed-definition value witness

The predeclared single edit changes `oldest` from slot `0` to slot `d`. On the existing Fin 3 probe, `history_slots_differ` proves the slot-0 and slot-1 values differ at index 0. Against the baseline producer, Lean proves `(engineStep cfg state).coherence 0 1 = (1/2 : ℂ)`. Against the copied M08 producer, Lean proves `(engineStep cfg state).coherence 0 1 = -Complex.I/2` and unequal to `1/2`. Separate compilations establish the two values; both versions are not imported simultaneously. Fixture equality to the previously used probe is proved by `rfl`. The same probe and these exact complex values were already established for a separately constructed local newest-delay step in results `784caa6` (`A1NewestDelayProbe.lean`). The chosen output was therefore **not blind** and did not require a new pre-results prediction; this work binds it to the copied mutated producer.

`M08/m08_run.log.txt`: baseline producer/witness 0/0, wrong-mutant witness on baseline 1, mutant producer/witness 0/0, wrong-baseline witness on mutant 1, restored baseline witness 0. The wrong-baseline build fails upstream at `A1ProbeState`; the wrong-mutant build fails at `change`. Those controls are tactic-sensitive, not the proof of the value distinction. Successful witness axiom prints are standard `[propext, Classical.choice, Quot.sound]`. This zero-C probe may still have equal reported-R norms; the exhibited kill is at **complex coherence** level, not an R difference. Identical history slots would make this particular oldest/newest edit inactive for that state.

## Additional M07 crossing witness

A new author-run value-level check strengthens, but does not replace, the Lead-confirmed M07 statement pin. On a known Fin 3 crossing fixture, the baseline copied `engineStep` proves `theta 0 < 2π`, while the no-wrap copied producer proves `theta 0 = 2π + 1/200` and hence not `< 2π`. The proofs were compiled separately; the displayed value and range establish a difference without simultaneously importing both producers. The fixture has phases in range, zero good weights, unit-bounded coherence and all history slots equal to the current phase; these conditions are checked in the fixture. This is not a proof that the fixture is reachable from engine initialization. The original local no-wrap variant and its exact crossing value were already known from `784caa6`; this was not a blind selection.

`M07/m07_run.log.txt`: baseline producer/witness 0/0, mutant-value witness on baseline 1, mutant producer/witness 0/0, baseline-range witness on mutant 1, restored baseline witness 0. Both wrong-variant failures are `change` tactic failures; the successful range and exact-value theorems are the semantic evidence. All successful witness and fixture checks print only standard axioms. An initial run was invalid because `rowS` was not in scope in the fixture, so its consumer failures are not controls or kills; full attempt-1 logs are retained separately. The missing namespace was opened before the complete successful rerun. The M07 diff is byte-identical to the prior predeclared composed-definition mutation diff.

## B. M12 — new composed-definition value witness

The predeclared single edit changes affine drive `(η+μ)R−μ` to `ηR−μ`. On the previously used same Fin 3 probe, separate successful producer builds prove baseline `(engineStep cfg state).weights 0 1 = 20001/80000` and M12 `= 19989/80000`; the mutant witness also proves inequality to the baseline value. The local M12 comparison and exact values were already known from `784caa6` and the M12 follow-up prepared before DIRECTION-23, so the choice is **not blind**. The fixture is proved identical to `A1ExactProbe`. `M12/` includes those freshly prepared M12 proofs and logs, not a recopy of any of the four 88ae556 folders. The general local identity `drive difference = (3/100)·R` was shown previously, but is not re-proved as a generic theorem on both copied producers here; the actual composed-step **weight** witness suffices for this test.

`M12/m12_run.log.txt`: baseline producer/witness 0/0, wrong-mutant on baseline 1, mutant producer/witness 0/0, wrong-baseline on mutant 1, restored baseline witness 0. Both wrong-variant failures occur at tactic unfolding, with the baseline wrong control failing in upstream `A1ExactProbe`; their failure alone is not a semantic refutation. Successful value witnesses print standard axioms. A first mutant proof attempt failed because an `if` branch was not split; the failed diagnostic and status summary are retained, not counted as a proof.

## C. A3 and interface reruns on c210c69

These are A3 witness/statement-pin tests, **not A1 composed-definition mutants**. Original test definitions and target proof scripts are in `A3/`; M02/M03/M04 monolithic sources were split at the target theorem to compile a producer before a separate consumer. M04's predicate cutoff 2 is a changed target, not an unchanged baseline proposition; it was chosen **post-hoc**, after baseline and exploratory ratio were known. M01/M11 use the original copied pin-surface producer and unchanged statement consumer. M11's product and headline variants are two tests of **one** ID, not two kills.

| Case | Producer | Consumer | First diagnostic / interpretation |
|---|---:|---:|---|
| Baseline | 0 | 0 | A3 producer and statement pins build; standard axioms printed. |
| M01 row-i-only | 0 | 1 | `pin_edge`: `rfl` failed; statement-interface mismatch. |
| M02 over-cap B | 0 | 1 | `witness_feasible`: reduced to `False` for rows 0 and 1. |
| M03 zero drive | 0 | 1 | `witness_gate_on`: reduced to `False` for both states. |
| M04 stretch 2 | 0 | 1 | `witness_stretch`: reduced to `False`; **post-hoc** cutoff. |
| M11 product | 0 | 1 | `pin_edge`: `rfl` failed; interface mismatch. |
| M11 headline 1 | 0 | 1 | `pin_headline`: type mismatch for required 6/5 headline. |
| Restored baseline | — | 0 | Original A3 statement pins restored and built. |

On the first split, M04 producer failed due to a dangling documentation comment; its consumer then failed for a missing object file. Those **invalid** attempt diagnostics are retained under `*_attempt1.log.txt` and the initial summary `A3/a3_run.log.txt`; they are not counted. After removing the dangling comment and adding an axiom print, `A3/m04_retry_run.log.txt` records producer 0/consumer 1 at the intended false target. Other producer axiom audits are in `A3/axioms_run.log.txt` and `A3/evidence_files/*axioms.log.txt`, with standard axioms or no axioms; successful baseline theorems likewise print standard axioms. Failed elaborations may show `sorryAx`; these are failures, not accepted proofs. A failed tactic or reduced `False` is reported as the observed build result, not a new proof of the negation.

## E. Consolidated mutation status

Predictions for M01–M04/M11 were already informed by earlier A3 outcomes. The predeclaration `4653d4a` predicted the A1 edits M05–M10/M12 and S01/S02, but baseline and exploratory oracle/local results were known; none of these is a claim of blind experimental selection. The table distinguishes the Lead's independent findings from these author-run follow-ups.

| ID | Predicted | Observed | Method | Selection/timing |
|---|---|---|---|---|
| M01 | kill | interface pin fails | A3 on c210c69, copied pin surface; this follow-up | Known earlier; no new probe. |
| M02 | kill | feasibility target fails | A3 on c210c69, over-cap producer; this follow-up | Known earlier; no new probe. |
| M03 | kill | gate-on target fails | A3 on c210c69, zero-drive producer; this follow-up | Known earlier; no new probe. |
| M04 | kill | cutoff-2 target fails | A3 on c210c69; this follow-up | Cutoff 2 **post-hoc**. |
| M05 | kill | different wrapped phase | Composed-definition value witness; Lead confirmed | Known probe and values before later test; not blind. |
| M06 | kill | different weight | Composed-definition value witness; Lead confirmed | Known probe and values; not blind. |
| M07 | kill | range statement pin fails; concrete no-wrap output exceeds 2π while baseline is in range | Statement pin Lead-confirmed; composed-definition crossing witness author-run in this follow-up | Previously known crossing fixture and exact value; no engine-init reachability. |
| M08 | kill | different complex coherence | Composed-definition value witness; this follow-up | Known probe and local exact values; not blind. |
| M09 | kill | survives at reported-R level on one fixed probe; coherence consumer fails | Lead-confirmed restricted R survivor / build-level failure | Known zero-C probe; not a general or trajectory survivor. |
| M10 | kill | affine feedback bound refuted | Composed-definition value witness; Lead confirmed | Specific row-constant family, not general two-index feedback; targeted historical pairing **UNEXPLAINED**. |
| M11 | kill | both interface pin variants fail | A3 statement pins on c210c69; this follow-up | Known earlier; no new probe; count one ID. |
| M12 | kill | different weight | Composed-definition value witness; this follow-up | Known probe/local exact values; not blind. |
| S01 | survive | survives restricted phase-lift target | Composed-definition control; Lead confirmed | Requires oldest=current, prior restriction known. |
| S02 | survive | survives symmetric post-update-weight target | Composed-definition control; Lead confirmed | Structural stepM symmetry, restriction known. |

These author-run results need independent review; no claim that the ≥8 acceptance threshold is met is made, especially where tests are statement pins or target-proof failures. The Lead-confirmed M05/M06/M07/M10 results and M09/S01/S02 survivors retain their earlier scopes.

## Reproduction / UNVERIFIED

All new builds were run with `unshare -rn` on main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1, with dependencies fetched ahead of time; the tracked git diff was empty. The M07 witness was additionally built on a separate fresh checkout of the same main and Lean version, with dependencies restored online beforehand and tracked diff empty. The locked engine copy checked `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was neither edited nor run. Outputs were producer copies in a disposable checkout. Individual logs are in `evidence_files/` rather than `logs/` to avoid the repository ignore rule. On upload, verify the committed file list and top-level `SHA256SUMS` from a fresh checkout.

For a human reviewer with a disposable dependency-prepared checkout, the run transcripts identify commands: `M07/harness/run_m07.sh`, `M08/harness/run_m08.sh`, `M12/harness/run_m12.sh`, `A3/run_a3.sh`, `A3/run_m04_retry.sh`, `A3/run_axioms.sh`, each taking `/path/to/checkout/lean/AIEFGateCore`. These scripts overwrite their own recorded diffs/logs, manipulate untracked files in the checkout, and do not enforce all expected exit statuses in their overall exit code; use copies and inspect individual results. The Lead does not execute deposited scripts. The split source and exact diffs are provided for manual independent sandboxed compilation.

Engine-init reachability, A3 initialization and EMA realization, Python/NumPy and floating-point correspondence, heterogeneous ω, general two-index M10 feedback, M09 beyond the one R probe, the complete statement-pin suite, and other DIRECTION-19 exclusions remain open. This folder is prepared for the owner to upload, not deposited by the assistant.
