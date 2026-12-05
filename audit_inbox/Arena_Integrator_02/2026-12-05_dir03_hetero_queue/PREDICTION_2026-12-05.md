# PREDICTION — DIRECTION-03 (HeteroStepRef, HeteroGuard, ReachableQueue, QueueComposition)

Prediction-only commit. Written before opening ANY of the four subject modules or `MatrixPhaseBridge` at the pin. No declaration text of any subject file had been read at the time of this commit; blob identities and line counts below were checked with `git ls-tree` and `wc -l` only.

## Scope / pin

- Direction: `audit_inbox/Arena_Integrator_02/Lead Direction/2026-12-05_DIRECTION-03_hetero-queue.md` (Written 2026-12-05 21:03 GMT by Auditor 002; time from `date -u`).
- Pin: `main` `2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b` (fetched by full sha this session; the fresh clone did not contain the short sha).
- Pin commit subject: `Merge pull request #68 from jacobbrainard84-knightninja/docs/followups-2026-12-05`.
- Engine at pin: `aief_experiment_engine_v1.py` (repository root at this commit), sha256 verified `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` — matches the direction's digest exactly.
- `main` has moved: current `origin/main` = `e7b6d44` ("Merge pull request #69 from jacobbrainard84-knightninja/lead/wave3-wording-fixes"). Pin kept per the direction.
- Subjects (paths and blob ids verified via `git ls-tree` at the pin; line counts via `wc -l` on `git show` output — content not inspected):

| Module | path at pin | blob (ls-tree) | lines (wc -l) |
|---|---|---|---:|
| HeteroStepRef | `lean/AIEFGateCore/AIEFGateCore/HeteroStepRef.lean` | `0408e08e65a2c3ce3223bd99cb695de8265a4a9b` | 268 |
| HeteroGuard | `lean/AIEFGateCore/AIEFGateCore/HeteroGuard.lean` | `094af09336ec4c237cd553c4b5cea8cbe033ae61` | 82 |
| ReachableQueue | `lean/AIEFGateCore/AIEFGateCore/ReachableQueue.lean` | `ff56780bd374fd039f2163593c9cb583e29d07a8` | 169 |
| QueueComposition | `lean/AIEFGateCore/AIEFGateCore/QueueComposition.lean` | `e273dcbc3df46e59314bc6ba76f9c0b474f4a878` | 140 |

All four blobs and line counts match the Lead extraction table in DIRECTION-03.

## NOT BLIND (what I have seen before this prediction)

The following is everything from earlier waves of this session that bears on these four modules. No file listed here is one of the four subjects; none of the four subjects has been opened.

1. `aief_experiment_engine_v1.py` excerpts at pin `2c4a460`, read in waves for DIRECTION-01/02 mirrors: `:51-53`, `:74-84`, `:85-87`, `:148-160`, `:166-186`, `:385-399`, `:504-532`, `:698-707`, `:776-844` (these include the theta update `:830-839`, the history `:842-844`, the FROZEN constants `:64-86` region as context, and capacity `:166-169`).
2. Lean modules at the pin, read in earlier waves (names only relevant here as context): `GateMap`, `MatrixForm`, `Capacity`, `TrajectoryInvariants` (DIRECTION-02); `PhaseIncrement`, `PhaseCoherence`, `CoherenceMotion`, `FrequencyLock`, `EngineWitness`, `HistoryBuffer`, `Pinned/*` (wave 4).
3. My own delivered answers M10–M14 (DIRECTION-02) and the wave-4 replication, including the established gloss: engine step order B-update → `state.B = Bnew` `:823` → delayed `state.history[0]` `:831` → coupling `Σ B i j * sin(delayed j - theta i)` `:833-835` → `theta mod 2π` `:836-839` → history `pop(0)` + append `:842-844`.
4. The text of DIRECTION-03 itself, including its Lead extraction table and its mirror descriptions of the four modules (e.g. `phaseHeadW` / `phaseStepW` at `:30`, `:35`; `head` `:78-81`; `step` `:83-85`; `shift` `:43-45`; `engine_constants_safe` `:40-42`). These descriptions are Lead claims to be checked against the blobs, not evidence.

## Predictions (M15–M18), made before opening the files

- **M15 (HeteroStepRef increment):** predict **MIRRORS**, but only under the module's own stated scoping: the fixed-B unwrapped coupling term is expected to match the engine's `:833-835` sine term in sign, i/j roles and delay slot (delayed j, current theta i, `W i j * sin(delayed j - theta i)`), while the modulo wrap (`np.mod` `:836-839`), shuffle, B dynamics and gate are expected to be explicitly EXCLUDED by the module text, not mirrored. A MIRRORS verdict must carry that exclusion as a caveat; ignoring it would be DIFFERS per the falsifier. Surprise would be a sign flip, swapped i/j, or a `history d` (newest) delay slot instead of `history 0`/delayed.
- **M16 (ReachableQueue delay and step):** predict **MIRRORS**: `head` uses oldest history slot 0 with current theta and `W i j * Real.sin (history 0 j - theta i)` ≡ engine `:831`, `:833-835`; `toIcoMod` wrap ≡ `np.mod` `:836-839` in `[0, 2π)`; `shift` dropping the oldest and appending the new theta ≡ `pop(0)` + append `:842-844`, index 0 oldest / `d` newest. Surprise would be a newest-slot delay, reversed shift order, or a wrap into a different interval.
- **M17 (HeteroGuard constants):** predict **MIRRORS as an exact-rational restatement of the frozen constants** (with the module's own note that it is NOT the float64 guard): `(1/100) * ((1 - 1/20 + 1/10^9) / (3/2))` should decompose as `FROZEN_DT=0.01`, `FROZEN_A=1.0`, `FROZEN_DELTA=0.05`, `FROZEN_GAP_TOL=1e-9`, `FROZEN_Q=1.5` — i.e. `dt * ((a - delta + tol) / q)` — and the `+ 1/10^9` in the numerator is expected to make it deliberately different from the engine capacity `(a - delta) / q` `:166-169` (no `+ tol`); any MIRRORS verdict must not present this as the live float64 gate (the gate comparison itself is the float64 `min(1, cap/(q+eps))` machinery from M11/M17's engine side). Surprise would be a rational that does not reduce to those frozen constants.
- **M18 (QueueComposition):** predict **NOT CONNECTED** to the Python engine: the described mapping goes `ReachableQueue` state → `MatrixPhaseBridge.engineStep`, i.e. Lean-composition of modules already covered by M15–M17, with no separate engine-side claim to test. DIFFERS only if the module text claims a direct engine match beyond that.

## Falsifiers (DIRECTION-03 §Mirrors M15–M18), copied verbatim from the direction file with a tool

The block below is lines 24–27 of `2026-12-05_DIRECTION-03_hetero-queue.md`, extracted with `sed -n '24,27p'` from `git show FETCH_HEAD:...` output, unmodified.

- **M15 (HeteroStepRef increment).** `phaseHeadW` / `phaseStepW` (from :30, :35) vs engine theta update `:830-839`. The module text says it mirrors the fixed-B unwrapped coupling at those lines and excludes modulo, shuffle, B dynamics and the gate. Does the sine term match (sign, i/j roles, delayed slot)? **DIFFERS** if the sign, index roles, or delay slot do not match the engine, or if a MIRRORS verdict ignores the excluded wrap (`np.mod` at `:836-839`).
- **M16 (ReachableQueue delay and step).** `head` `:78-81` uses oldest history `0` and current theta, `W i j * Real.sin (history 0 j - theta i)`; `step` `:83-85` wraps with `toIcoMod` and `shift` `:43-45` drops the oldest and appends the new theta (index 0 oldest, `d` newest). Engine: `delayed = state.history[0]` `:831`, coupling `:833-835`, `np.mod` `:836-839`, append and `pop(0)` `:842-844`. **DIFFERS** if the index convention, sine sign/roles, wrap, or shift (append newest / drop oldest) does not match.
- **M17 (HeteroGuard constants).** `engine_constants_safe` `:40-42` is `(1/100) * ((1 - 1/20 + 1/10^9) / (3/2)) < 1`. Engine frozen values `:64-86`: `FROZEN_DT = 0.01`, `FROZEN_A = 1.0`, `FROZEN_DELTA = 0.05`, `FROZEN_GAP_TOL = 1e-9`, `FROZEN_Q = 1.5`. Capacity on the engine is `(a - delta) / q` at `:166-169` (no `+ tol`). The module says this is not the float64 guard. **DIFFERS** if the rationals do not equal those frozen constants, or if a MIRRORS verdict treats this as the live float64 gate.
- **M18 (QueueComposition).** This maps a `ReachableQueue` state into `MatrixPhaseBridge.engineStep`. If it only composes Lean modules already covered by M15–M17, **NOT CONNECTED** to the Python engine is acceptable with evidence. **DIFFERS** if it claims a direct engine match that the text does not support.
