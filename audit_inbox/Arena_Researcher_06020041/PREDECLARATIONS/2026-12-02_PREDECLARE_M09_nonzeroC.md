# PREDECLARE M09 nonzero coherence — prediction only, no results

**Date (GMT):** 2026-12-02 03:23 GMT  
**Base:** `c210c69d1fce6cde5f7791120ced4f78cc5d5215`  
**Lean:** v4.33.1  
**Author:** Arena_Researcher_06020041

This file contains no proof logs, build output or exact-value theorems. It is a prediction for an exact-real Lean probe, not a claim about Python or floating-point behavior.

## Edit

File: definitions-only copy of `A1ComposedStep.lean`. Replace exactly one occurrence in `coherenceNext`:

```text
OLD: c.omega c.tau 1
NEW: (fun _ => 0) c.tau 1
```

No other definition is to be mutated.

## Probe: every field

Use `V = Fin 2`, `d = 1`, with indices `0` and `1`:

```text
cfg.alpha   = 1/2
cfg.omega   = ![0, 2]
cfg.tau     = π
state.theta = ![0, 0]
state.history slot 0 = ![0, 0]
state.history slot 1 = ![0, 0]
state.coherence = ![![0, 1/2], ![1/2, 0]]  (complex entries)
state.weights   = ![![0, 0], ![0, 0]]        (real entries)
```

The two off-diagonal initial coherence entries are nonzero; both diagonal entries are zero. Use the existing fixed `pE` in the copied composed definition. History is constant and agrees with current theta, but nonzero initial coherence means this state is **not** an `engineInit` state; reachability from one is not claimed.

At off-diagonal entry `(0,1)`, the baseline frequency-delay offset is π, so the instantaneous phasor is predicted to be −1. The M09 edit makes that offset zero, giving phasor 1. The old coherence contribution is nonzero, so the two updated coherence magnitudes should differ rather than merely rotate. The same holds at `(1,0)`.

## Predicted exact one-step outputs

Here `R' = reported (engineStep cfg state).coherence`, `B' = (engineStep cfg state).weights`, and `θ' = (engineStep cfg state).theta`. The table names the same observable on both producers.

| Output | Baseline prediction | M09 prediction |
|---|---:|---:|
| `R' 0 1` | `1/4` | `3/4` |
| `R' 1 0` | `1/4` | `3/4` |
| `B' 0 1` | `0` | `9/40000` |
| `B' 1 0` | `0` | `9/40000` |
| `θ' 0` | `0` | `0` |
| `θ' 1` | `1/50` | `1/50` |

For review of the prediction: updated off-diagonal complex coherence is expected to be `−1/4` for baseline and `3/4` for M09. The baseline off-diagonal pre-clip drive is expected to be `−1/80`, giving zero B after clipping; the mutant drive is expected to be `9/400`, giving `9/40000` after the `1/100` step. The gate is predicted off in both cases. Since all current and delayed phases are zero, the sine coupling is predicted zero in both cases, so phase does not distinguish these variants on this step.

## Predicted verdict

**KILL at reported-R and weight-output level on this one probe**; phase is predicted to survive at this step. This is a prediction, not a proved kill. It does not alter the previously established restricted R-level survivor on the distinct zero-initial-coherence probe.

## Known or new; ordering

- The M09 edit was predeclared in `4653d4a`; the earlier zero-C survivor is recorded in `2026-11-29_232825_AIEFS_A1Mutation/`. Neither establishes the values predicted above for this new nonzero-C state.
- This concrete probe and its exact predicted values are new in this file. They are hand-derived predictions, not a claim of blindness to the prior mutation, baseline, model equations or earlier zero-C results.
- The owner should upload this prediction-only file in its **own commit** before any M09 build or run for this probe. A later results folder must cite that commit hash; the Lead can check ancestry. No results are asserted here.
