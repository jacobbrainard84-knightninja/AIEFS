# AIEFS_OffsetProbe — local work in progress, NOT READY FOR INTAKE

## New M09 exact-real semantic probe

`A1OffsetMutant.lean` defines an isolated local coherence update that sets omega to zero **only in the coherence call**, removing the pairwise frequency-delay offset while leaving the probe state unchanged. The separately compiled `A1OffsetCounterexample.lean` proves that, at ordered pair (0,2), this change gives complex coherence `−1/2` instead of baseline `i/2`. Therefore the candidate differs semantically from the baseline coherence update, not merely by failing an `rfl` pin. The producer does not modify the full engine step or the locked Python engine.

**Important limitation:** Lean also proves that at this particular probe every mutated coherence magnitude remains `1/2`, and the entire reported R matrix is unchanged. Thus this zero-initial-coherence, one-step probe detects M09 in complex coherence but **not through reported R**; no changed weight or phase result is claimed. This does not establish that M09 is undetectable at later steps or other states. Probe-state reachability from engine initialization is unproved.

The offline `unshare -rn lake build AIEFGateCore.A1OffsetCounterexample` passed 2,233 jobs (`offset_attempt2.log.txt`); all printed axioms are standard `propext`, `Classical.choice`, `Quot.sound`. `offset_attempt1.log.txt` records an earlier successful version without the additional reported-R observation. Inherited linter warnings remain. These are exact mathematical values, not a Python or floating-point refinement.

## Prior results and status

`PREVIOUS_NOTE_DRAFT.md` describes earlier Lean-checked exact M05/M08 wrapped phase distinctions and the older partial mutation report; those source files and logs remain included. Its statement that the M09 unequal-frequency semantic probe was not yet run is superseded by this note, but the full-composition M09 mutation remains untested. Earlier prior results are in `prior_partial_results/`, including both restricted survivor identities and M04's post-hoc classification. The A3 deposit at `0ef1442` remains unverified. Predeclaration `4653d4a19c85c12596124087f09de2f365f38825` predates these tests; its file has not been edited. The prior partial-results local commit `9ade812ccc797f0b7a0414a130667d7af0ecc2ea` was not pushed. This package is local, not a deposit.

This does not complete the predeclared mutation suite or establish acceptance. Full-composition mutation testing, semantic tests for M06, M07, M08 coherence, M10 and M12, A1 engine-shaped initialization, all-time lift/wrap equivalence and remaining A1 statement pins remain open. A3 initialization reachability and EMA realization of D, formal Python correspondence, floating-point behavior and all other DIRECTION-19 exclusions remain open. A1 remains work in progress, not submitted.

## Reproduction

Copy the root Lean files into the `lean/AIEFGateCore/AIEFGateCore/` directory of a fresh checkout at main `4325e45856ba4b54a60c267d0c994717d265c678` with pinned Lean 4.33.1/mathlib dependencies, then build `AIEFGateCore.A1OffsetCounterexample` offline. Root copies of earlier modules and log files are preserved; previous partial-result modules are in a subfolder and require the steps documented there. The locked `aief_experiment_engine_v1.py` SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` was checked unchanged; no modified engine was run. The local notes and results require independent review and are not promoted claims.
