# AIEFS_ComposedStep — work in progress, NOT READY FOR INTAKE

Local follow-up draft. DIRECTION-20 reports the earlier A3 deposit at `audit_inbox/Arena_Researcher_06020041/2026-11-29_AIEFS_ComposedStep/`, commit `0ef1442`; that deposit has had a first-pass read but no auditor build or script execution. This follow-up is not deposited. A1 remains work in progress, not submitted.

Base main: `4325e45856ba4b54a60c267d0c994717d265c678`.
Locked engine: `aief_experiment_engine_v1.py`, SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`. Read engine coherence update lines 725–748, gate line 812, phase/history lines 831–843; no modified engine was run.

## A3: partial checked result

The current exact-real Fin 3 source imports the existing gate and `pE`. The final offline build (`A3_attempt3.log.txt`, `unshare -rn lake build AIEFGateCore.A3ReachableGate`, Lean 4.33.1) passed 2,032 jobs. It proves both selected states nonnegative, symmetric, zero diagonal and within the row cap; the R conditions and a positive drive entry; that both gates are on; the positive input l1 distance; and the output l1 distance exceeds 6/5 times the input distance. Printed axioms are propext, Classical.choice, and Quot.sound. Six line-length linter warnings remain. The first two offline attempts failed; their logs are retained. Log paths are sanitized.

This is NOT a proof of trajectory reachability, a Python refinement, or floating-point behavior. The separate hand-coded Fraction exploration estimates the ratio as 2001507721110453605000000/1018376330640016039539041 (about 1.965391), but it is not linked to Lean `stepM` and is not an A1 oracle.

## A3 feasible step images and dropped-hypothesis controls

`A3StepImage.lean` defines explicit rational predecessors for both witness states. Lean proves each predecessor symmetric, nonnegative, zero-diagonal and within the row cap; the gate is off at both predecessors; and each is mapped by `stepM pE D` exactly to its respective witness state. The drive is the same admissible R-derived D used for the stretch witness. The offline build `A3_image_attempt2.log.txt` passed 2,033 jobs with standard axioms; the failed first attempt is retained. This proves one-step membership in the image of `stepM` from a feasible matrix predecessor, **not** reachability from engine initialization or realization of D by the coherence EMA.

`A3DroppedHypotheses.lean` proves that feasibility without a nonpositive-drive condition does not imply gate off, that zero drive turns the witness gate off, and that on the concrete witness the actual 0–1 output differs from row-0-only scaling. Its offline build `A3_dropped_attempt1.log.txt` passed 2,034 jobs with standard axioms. This last theorem supplies a concrete exact-real distinction in addition to the separate interface mutation test below. The inherited witness/control linter warnings remain.

## A3 gate-off control: checked in this cycle

`A3GateOffControl.lean` builds offline against the same base (`A3_control_attempt3.log.txt`, 2,032 jobs; one flexible-tactic linter warning). The preceding two failed attempts are retained with sanitized paths. For the fixed `pE`, nonnegative symmetric B with row sums at most the cap and entrywise D≤0 implies the gate is off. For any common symmetric D and symmetric B and C, if both gates are off, every entry has Lipschitz bound `|1−γdt|·|Bᵢⱼ−Cᵢⱼ|`; clipping is included. The displayed theorems use only propext, Classical.choice and Quot.sound. The fixed pE has γdt<1. This does not assert a signed-rho result for γdt>1.

## A3 mutation cycle — partial, not the full suite

The frozen engine was not edited or run. Mutants are isolated Lean source copies, compiled sequentially offline with `run_A3_mutants.sh`; outputs and complete source copies are in `mutants/`. The original full witness source had previously passed offline in `A3_attempt3.log.txt`.

| ID | Target and exact change | Result |
|---|---|---|
| M02 | `witness_feasible`: B edge 0–1 changed symmetrically from 137/220 to 7/10, creating over-cap rows | **Killed**, exit 1; unsolved `False` for two row cases. |
| M03 | `witness_gate_on`: D replaced by zero everywhere | **Killed**, exit 1; unsolved `False` for both gate assertions. |
| M04 | `witness_stretch`: 6/5 replaced by 2 | **Killed**, exit 1; unsolved `False` in the stretch target. |

M04 is **post-hoc**, not a clean pre-results declaration: its cutoff was selected and committed as `5e388726a67d2c430c8d0fbe65ba31de1ecd25c9` before its run, after the original baseline and exploratory ratio were known. The chained `predeclared_with_cutoff.bundle` contains the original reconstructed predeclaration commit and the new addendum. This local sequence has no independent timestamp. A failure is classified as a kill only after checking the recorded target diagnostic; it is not evidence for any unrun mutant. No survivors have yet been tested.

## A3 statement pins and interface mutants

A separately compiled `A3StatementPins.lean` pins the 6/5 headline and the min-endpoint edge expression, and checks that the expression agrees with `stepM` whenever its gate is on. `A3PinSurface.lean` is a small candidate interface, not a replacement engine. Baseline compilation passed offline (`A3_pins_baseline.log.txt`, 2,034 jobs; standard axioms). The direct formula pin is a definitional interface check, not a substantive dynamical theorem.

`run_A3_statement_mutants.sh` separately compiles each mutated producer successfully before compiling the unchanged consumer. All three consumers failed at the intended pins:

| ID | Surface mutation | Producer / consumer | Diagnostic |
|---|---|---|---|
| M01 | min endpoint factor → row-i-only factor | 0 / 1 | edge formula pin and link to `stepM` fail. |
| M11 per-edge | min endpoint factor → product | 0 / 1 | edge formula pin and link to `stepM` fail. |
| M11 headline | exported headline weakened from 6/5 to 1 | 0 / 1 | headline pin type mismatch. |

Thus M01 and M11 are classified **killed as interface mutations**. These checks detect statement/definition drift; they do not constitute an independently computed numeric counterexample, and the mutable surface is local, not the locked engine. The headline mutation changes the exported alias, not the underlying `witness_stretch` theorem. Logs may print `sorryAx` for failed mutant declarations: these are failed elaborations, not accepted proofs. After testing, the original producer was restored and its targets built/replayed successfully (`A3_pins_restored.log.txt`). No tracked main file changed, and the locked engine hash was rechecked. No survivor prediction was run.

## A1: partial exact-real composed step, NOT READY FOR INTAKE

`A1ComposedStep.lean` defines a state carrying theta, a `d+1` history, complex coherence and B, and an engine-ordered update: PhaseCoherence EMA, reported coherence drive, `stepM`, phase coupling using post-update B and oldest history, wrap, then queue append. It is not an arbitrary-feedback `TrajectorySafety.feedbackStep`. The separately built `A1InputQueue.lean` proves that the synthetic one-increment call to the existing PhaseCoherence function is exactly the current-minus-oldest phasor including the pairwise frequency-delay offset, despite internal wrap; it also proves all-time queue indexing from constant prehistory.

Under the stated initial and alpha hypotheses, Lean proves all-time B structural/capacity `Good`, phase range `[0,2π)`, coherence unit-disk and reported bounds, and drive bounds `−3/100 ≤ D ≤ 1/25`. The B projection identity in the source is definitional (`rfl`) and is **not** counted as a substantive proof. The all-time B, phase, coherence and drive theorems and the input/queue bridge report only standard axioms. Offline builds passed: `A1_attempt1.log.txt` 2,226 jobs and `A1_inputqueue_attempt1.log.txt` 2,227 jobs; the latter has unused-section-variable warnings. Dependency build is in `A1_deps_build.log.txt`. These are exact-real results, not a Python/NumPy or floating-point refinement.

Still missing: an engine-shaped initial-state package and explicit order pins, an all-time equivalence of independently evolved lifted and wrapped trajectories, an A1 `false_*` control, and the A1 mutation and statement-pin suite. The one-step probe is manually cross-checked as described below; no formal executable Python equivalence is claimed. Of 14 predeclared mutation IDs, only M01–M04 and M11 have been exercised; M05–M10, M12, S01 and S02 remain unrun. The prediction file was locally committed as `6e5188c226ac9e645f8795e6f3f5754957348a61` before proof runs; its reconstructed bundle demonstrates content identity, not independent timing. The earlier A3 deposit is reported at `0ef1442`; this local follow-up has not been deposited.

## A1 wrap/lift one-step invariance

`A1WrapInvariance.lean` proves that independently wrapping each current and history phase preserves the relevant phasor and sine differences. For the composed step it proves unchanged updated coherence, reported R, B and post-gate coupling, as well as equality of the next wrapped phase. It also proves each wrapped real differs from its lift by an integer multiple of `2π`. These are exact-real one-step statements for arbitrary input states; they are not a separately proved all-time equivalence between two evolved systems and say nothing about floating-point wrap error. Offline build `A1_wrap_attempt4.log.txt` passed 2,228 jobs with standard axioms; failed attempts 1 and 3 and the earlier intermediate success are retained. Two local unused-instance warnings and inherited warnings remain.

## A1 exact-Fraction probe: exact-real values cross-checked

`A1_fraction_oracle.py` hand-transcribes a Fin 3, delay-one probe with unequal phase/history inputs, alpha 1/2, omega (0,0,1), tau π and symmetric feasible B. It uses `fractions.Fraction` and quarter-turn complex values, representing output phase as a rational multiple of π/2 plus a rational residual; no floating point or modified engine is run. The JSON output is repeatable (`A1_oracle_recheck.log.txt`). The first exploratory oracle run hit an assertion because a newest-delay variant can wrap a negative phase; the script was corrected to represent that wrap and rerun. The unmodified baseline requires no wrap in this probe.

The independently built `A1ExactProbe.lean` uses the same specified state and proves the gate is off and the complete next-weight matrix is exactly the Fraction oracle's matrix, with standard axioms (`A1_probe_attempt3.log.txt`, 2,228 jobs). Its first two Lean attempts failed and are retained; inherited and one local linter warnings remain. Lean also proves all updated coherence magnitudes are 1/2 and the corresponding drive values. The subsequent `A1ProbeState.lean` and `A1ProbeCoherence.lean` offline builds prove the full next phase, both history slots, and all nine complex EMA entries. Their exact values manually agree with the Fraction JSON: `A1_probe_state_attempt4.log.txt` passed 2,230 jobs, and `A1_probe_coherence_attempt3.log.txt` passed 2,231 jobs, both with standard axioms. Earlier failed attempts are retained; inherited warnings and one unnecessary-sequence linter warning remain. Reported R follows from the checked coherence magnitudes and its definition. This is a manual cross-check of exact mathematical values, not a formal verification of the Python script or an engine refinement. The example queue is internally consistent at read time; reachability of that probe state from engine initialization is not claimed. The oracle's hand-transcribed comparisons detect changes in its own pre-gate, newest-delay, missing-offset and old-R variants; these are **not** Lean mutation kills and do not prove correspondence to the locked Python engine.

## UNVERIFIED / OPEN

Reachability of the predecessors from engine initialization and realization of the prescribed drive by the coherence EMA; correspondence of mathematical steps or exploratory Fraction script with the locked Python engine; floating-point wrap; heterogeneous-frequency closed loop; off-synchronous orbits; adaptive linearisation/full Jacobian; sharp H13 Halanay rate. Signed rho for gamma times dt greater than one is excluded, not refuted. A2 clique multiplier and limit remain deferred. No claims are promoted by this draft; independent review remains necessary.
