# AIEFS_A1Mutation — consolidated follow-up, UNVERIFIED

This one local candidate folder supersedes the six cumulative folders deposited by the owner in results commit `784caa6`; it does not alter or delete them. The 30 distinct Lean blobs from those six folders are each included once under `supporting/`, plus new Lean pins/witnesses. The earlier A3 deposit is `0ef1442`. The predeclaration is `4653d4a19c85c12596124087f09de2f365f38825`, verified an ancestor of `784caa6`, and was not modified. Per DIRECTION-21, its timing counts; no new declaration was needed. Earlier baseline and hand-coded probe results were known before that predeclaration. This follow-up ZIP itself is local and awaits the owner's deposit; no push was attempted this cycle.

## Base, method and scope

Fresh checkout of main `c210c69d1fce6cde5f7791120ced4f78cc5d5215` (Lean `4.33.1`); dependencies downloaded beforehand; all Lean producer/consumer builds network-isolated with `unshare -rn`. Locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`, checked unchanged, not run or modified. Main tracked diff was empty.

`harness/mutate.py` takes the **deposited** `supporting/A1ComposedStep.lean`, extracts its original definitions from imports through `engineStep`/`evolve`, drops only the original proof section so the candidate producer can build separately, and applies exactly one of the documented replacements. The unchanged `engineStep` definition calls those mutated definitions. `diffs/*.diff.txt` record the precise single edit versus the definitions-only baseline. This is a disposable copy of our composed Lean definition, **not** the locked Python engine or a modification of main. Each producer was built successfully before its unchanged separately compiled consumer; baseline and restored full-source consumer builds both passed. No `sorry`, extra axiom, or `native_decide` was added to a successful producer/proof. Logs of failed consumer elaboration can mention `sorryAx`; these are failures, not accepted proofs.

The initial consumer failures below are **build-level kills**, not, by themselves, independent demonstrations that each proposition is false: some failures are tactic-sensitive (`change`, `unfold`, or `simp`). In particular, the original M07 exact phase probe does not cross the wrap boundary, so its proof-script failure alone is not a semantic counterexample. The targeted range statement and local crossing case are stronger evidence. Previous independent exact local probe theorems are supporting evidence, not a proof that Lean or Python code is formally refined by the other.

## Mutation status

| ID | Predicted | Observed | Method / timing and limitations |
|---|---|---|---|
| M01 | killed | killed interface pin | Prior A3 interface build in `0ef1442`; not rerun on c210c69. Prior results known before 4653d4a. |
| M02 | killed | killed | Prior A3 over-cap witness obligation in `0ef1442`; not rerun on c210c69. Prior results known. |
| M03 | killed | killed | Prior A3 zero-drive gate-on obligation in `0ef1442`; not rerun on c210c69. Prior results known. |
| M04 | killed | killed, **post-hoc** | Cutoff 2 was chosen after baseline and exploratory ratio; not a clean pre-results prediction. Prior A3 log in `0ef1442`; not rerun. |
| M05 | killed | consumer build fails | Copied composed definition reads pre-update B. Producer 0; unchanged `A1ProbeState` 1 at `change` in phase-lift proof. Independent local exact phase distinction in deposited `784caa6`. |
| M06 | killed | consumer build fails | Copied composed definition uses old C for drive. Producer 0; unchanged `A1ExactProbe` 1 at drive proof `simp`. Independent local exact weight/state distinction in `784caa6`. |
| M07 | killed | **range pin killed** | No-wrap copied producer 0; unchanged `A1RangeStatementPin` baseline 0, mutant 1 at type mismatch. The original phase probe also fails its proof script, but that non-crossing probe alone is not a semantic kill. Independent local Fin 3 crossing case in `784caa6` has feasible B, unit coherence and consistent history; engine-init reachability is unproved. |
| M08 | killed | consumer build fails | Copied `oldest` reads newest in both coherence and phase. Producer 0; unchanged `A1ProbeState` 1 at oldest-history `rfl`. Local full-step coherence/phase differences in `784caa6`. |
| M09 | killed | coherence pin build fails; **SURVIVES at reported-R level on the fixed probe** | Copied coherence input omits frequency offset. Producer 0; unchanged `A1InputQueue` 1 at coherence-convention `change`. Separately built `A1M09ReportedSurvivor` proves equality of every R entry on the previously used zero-C Fin 3 probe. This does not prove survivor status generally or over a trajectory; complex coherence differs in deposited local probe. Probe values were already known before these actual-producer tests, not selected blindly now. |
| M10 | killed | **bound refuted for an explicit arbitrary-feedback family** | One copied-drive edit substitutes `F(i,j)=c.omega i` for reported R **inside the unchanged affine drive** `(η+μ)F−μ`; this is a row-constant subfamily of arbitrary feedback functions, without adding Config fields. Mutant producer 0; unchanged `A1ExactProbe` build fails at `unfold sourceDrive`. Separately compiled `A1M10FeedbackWitness` proves for `omega≡2` that drive is `11/100`, violating `≤1/25`, with standard axioms. This is a concrete family, not a claim that arbitrary matrix feedback was exhaustively tested. |
| M11 | killed | killed interface pins | Prior A3 product-factor and weakened-headline surface consumers failed in `0ef1442`; not rerun on c210c69. Prior results known. |
| M12 | killed | consumer build fails | Copied drive uses `ηR−μ`. Producer 0; unchanged `A1ExactProbe` 1 at `unfold sourceDrive`. Independent local exact weight/state distinction in `784caa6`. |
| S01 | survive | survives **restricted composed-definition control** | Baseline and diagonal `+1` copied producers and unchanged `A1SurvivorPins` consumer all built offline. The statement assumes `oldest i = theta i` for all i; delayed self sine may otherwise be nonzero. This is a restricted phase-lift identity, not trajectory equivalence. |
| S02 | survive | survives **composed-definition control** | Baseline and transposed phase-coupling copied producers and unchanged `A1TransposePin` consumer all built offline. The proof uses symmetry of `stepM` output, so the post-update weights used here are symmetric even without an input symmetry assumption. This is a phase-lift identity, not a Python refinement. |

All seven A1 producer builds and their unchanged consumer failures are in `logs/`; six original runs are in `harness_run.log.txt` and the corrected affine M10 run is in `m10_affine_run.log.txt`. An initial direct-output M10 mutation (rather than feedback substituted into the affine drive) was a non-equivalent exploratory edit; its logs/diffs are explicitly named `superseded` and are not counted as the predeclared M10 test. The M10 lines in the original `harness_run.log.txt` and `targeted_run.log.txt` refer to that superseded edit. The baseline passed 2,231 jobs on c210c69, and was restored and rebuilt. M07 range and M10 witness runs are in `targeted_run.log.txt`; M09 R survivor is in `m09_r_run.log.txt`. The corrected affine M10 and M09 successful witnesses and baseline range pin print only standard axioms. M09 R probe uses the same phase/history/frequency/zero-C values as the previously deposited probe, with B zero because R here does not depend on B. No changed R is claimed.

The new survivor run on a fresh c210c69 checkout built baseline producer and both unchanged consumers, then S01 producer/consumer and S02 producer/consumer, then restored the producer: all exit codes 0. `logs/survivor_*` and `diffs/survivor_*` record the run. The first consumer attempts failed due to a missing congruence tactic, not a mathematical counterexample; those failed diagnostics are retained as `*_attempt1.log.txt`. The successful consumers print only standard axioms. The proof scripts were corrected before the successful baseline and mutant tests, and are identical between each pair; this is not a blind test because the earlier local identities and probe results were already known. The survivor harness prints individual exit codes but does not enforce them in its own exit status; inspect each log and code.

## Reproduction

After human review, in a disposable checkout at `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, supply the pinned Lean 4.33.1/mathlib dependencies and run from any directory:

```
./harness/run_real_mutations.sh /path/to/checkout/lean/AIEFGateCore
./harness/run_targeted.sh /path/to/checkout/lean/AIEFGateCore
./harness/run_m10_affine.sh /path/to/checkout/lean/AIEFGateCore
./harness/run_m09_r.sh /path/to/checkout/lean/AIEFGateCore
./harness/run_survivors.sh /path/to/checkout/lean/AIEFGateCore
```

These scripts temporarily replace only an **untracked local copy** of `A1ComposedStep.lean` in the disposable checkout and restore the deposited source afterwards; they do not edit main or the locked engine. The audit policy does not require or invite auditors to execute deposited scripts; the exact diffs and logs support review. `supporting/` contains intentionally failing consumer files and mutually incompatible snapshots: do not build all of them together. Baseline and expected-mutant-success Lean modules must be selected as described in the scripts.

## UNVERIFIED / OPEN

A1 remains WIP, not submitted for intake. Build-level failures are not a substitute for all desired independent semantic pins, and the S01/S02 survivor claims are limited to the stated composed-definition phase-lift controls. The M10 edit is a specific arbitrary-feedback subfamily; a general two-index feedback interface remains untested. The M09 result is a survivor at one previously known R-level probe, not a universal equivalence. Engine-shaped initialization, all-time lift/wrap equivalence, the full mutation/statement-pin acceptance suite, A3 trajectory reachability from engine initialization and EMA realization of D, Python/NumPy and floating-point correspondence, heterogeneous ω and all other DIRECTION-19 exclusions remain open. No acceptance or promotion is claimed; independent sandboxed audit remains pending.
