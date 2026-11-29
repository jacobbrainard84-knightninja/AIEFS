# North star: where the Lean side of AIEFS is ultimately headed

> **Weekly snapshot — week of 2026-11-27 19:02 GMT to 2026-12-04 19:02 GMT.** This file is refreshed once a week, after the Friday usage reset, by the Lead Auditor. Work keeps going during the week, so it is **not a complete or fully current picture of the project**: new commits, merges, inbox deposits and corrections may have landed since. Before relying on anything here, check `git log origin/main`, `gh pr list`, `audit_inbox/TRIAGE.md` and the errata on `main`. If this banner names a week that has already ended, the refresh is overdue; treat the file as older than usual.

Status: long-term direction, not a schedule. Added 2026-10-31 (America/Toronto) at the owner's request. A rough "6 months" horizon was mentioned, but no date is attached. This file describes the destination. `STATE.md` describes the present.

## Goal

Build a **machine-checked Lean 4 reference library for adaptive oscillator networks**. It should formalize the system's actual dynamics, not only supporting linear-algebra facts:

1. **Delayed Kuramoto evolution.** The discrete-time (Euler) phase update with delay τ.
2. **Coherence / EMA update.** The exponential moving average of pairwise coherence R.
3. **Hebbian weight dynamics.** The relax-to-target coupling law, Ḃ = (η+μ)R − μ − γB in continuous form, with its discrete counterpart.
4. **Capacity gate.** The min-endpoint multiplicative gate and its basic bounds, such as the row-sum sandwich.
5. **Conditional rate-law relations.** The relations between R, B* and the threshold B_c, e.g. the settle-above-threshold condition R > (μ+γB_c)/(η+μ). Each is stated with its exact hypotheses.
6. **Fiber / kernel properties under stated hypotheses.** The controller fiber, projectors and incidence-kernel dimensions, connected explicitly to the dynamics that use them.
7. **Convergence / stability under restricted conditions.** For example: freezing of the thresholded support, and phase-locking under small delay or slow learning. Each result carries explicit, minimal hypotheses.

## Requirements (non-negotiable)

- **No `sorry`**, no `admit`, and no `native_decide` or other trust-extending shortcuts.
- **Standard axioms only.** `#print axioms` must show only `propext`, `Classical.choice` and `Quot.sound`, and CI enforces this for every project.
- **Clear scope boundaries.** Every module states what is formalized, what is only paper-level, and what is open. Conditional results say so in the theorem statement and in the ledger row.
- **Keep the audit discipline.** That means hash pins, the claim ledger (`registry/claims.csv`), errata instead of silent edits, reproducible check scripts, independent review, and red-team checks that must reject known-false input. Verification must stay as careful as the numerical audits.

## What it would add

- **Credibility and reuse.** A verified baseline that others can build on or check against. It extends the niche shown by `kuramoto-lean` (identical oscillators, no delay, EMA or gate; see `RESEARCH_LEADS.md`) toward adaptive, delayed, gated networks.
- **A stronger process signal.** Proofs plus a ledger plus audits show how claims were established, not just what they are.
- **A better basis for talking with formal-methods people.** Concrete, checkable statements are easier to discuss than numerics. Any outreach remains **owner-only** (README rule 1).

## Honest limits

- **It is hard.** The delay, the EMA and the non-smooth gate are exactly what makes the analysis difficult (see `OPEN_QUESTIONS.md` §1, O1).
- **Results will likely be conditional on idealizations.** Expect assumptions such as equal scales, saturated components, fixed branches, or initial conditions in an open semicircle. These conditions must be explicit and must not be hidden in definitions.
- **Novelty is not established.** Check every novelty claim against the literature (README rule 8). Rediscovering a known result still counts as validation.
- **The proofs must remain sound, maintainable and understandable without AI help.** A proof nobody can follow or repair is a liability, even when it compiles.

## Bottom line

What separates an interesting proving ground from a useful library comes down to three things:

- how much of the **actual dynamics** gets formalized;
- how **tightly the hypotheses** are stated;
- whether verification stays **as careful as the numerical audits**.

## Where we are now (checked 2026-11-29 against `origin/main` `c210c69`)

The 2026-11-11 checklist and the 2026-11-20 addendum are outdated. P5, c014, c016, phase/frequency lock, DelayRoots, `EngineStepRef`, the Arena bundle (SPEC §17), WrapBridge (H17), and H9(b)+H16 envelopes are now on `main`. Pins on `main`: 135 statement mutants + 91 definition mutants = 226; `KNOWN_SURVIVORS` is M321 only (`test_lean_gate_p5.py` on `c210c69`).

The premise that "the Lean part is only a 2×3 kernel identity" is **out of date**.

- **On `main` (`lean/AIEFProofs`):**
  - The controller fiber of the 2×3 matrix `CCtrl`: kernel = span(`vCtrl`), with locked-ratio and smul characterisations (`ControllerFiber.lean`).
  - Orthogonal projectors `PPar` / `PPerp`, with symmetry, idempotence, complementarity and range = kernel (`ControllerFiberProjector.lean`).
  - The fiber quotient TFAE (`ControllerFiberQuotient.lean`).
  - Explicit complete-graph incidence matrices for K3–K6, with right inverses and kernel dimensions. The K3 rows are tied to `CCtrl` (`CompleteGraphIncidence.lean`).
  - **Pin note:** `ControllerFiber.lean` ART-0745 snapshot→current hash drift is **header-only** (copyright + SPDX); not a pin break; current bytes match `AIEF_LEAN_SOURCE_SHA256SUMS.txt` and `KNOWN_CHANGED` (see `STATE.md`).
- **On `main` (`lean/AIEFProofsKn`):**
  - **Coefficient field matters.**
    - For K_n, n ≥ 3, the headline theorems are stated **over ℚ**. The unsigned edge-incidence map is surjective, and `finrank_ker_inc_eq_half` / `finrank_ker_edgeIncMatrix_top` give dim ker = |E| − |V| = n(n−3)/2 (`IncMatrixRank.lean`, `KernelDimFormula.lean`).
    - The underlying general lemma is proved over any field with 2 ≠ 0 (`[NeZero (2 : K)]`): for a connected non-bipartite graph the incidence map is surjective, so dim ker = |E| − |V|.
    - In characteristic 2 the result **fails**. The K_3 incidence map over `ZMod 2` is not surjective, and Lean exhibits this (`CompleteGraphKn.lean`).
    - Do not quote these results without the field hypothesis.
  - For complete graphs, `finrank_ker_inc_eq_half`: dim ker = n(n−3)/2 for all n ≥ 3. It is checked against K12 (54).
  - Right inverses via the J-matrix, and characteristic-2 / K2 counterexamples showing that the hypotheses are needed.
  - The project's README on `main` now records that `lean.yml` builds this project as a required row (the old "not in CI" sentence was corrected on 2026-11-14). The ledger row `LEAN-KN-01` still says it is not yet in `lean.yml`; that ledger wording is stale (owner item; see the map below).
- **On `main` (`lean/AIEFFreezeCore`, landed via PR #3 merge `2e55eb5`):**
  - The scalar core of the conditional freezing theorem: `upper_geom`, `eventually_off` / `eventually_on`, and per-edge `edge_eventually_off` / `edge_eventually_on` for B_{n+1} = λ_n·max(0, (1−h)B_n + h u_n).
  - The conclusions are existential (∃N). The gate λ_n and drive u_n are abstract sequences under band hypotheses.
  - It does not cover phases, delay, the EMA, Lemma 1, Theorem 3 or Corollary 4. (Lemma 1 and per-edge OFF/ON on the real matrix step `stepM` now live in `AIEFGateCore`, not in this project.)
  - The ledger row `LEAN-FREEZE-CORE` still says "branch-only, not yet on main." That wording is stale (owner item).
- **On `main` (`lean/AIEFGateCore`, PRs through #57):**
  - P1/P2 gate identities used by the AUD-RATELAW estimator path (one-step real arithmetic, R fixed). Does **not** explain the E22 residual; AUD-RATELAW stays UNEXPLAINED, even though the ledger row is marked Supported (see the map below).
  - P3: bridge to pinned `CCtrl`/`vCtrl`, n-step branch persistence with R frozen.
  - P4a: guarded capacity (row sums ≤ cap, idempotence). P4b: Lemma 1 row sandwich, trajectory invariants and per-edge ∃N OFF/ON on the real matrix step `stepM`; the ON certificate provably cannot fire at N = 12 with engine parameters (`onGap_N12_fails`).
  - P5 (SPEC §11): history buffer, wrapped phase increment, phase→coherence EMA (`HistoryBuffer.lean`, `PhaseIncrement.lean`, `PhaseCoherence.lean`).
  - C014: all-step safety of `stepM` under arbitrary causal feedback (`TrajectoryInvariants.lean`).
  - P6 / c016: coherence speed limit only (`CoherenceMotion.lean`); it uses no phase, delay, ω or B structure.
  - Frequency lock (SPEC §14, `FrequencyLock.lean`): **assuming** one pair is locked, the delayed coherence input is constant under a period condition and the EMA error decays. Locking itself is not proved (O1 remains open).
  - Delay characteristic polynomials (`DelayRoots.lean`, `CommonRootSimple.lean`).
  - `EngineStepRef`: an intentionally restricted fixed-weight, unwrapped reference phase step with a prescribed scalar weight. Not the adaptive engine, and no mod 2π (SPEC §16). A composed engine-step model that covers states the engine actually reaches is Arena's current A1 assignment (not accepted yet).
  - Arena bundle (SPEC §17, PR #52, audit follow-up PR #53): reachable queue, matrix-phase bridge, EMA near-unit / wrap / tracking, window-max and hetero-step references, transient bounds. Fixed weights, exact reals; not an engine orbit with heterogeneous ω.
  - H17 (`WrapBridge.lean`, PR #56): `wrapPhase` equals `toIcoMod` on [0, 2π).
  - H9(b)+H16 (PR #57): n-step Grönwall envelopes of the gated update (`GronwallEnvelope.lean`); the binding-gate contraction claim is **false** (`GateContraction.lean`); gate-off Lipschitz and a frozen-gate scalar Banach corollary are kept.
  - H10 (PR #54) and H12 (PR #55) landed on `main` as Python / test work (`research/gate_properties/`, `research/hebbian_contrast/`), not as new Lean modules.
  - The mutation check and `research/lean_gate/tests` run in CI. See `lean/AIEFGateCore/README.md` and `research/lean_gate/SPEC_P1_gate_identities.md`.
  - **No row of `registry/claims.csv` cites `AIEFGateCore`.** A large part of this library has no ledger row.
- **IN PROGRESS (not on `main`):** H13 discrete Halanay on `research/h13-discrete-halanay` @ `da49e2c` (5 ahead / 29 behind; needs a refresh onto current `main`); `research/lean-gate-ema-radial` @ `0602c77`; Arena A1 composed `engineStep` and A3 reachable H16 witness (inbox; not accepted yet). The owner-held 040282 cycle 015 closed-loop model is still not deposited.
- **CI:** `main`'s `.github/workflows/lean.yml` runs **AIEFProofs**, **AIEFProofsKn**, **AIEFFreezeCore**, and **AIEFGateCore** as `required: true` jobs, with forbidden-marker and axiom-audit steps, and the AIEFGateCore mutation check.

## Living checklist

Status values: **not started** / **partial** / **done**. A status refers to `main` `c210c69` unless it is marked PENDING. Update this table in the same commit that changes the status, citing the sha.

| # | Component | Status | Notes |
|---|---|---|---|
| 1 | Delayed Kuramoto evolution | partial | On `main`: P5 history buffer and wrapped increment; `EngineStepRef` (restricted, prescribed scalar weight, no mod 2π); `WrapBridge` (H17). Not the full adaptive engine step with heterogeneous ω. Arena A1 (composed `engineStep`) is in the inbox and is not accepted yet. |
| 2 | Coherence / EMA update | partial | On `main`: P5 `PhaseCoherence`; P6 speed limit (`CoherenceMotion`, triangle inequality only); Arena-bundle EMA near-unit, wrap-invariant, causal tracking and finite-sum budget. Phase-spread is often assumed. The EMA radial lemma is still PENDING (`research/lean-gate-ema-radial`). |
| 3 | Hebbian weight dynamics | partial | On `main`: per-edge scalar recurrence with abstract gate and drive (`AIEFFreezeCore`); the same on the real matrix step `stepM` with trajectory invariants (P4b, C014); n-step envelopes (H9(b)). Not coupled to live engine R (R is often frozen or abstract). H12 is an engine-copy Python red team, not a Lean formalization. |
| 4 | Capacity gate | partial | On `main`: P1–P4a identities, Lemma 1 row sandwich, and H16 (`GateContraction`: binding-gate contraction is false; gate-off Lipschitz kept). H10 is Python Fraction-oracle tests, not Lean. AUD-GATE / CF02 wording still says "node-strength normalisation"; the engine and E27 say per-edge min-endpoint scaling (owner ledger item). |
| 5 | Conditional rate-law relations | partial | Algebraic one-step identities for the estimator are in `AIEFGateCore`. Thresholds (0.454286, 3/7) remain paper-level for the **ungated** scalar recurrence (see STATE.md). AUD-RATELAW residual stays **UNEXPLAINED** after E22, while the ledger row is marked Supported (owner ledger item). |
| 6 | Fiber / kernel properties | partial | Linear-algebra layer done (controller fiber, projectors, K_n kernel dimension). P3 bridge to pinned `CCtrl`/`vCtrl` on `main`. Says nothing about the dynamics. |
| 7 | Convergence / stability (restricted) | partial | On `main`: eventual OFF/ON per edge (∃N) in `AIEFFreezeCore` and on `stepM`; FrequencyLock **assumes** a pair is locked (O1 still open); H9(b) n-step envelopes. No closed-loop phase-locking proof, no convergence of B, no explicit N. H13 (discrete Halanay) is PENDING on `research/h13-discrete-halanay` and needs a refresh. |
| — | Infrastructure: no `sorry`, standard axioms, CI per project | done for AIEFProofs, AIEFProofsKn, AIEFFreezeCore, AIEFGateCore | All four are `required: true` on `main` @ `c210c69`; AIEFGateCore also runs its mutation check in CI (pins 135 / 91 / 226; known survivor M321). |

## Claim-to-proof map (blueprint)

This table is a navigation aid, not a change to the ledger. It was read from `origin/main:registry/claims.csv` at `c210c69` (read-only). **Ledger changes are owner items and go only through the reconciliation script.** Do not edit `registry/claims.csv` from this branch.

A row is included if it mentions Lean, cites a `lean/` path, or is a Lean-relevant claim about the gate, the rate law, the controller fiber, or the freezing theorem. **0 of 80 claims.csv rows cite `AIEFGateCore`.** Most of the GateCore library on `main` therefore has no ledger row.

Headline counts at this check: **4 proved**, **3 partial**, **4 none**. "Proved" means a Lean theorem or module on `main` backs the claim as stated, with any stale ledger wording noted. It is not a promotion and not a new audit.

| Claim id (csv line) | Short claim | Lean theorem / module on `main` | Status | Note |
|---|---|---|---|---|
| LEAN-CF-01 (L8) | ker(C_{2,7}) = span{(1,−1,−1)}, machine-checked | `lean/AIEFProofs/AIEFProofs/ControllerFiber.lean` (also restated in `AIEFGateCore/Pinned/`) | proved | Linear algebra only; says nothing about the dynamics. Ledger already cites this module. |
| CF02 (L11) | A clipped row is strictly interior in the gated (node-strength-normalised) output | none | none | Implementation identity, not a Lean theorem. **Overclaim in the wording:** the statement and the reconciliation still say "node-strength-normalised"; E27 and the engine use symmetric per-edge min-endpoint capacity scaling. Owner ledger item. |
| CF06 (L15) | Conditional on the audited winner map, the exceptional controller kernel is span(1,−1,−1) | same kernel identity as LEAN-CF-01, `ControllerFiber.lean` | partial | The kernel fact is in Lean. The "conditional on the audited winner map" part is not a Lean theorem; the ledger cites an "explicit 2×3 incidence calculation," not a Lean module. |
| AUD-GATE (L47) | The capacity gate is node-strength multiplicative normalisation; idempotent; not a metric/KL/Bregman projection | none | none | Idempotence of a capacity gate is proved in `AIEFGateCore` (`Capacity.lean`), but **no claims.csv row cites AIEFGateCore**. **Overclaim in the wording:** L47 still says "node-strength multiplicative normalisation"; E27 says per-edge min-endpoint scaling, not Miller–MacKay per-cell normalisation. Owner ledger item. |
| AUD-RATELAW (L50) | One-step multiplier λ on locked, saturated components; observed residual stays UNEXPLAINED (E22) | none cited; one-step algebra used by the estimator lives in `AIEFGateCore` (P1/P2) | partial | The package proves real-arithmetic identities the audit uses; it does not explain the residual. **The statement itself says the label stays UNEXPLAINED, but `audited_status` is Supported.** Owner ledger item. |
| LEAN-R4 (L62) | The `lean/AIEFProofs` package builds, standard axioms only, 0 sorry | `lean/AIEFProofs/` (`ControllerFiber`, `ControllerFiberProjector`, `ControllerFiberQuotient`, `CompleteGraphIncidence`, `Basic`, `Smoke`) | proved | Build-and-axiom claim, not a dynamics theorem. Still true on `c210c69` as a CI required row; declaration counts may have moved since the audit log cited in the row. |
| LEAN-KN-01 (L70) | For every n ≥ 3, dim ker inc(K_n) = C(n,2) − n = n(n−3)/2 over ℚ | `lean/AIEFProofsKn/` (`CompleteGraphKn.lean`, `IncMatrixRank.lean`, `KernelDimFormula.lean`, `CompleteGraphRightInverse.lean`) | proved | Linear algebra only. **Stale ledger wording:** the reconciliation still says this project "is not yet built by `.github/workflows/lean.yml`"; on `c210c69` it is a required row. Owner ledger item. |
| LEAN-FREEZE-CORE (L71) | Per-edge ∃N OFF/ON core for B_{n+1} = λ_n·max(0, (1−h)B_n + h u_n) | `lean/AIEFFreezeCore/AIEFFreezeCore/FreezeCore.lean` (also restated in `AIEFGateCore/Freeze.lean` on `stepM`) | proved | On `main` since PR #3. **Stale ledger wording:** `audited_qualifier` and the caveat still say "branch-only, not yet on main." Owner ledger item. Lemma 1, Thm 3, Cor 4, phases, delay and EMA are still out of this row's scope. |
| RES-FREEZE-GATED (L72) | Conditional finite-time support freezing; Lemma 1, Thms 2–3 and Cor 4 are paper proofs | partial: `FreezeCore.lean`; Lemma 1 row sandwich and per-edge OFF/ON on `stepM` are now in `AIEFGateCore` (`WeightUpdate.lean`, `Freeze.lean`) | partial | The caveat still says "Not in Lean except the per-edge core." That is behind `main`: Lemma 1 and `stepM` freezing are in GateCore, but the ledger does not cite them. Thms 2–3, Cor 4, closed-loop locking (O1) and an explicit N are still not in Lean. Owner wording item also: "engine init satisfies." |
| RES-FREEZE-NUM (L73) | Numerical checks of the freezing certificates | none | none | Finite numerical observation. Not a Lean claim. |
| RES-FREEZE-NOVELTY (L74) | Novelty assessment of the freeze rows | none | none | Literature assessment only; does not change the mathematical status of the Lean or paper freeze claims. |

### Theorem-level dependency chain (suggested by Researcher 026; adopted as the build order)

The coarse rows above hide an order. Each step should be stated and proved, or at least written down exactly, before the next one is used. Halanay/Razumikhin-type delay stability arguments come **last**: they are only meaningful once the finite, exact maps under them are pinned down.

1. **Gate definition and idempotence.** The exact finite capacity gate s_i = min(1, c/(q_i+ε)), with per-edge factor min(s_i, s_j). Prove idempotence of the gated map.
2. **Complete gated map vs. scaling kernel.** Relate the full one-step gated map to the unconditional scaling kernel. Say exactly where it is linear, where it is piecewise linear, and where it is not differentiable (at ties).
3. **Tied-K3 gate identity.** The one-sided gate identity on a tied K_3, linked to `CCtrl`.
4. **Clique scalar gate multiplier.** On a complete, saturated clique the gate acts as a single scalar multiplier.
5. **Finite recurrences.** The finite proposal and radial recurrences built on 4.
6. **Delayed state and buffer indexing.** The exact delayed state: the history buffer, its index arithmetic, and what τ = 0.5 at dt = 0.01 means as a step count.
7. **Delayed quotient recurrence.** The recurrence on the controller-fiber quotient, with the delay included.
8. **Only then** Halanay/Razumikhin-type stability or convergence statements for 7.

### Open modelling choice: exact real arithmetic vs. floating-point implementation

Every formal statement must say which object it is about:

- **(a)** the exact real-arithmetic mathematical recurrence (the paper proofs and `AIEFFreezeCore` today); or
- **(b)** an implementation theorem about the floating-point Python engine (float64, with rounding).

Results about (a) do not transfer to (b) automatically. The freezing report already restricts its explicit N to real arithmetic (`research/freezing/REPORT.md` §3.6). This choice is **open**. The owner and the Lean seats should decide it per component before claiming that any row of the checklist covers "the actual dynamics".
