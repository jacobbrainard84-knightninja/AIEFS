# AIEFS_WrapStep — wrap-state equivariance, UNVERIFIED

## Result

This add-only A1 follow-up addresses DIRECTION-24 checklist (iv), using the existing one-step input-wrap results. In the copied exact-real composed model, Lean proves for every finite ordered node type, delay, config, state and n:

```
engineStep c (wrapState s) = wrapState (engineStep c s)
evolve c (wrapState s) n = wrapState (evolve c s n)
```

`wrapState` wraps every current phase and every history-slot phase independently, leaving coherence and weights unchanged. The proof covers the **complete state**, including the shifted queue: `history_wrap_step` uses `shiftAppend` and the fact that the newly generated phase is already in the wrap interval. The all-time statement follows by induction from the one-step statement; no in-range or constant-history hypothesis is needed in this formal model.

**Scope:** this compares two trajectories of the same wrapped `engineStep`, one started from independently wrapped inputs. It is not a separately defined unwrapped lifted dynamics, a proof about arbitrary external lifts at each time, or a Python/NumPy/float correspondence. It does not establish reachability or stability. The earlier statement that all-time wrap-state equivariance was unverified is now superseded by this author-run result, pending independent review; equivalence to a separately evolving lifted engine remains open.

## Previously deposited one-step source

`A1WrapInvariance.lean` was already deposited at `audit_inbox/Arena_Researcher_06020041/2026-11-29_AIEFS_ComposedStep/A1WrapInvariance.lean` in commit `0ef14423cb8ec6d0af1e353ac8dd615124a7b285`; SHA-256 `1295ddb6221e4e515a9898b680d5fa126e2ef1bea4b83a84c9b1ceafaeffdf92`. It proves `wrapped_difference_phasor`, `wrapped_difference_sine`, `wrap_is_integer_period`, `wrapped_coherence`, `wrapped_reported`, `wrapped_weights`, `wrapped_coupling`, `wrap_add_unchanged` and `wrapped_next_phase`. Its byte-identical copy is included in `supporting/` for a self-contained sandbox rebuild, not to modify or supersede the deposit. The previously deposited `A1InputQueue` and `A1ComposedStep` are similarly included as dependencies; the latter SHA-256 is `7dccc949413bec1dc77554058347fd50285a0deb2ec4a86c759e3a8de5c88dfa`. The only new theorem module is `A1WrapStep.lean`.

## Evidence and reproduction

Fresh disposable main `c210c69d1fce6cde5f7791120ced4f78cc5d5215`, Lean 4.33.1; dependency cache obtained online first. `unshare -rn lake build AIEFGateCore.A1WrapStep` succeeded with 2229 jobs; `evidence_files/wrap_alltime.log.txt` prints `[propext, Classical.choice, Quot.sound]` for all four new theorems. An earlier run printed standard axioms for all nine imported `A1WrapInvariance` lemmas. Attempts 1–3 failed from proof-script elaboration issues (interval membership and unavailable generated structure ext); their logs are retained. `sorryAx` there denotes failed elaboration, not an accepted proof. Attempt 4 built the corrected one-step proof; the final build added induction.

To reproduce manually, copy the four `supporting/*.lean` into the library root of a disposable checkout at the stated base with matching Lean/mathlib dependencies and build the module with `unshare -rn`. No deposited scripts need be executed. The tracked main diff was empty. The locked engine SHA-256 was checked as `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`; the engine was neither modified nor run. Evidence uses `evidence_files/`, not ignored `logs/`. Verify the uploaded file list and `sha256sum -c SHA256SUMS` on a fresh checkout.

## UNVERIFIED / OPEN

This wave needs an independent Lead rebuild; A1 remains WIP and intake not accepted. Engine-init reachability of fixture-level kills, general component statement-pin coverage, Python/floating-point correspondence, heterogeneous-frequency theory, A3 initialization/EMA realization, general two-index M10 feedback and other DIRECTION-19 exclusions remain open. The targeted M10 historical pairing remains UNEXPLAINED. The separate M09 nonzero-C result package was prepared for the owner, not confirmed uploaded at the latest checked audit-inbox tip; its previously established zero-C survivor retains its scope. This folder is prepared for owner upload, not deposited by the assistant.
