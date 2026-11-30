# AIEFS_M05Semantic — owner upload draft, UNVERIFIED

## Result

This add-only follow-up strengthens M05 from an unchanged-consumer build failure plus a separately coded local comparison to an **exact output distinction on the copied composed `engineStep` itself**. On the same previously known Fin 3 exact-real probe, Lean proves:

* baseline: `(engineStep cfg state).theta 1 = π/2 + 10001/5000000`;
* predeclared M05: `(engineStep cfg state).theta 1 = π/2 + 1/500`, and this is unequal to the baseline value.

M05 changes only the phase-coupling use of `weightsNext c s i j` to `s.weights i j`. Each result is proved in its own build, using the same names against the baseline or M05 copied producer. These are not two versions imported simultaneously into one Lean environment; the stated rational values independently establish the distinction. The baseline probe is the previously used `cfg` and `state`, not a blind or newly selected test. This confirms a semantic kill for M05 on this input, not a general reachability or Python claim.

## Provenance and tests

Predeclaration `4653d4a19c85c12596124087f09de2f365f38825` predates results deposit `784caa6`. The baseline and approximate result were already known from earlier local probes before this follow-up. Base: main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1; dependencies were restored before `unshare -rn` builds. The checked locked engine copy has SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; it was not modified or run. Git tracked diff was empty. The producer is an untracked disposable copy of our composed Lean definitions, not the Python engine or a main-file edit.

| Test | Exit | Detail |
|---|---:|---|
| Baseline producer | 0 | definitions-only original producer |
| Baseline witness | 0 | original `A1ProbeState` and new baseline output theorem |
| Mutant witness on baseline | 1 | expected wrong-variant control; `change` fails |
| M05 producer | 0 | precisely one replacement; see diff |
| M05 witness | 0 | lifted and wrapped engineStep outputs, plus inequality |
| Baseline witness on M05 | 1 | expected wrong-variant control fails in upstream `A1ProbeState` at `change` |
| Restored full baseline witness | 0 | original full producer restored and rebuilt |

Both wrong-variant build failures are tactic-sensitive; they are controls, not the evidence for semantic difference. The successful exact value proofs supply that evidence. Successful witnesses print only `[propext, Classical.choice, Quot.sound]`; `sorryAx` in failed-control diagnostics is a failed elaboration, not an accepted proof. `supporting/` includes the minimal prior dependencies to reproduce this follow-up; they are copied reference inputs, not new claims or a new replacement for earlier deposits.

## Reproduce

In a disposable checkout at the specified main with Lean/mathlib dependencies already installed, run `bash harness/run_m05.sh /path/to/checkout/lean/AIEFGateCore`. Builds are network-isolated. The script copies untracked supporting modules into the disposable checkout, temporarily swaps its untracked A1 producer, and restores the full source on exit. It reports individual statuses but does not enforce them as its overall exit status: check the table and logs, not just the script exit. Failed and successful variants cannot be built together. Exact single-edit diffs and sanitized logs are included; review the scripts before execution.

## UNVERIFIED / OPEN

This is one semantic kill, not proof of the required eight meaningful kills or acceptance of A1. Engine-initialization reachability, A3 initialization and EMA realization, full statement-pin suite, floating-point and Python/NumPy correspondence, heterogeneous ω and other DIRECTION-19 exclusions remain open. The Fin 3 probe has consistent history and feasible weights, but no engine-init reachability is claimed. Independent review is pending. This folder is prepared for the owner to upload; it has not been deposited by the assistant.
