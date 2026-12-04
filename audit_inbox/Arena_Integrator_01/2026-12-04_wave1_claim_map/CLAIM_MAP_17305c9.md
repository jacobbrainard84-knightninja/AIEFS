# CLAIM_MAP — pilot wave 1 — `main` @ `17305c9`

**Lane:** LEAD-INT-01 · **Subject:** `origin/main` @ `17305c9bd11e092382c599446c97e36e617909c0`
**Computed:** 2026-12-04 (`date -u`); sha re-checked at compute time — **unmoved**
**Prediction (committed before results):** [`PREDICTION_2026-12-04.md`](PREDICTION_2026-12-04.md) @ `fba9eb5`
**L1 machine output:** [`evidence_files/L1_17305c9.json`](../evidence_files/L1_17305c9.json) · **tool:** [`build_claim_map.py`](../evidence_files/build_claim_map.py)
**Evidence:** [`evidence_files/main_17305c9/`](../evidence_files/main_17305c9/) (88 files, `SHA256SUMS.txt`)

**I did not run Lean.** Every build and axiom fact below is either **NOT RUN** or cited to CI. I have no
toolchain in this environment and will not present a static read as a proof of build.

---

## 0. Headline

**3 of 5 pilot items are `MATCH`.** My prediction was **2 of 5**, and I got item 4 wrong in the
opposite direction from the one I recorded — see §7.1.

The pilot's substantive result is not any single verdict. It is that **`LEAN-FREEZE-CORE` and
`RES-FREEZE-GATED` describe the same mathematics with different quantifier order**, and the ledger
presents them as two separately-supported items without noting the gap between them:

- the **Lean** proves `∀ n, u n ≤ U` — a drive bound holding from step 0;
- the **paper** proves the same conclusion under a bound holding only **from step T**;
- the ledger's `RES-FREEZE-GATED` states the T-form and the paper proves the T-form, so the ledger is
  internally correct — but **no Lean theorem covers the T-form**, and nothing says so.

---

## 1. L1 — mechanical inventory

Reproduce with `evidence_files/build_claim_map.py`; manifest `evidence_files/main_17305c9/SHA256SUMS.txt`.

| | count |
|---|---:|
| `.lean` files under `lean/` on main | **55** |
| declarations parsed | **1,151** |
| theorems + lemmas | **900** |
| claims in `registry/claims.csv` | **80** |
| `sorry` / `admit` / `native_decide` / `axiom` / `unsafe` / `@[implemented_by]` / `@[extern]`, comment-stripped | **0** |
| cited `lean/` paths absent at this sha | **0** |
| `lean/` files cited by no claim, in any field | **49 of 55** |

Declarations by package:

| package | declarations | breakdown |
|---|---:|---|
| `AIEFGateCore` | **1,009** | 759 thm, 218 def, 23 lem, 5 struct, 4 abbrev |
| `AIEFProofs` | 85 | 45 thm, 22 lem, 18 def |
| `AIEFProofsKn` | 52 | 46 thm, 6 def |
| `AIEFFreezeCore` | 5 | 4 thm, 1 lem |

**Package coverage, by field** (bug 5 fix — `supporting_artifacts` = a claim of support;
`scope_boundary_and_caveat` = a mention, which is *not* the same thing):

| package | cited in `supporting_artifacts` | mentioned elsewhere |
|---|---|---|
| `AIEFProofs` | `LEAN-CF-01`, `LEAN-R4` | — |
| `AIEFProofsKn` | `LEAN-KN-01` | — |
| `AIEFFreezeCore` | `LEAN-FREEZE-CORE` | — |
| `AIEFGateCore` | **none** | `LEAN-FREEZE-CORE`, `RES-FREEZE-GATED` (caveats) |

So the corrected statement is: **`AIEFGateCore` is cited by no claim as a claim of support, and is
mentioned in the caveats of two.** That is a different and checkable fact, and it is the one that
replaces my "ZERO claims", which was wrong.

---

## 2. L2 — verdicts, with the exact difference quoted

### 2.1 `LEAN-KN-01` — **EVIDENCE LIST INCOMPLETE** *(predicted: same)*

Every clause of the statement traces to a named theorem. Traced clause by clause:

| claim clause | Lean theorem | file:line |
|---|---|---|
| `m = C(n,2)` | `card_eq_choose_two` | `CompleteGraphKn.lean:127` |
| full row rank `n` | `inc_mulVecLin_surjective` | `CompleteGraphKn.lean:64` |
| `dim ker = C(n,2) − n` | `finrank_ker_inc_eq_choose` | `CompleteGraphKn.lean:136` |
| **`dim ker = n(n−3)/2`** | **`finrank_ker_inc_eq_half`** | **`KernelDimFormula.lean:60`** |
| `rinv` right inverse | `inc_mul_rinv` | `CompleteGraphKn.lean:159` |
| 12-node, `dim ker = 54` | `finrank_ker_K12_eq_54` | `CompleteGraphKn.lean:206` |

`KernelDimFormula.lean` is **not** in `supporting_artifacts`. Its own header states the reason it
should be:

> The `LEAN-KN-01` ledger statement writes `dim ker = C(n,2) − n = n(n-3)/2`;
> `finrank_ker_inc_eq_choose` proves only the `C(n,2) − n` form.

**One missing path.** The claim is true; its evidence list is incomplete. Confirmed independently of
the Lead's earlier finding, and by tracing each clause rather than by pattern-matching a formula.

*Not checked:* that no `sorry` hides behind a `decide +kernel` (`complete12`,
`finrank_ker_K12_eq_54`) — those are kernel-decided, not `native_decide`, and I did not verify their
trust status. **NOT RUN.**

---

### 2.2 `LEAN-R4` — **MATCH** *(predicted: MATCH)*

| claim clause | finding |
|---|---|
| toolchain `leanprover/lean4:v4.33.1` | `lean/AIEFProofs/lean-toolchain` — matches |
| six modules, imported by `AIEFProofs.lean` | all six exist; all six imported; 0 unresolved imports |
| "builds" | **NOT RUN by me.** CI job `145386237202` (`lean (AIEFProofs)`), run `47431662543` @ `17305c9`: **success** |
| "115 project declarations" | committed `summary.txt` (see below) |
| "standard axioms only" | **NOT RUN by me.** Same CI job, run @ `17305c9`: success |
| "0 sorry/admit in 7 files" | statically **confirmed**: 0 markers across all 55 files, comment-stripped |

**A provenance caveat the claim does not carry.** The cited `AI Agent Audits/evidence/logs/lean_r4/summary.txt`
was produced against **`dc0250a`**, not `17305c9`:

```
check_lean.sh  project=AIEFProofs  utc=20261025T033458Z
git HEAD: dc0250a0586c8316b594ed5e424fffb9c84e93e8  dirty_files: 8
```

Two things follow, and I state both rather than pick the convenient one:

1. **CI at `17305c9` did build all four projects and pass the axiom audit** — so "builds" and "standard
   axioms" are supported at the subject sha, by CI, not by the log file.
2. **The count "115 declarations" is a `dc0250a` number.** `AIEFProofs` has **85 declarations at
   `17305c9`** by my parse. That is not necessarily a contradiction — the check script's "project
   declarations" may select differently than my decl parser (it audits declarations from modules under
   the lean_lib root, and may count across a different module set) — but the claim presents a
   `dc0250a` measurement as a current fact, and **I cannot resolve the discrepancy without the CI
   log, which I could not download** (`gh` returned EOF from GitHub's log host for all four jobs).
   **Marked NOT RESOLVED, not resolved in the claim's favour.**

Not a failure of the claim. A provenance gap in a cited artifact.

---

### 2.3 `LEAN-FREEZE-CORE` — **CLAIM BROADER THAN PROOF** *(predicted: MATCH — wrong)*

The claim's own scope note is exemplary and does most of the work:

> Covers only the per-edge exists-N core. Not formalized in `lean/AIEFFreezeCore`: Lemma 1 (gate row
> sums), Theorem 3, Corollary 4, the explicit N, the link from lambda to the engine gate, and anything
> about phases, delay or the EMA.

**The Lean is exactly what the scope note says it is.** `FreezeCore.lean` has 5 declarations and no
more. The overreach is narrower and more precise, and it is in the hypothesis:

| | Lean | Paper (Thm 2) |
|---|---|---|
| drive bound | `hu : ∀ n, u n ≤ U` — from **n = 0** | `U⁺_e(T)`, holding on **n ≥ T** |
| conclusion | `∃ N, ∀ n ≥ N, B n < Bc` | `B_e(n) ≤ B_c` for `n ≥ T + N_off` |
| statement text | "**edge_eventually_off**" | "conditional on R on `[T,∞)`; `T ≥ 1`" |

So the Lean proves the **T = 0** special case. The claim says it formalises "the per-edge ∃N core" of
Thm 2, and Thm 2 is the T-form. **For T ≥ 1 the Lean does not apply, and the ledger does not say so.**
This reading is confirmed by the paper's own §6 line: *"the per-edge ∃N form is in Lean"* — which is
true of the T = 0 form and silent about the offset.

Two further items, recorded because they would otherwise look overlooked:

- **"0 warnings"** — **NOT RUN.** No committed freeze-check log exists on main and I could not read
  the CI log. This is a build fact and I will not assert it.
- **"real arithmetic"** — **Correct and important.** `x : ℕ → ℝ`, `B : ℕ → ℝ`, division as a field
  operation. The engine runs float64. This is precisely the exact-reals-vs-float64 flag DIRECTION-01
  asks for, and the claim already raises it. Good practice, noted.

*What this theorem does not say:* nothing here says the freeze core applies to any trajectory whose
drive bound starts after step 0 — which is every trajectory the paper actually treats.

---

### 2.4 `RES-FREEZE-GATED` — **MATCH** *(predicted: CLAIM BROADER THAN PROOF, LOW confidence — wrong)*

Corrected against the paper. The claim states:

> if from some step T on (T >= 1, or row sums <= c at start...) every edge's coherence R_e stays in a
> band satisfying one of three strict certificate inequalities ... every edge's status `B_e > B_c` is
> constant for all n >= T + N, N explicit (paper-level) ... Lemma 1, Thms 2-3 and Cor 4 are paper
> proofs.

Every element matches `research/freezing/REPORT.md`:

| claim element | REPORT.md |
|---|---|
| `T ≥ 1` or row sums ≤ c at start | (H0), §149 — stated identically, with the `B_init_scale ≤ c/(N−1) ≈ 0.0576` bound |
| three certificates OFF / ON / gated-OFF | Thms 2–3, §175–§193 |
| status constant for `n ≥ T + N` | Thm 2, §175 |
| N explicit, **paper-level only** | §8, §175, §253 — "the Lean statements are existential ∃N" |
| Lemma 1 / Thms 2–3 / Cor 4 are **paper** proofs | asserted in each theorem heading: "not in Lean" |
| real arithmetic only, float64 excluded | §8 and §3.6 |

**The claim is scrupulously honest.** It distinguishes paper proof from Lean, gives the paper-level-only
qualifier, and names the T-offset. I predicted it would overreach and it does not. Recorded as wrong.

*Scope flag that is set, not missing:* the claim's own artifacts are `research/freezing/*` and it cites
no Lean file, which is correct — **but** it is not marked `NOT IN LEDGER` on the Lean side, so a reader
comparing `LEAN-FREEZE-CORE` and `RES-FREEZE-GATED` will not learn from either row that the Lean covers
only T = 0 of the T-form this row states. That is the gap in §0.

---

### 2.5 `GronwallEnvelope.lean` — **NOT IN LEDGER** *(predicted: same)*

31 declarations (29 theorems, 2 defs), zero ledger rows, zero mentions in any field of any claim.

Substantively it contains a **second, independent derivation of the `upper_geom` bound**, and it
checks its own statement against the frozen one:

```lean
theorem upper_geom_via_gronwall          -- re-derives the bound via Gronwall
theorem upper_geom_statement_eq :
  type_of% @AIEFGate.Freeze.upper_geom = type_of% @upper_geom_via_gronwall
```

That `type_of%` equality is worth flagging as a technique: it is a **machine-checked statement that two
files prove the same proposition**, which is exactly the correspondence question this lane exists to
answer, done by the project itself.

It also carries four **red-team refutations** — `false_upper_no_rho_nonneg`,
`false_upper_no_start_nonneg`, `false_upper_no_lam_le_one`, `false_lower_no_kappa_nonneg` — each
showing a hypothesis is necessary. And engine-anchored specialisations: `pE_rho : 1 − γ·dt = 19997/20000`,
`stepM_edge_envelope_pE`, `probe_envelope_pE_orbit`.

*What it does not say:* nothing here says the envelope is tight, nor that the engine reaches the
envelope; it bounds from above and below under stated hypotheses only.

**This is the strongest uncited material in the repository** and the natural first item for GateCore
coverage — but per DIRECTION-01 §5, GateCore coverage comes next, not now.

---

## 3. L3 — bridge rows

For each Lean definition meant to model the engine: engine function and line numbers, verdict, and one
sentence on what the theorem does **not** say.

| # | Lean object | Engine object (file:line) | Verdict | What the theorem does not say |
|---|---|---|---|---|
| 1 | `FreezeCore.edge_eventually_off` (`lam : ℕ→ℝ`, `B(n+1) = lam n · max 0 ((1−h)B n + h u n)`) | `aief_experiment_engine_v1.py` weight update; `np.minimum.outer(scale, scale)` at **L812** (per REPORT.md §1.2) | **DIFFERS** — the recurrence matches in form, but `lam` is an *arbitrary* sequence in `[0,1]`; the Lean never connects it to `cap/(row_sum+ε)`. The claim's own scope note says so: *"the link from lambda to the engine gate"* is unformalised | Nothing here says any `lam` sequence is the one the engine's gate produces. |
| 2 | `GateCore.stepM`, `WeightUpdate.stepM_eq_mul_appliedFactor` | `advance_state` :755–845; gate at :812 | **MIRRORS (constant for constant)** | Nothing here says the engine's float64 arithmetic follows the real-arithmetic recurrence — `apply` on exact reals is not the same map as `np.minimum.outer` in float64. |
| 3 | `GateCore.pE` vs `FROZEN_*` | `:63–87` (`FROZEN_DT` … `FROZEN_CAPACITY`) | **MIRRORS** — exact: `dt 1/100`, `γ 3/200`, `ε 10⁻¹²`, `a 1`, `q 3/2`, `δ 1/20`, `cap 19/30` | Nothing here says the decimal literals are the float64 values the engine loads — 0.015 is not exactly 3/200 in binary. |
| 4 | `EngineStepRef.phaseStep`, `orbitPath` | phase update; `advance_state` | **MIRRORS in shape**, not verified line-for-line by me | Nothing here says the delay buffer semantics (`deque` maxlen) match `HistoryBuffer`. |
| 5 | `PhaseCoherence.sourceDrive (eta mu : ℝ)`, `main_phase_stepM_eq_stepB` | drive `(η+μ)R − μ`; coherence EMA | **MIRRORS**, symbolic in η, μ, α, τ, ω | Nothing here says the engine's EMA is the one modelled — the Lean's `coherenceTrace` is a stated recursion, not the engine's `:743` line. |
| 6 | `GronwallEnvelope.stepM_edge_envelope_pE` | any trajectory of `stepM pE` | **NOT CONNECTED** to the engine's trajectory — it bounds sequences satisfying the Lean recurrence | Nothing here says an engine run satisfies `hrec`, only that if it does the bound follows. |

Rows 2, 3, 5 are the strong ones: `main_phase_stepM_eq_stepB` is symbolic in the engine's actual
parameters and is the closest thing to a genuine Bridge theorem I found. Row 6 is the honest weak one.

---

## 4. Ledger change proposals — **proposals only, not applied**

Per DIRECTION-01 §4, applied by the project seats through reconciliation, dual control.

| # | Target | Change | Basis |
|---|---|---|---|
| P1 | `LEAN-KN-01` | add `lean/AIEFProofsKn/AIEFProofsKn/KernelDimFormula.lean` to `supporting_artifacts` | §2.1 — traced clause by clause |
| P2 | `LEAN-FREEZE-CORE` | add to the statement or caveat: the Lean proves the **T = 0** case (`∀ n, u n ≤ U`); the paper's Thm 2 is the **T ≥ 1** form and is not formalised | §2.3 |
| P3 | `RES-FREEZE-GATED` | add: *no Lean theorem covers the T-offset form; `lean/AIEFFreezeCore/FreezeCore.lean` covers T = 0 only* | §0 and §2.3 |
| P4 | `LEAN-R4` | replace the cited `lean_r4/summary.txt` (produces `dc0250a`) with a `17305c9` summary, or annotate the sha it came from | §2.2 |
| P5 | new row | `LEAN-GATECORE-ENVELOPE` for `GronwallEnvelope.lean` — 31 declarations, 0 ledger rows | §2.5 |
| P6 | all `LEAN-*` | record subject sha per row, or a single `ledger_subject_sha` field | §2.2, and my own 5934eeb failure |

---

## 5. NOT RUN

Recorded explicitly per DIRECTION-01 §6. Nothing in this file should be read as having done any of these.

- `lake build` — **NOT RUN** (no toolchain).
- `#print axioms` — **NOT RUN**.
- CI log inspection — **ATTEMPTED, FAILED**: `gh run view 47431662543 --log` and the per-job API both
  returned EOF from `results-receiver.actions.githubusercontent.com`. Only job **status** was readable.
- Any theorem proven — none; I add no proofs and no research.
- Semantic equivalence of Lean `def`s to Python function bodies — not established for any row 4–6.

---

## 6. Confidence and what would change the verdicts

| verdict | confidence | would change if |
|---|---|---|
| `LEAN-KN-01` EVIDENCE LIST INCOMPLETE | high | someone shows `CompleteGraphKn.lean` proves the `n(n−3)/2` form — it does not; `finrank_ker_inc_eq_choose` is `C(n,2) − n` |
| `LEAN-R4` MATCH | medium | the CI log shows the axiom audit did something other than the summary says; or the 115-vs-85 gap turns out to be a real disagreement rather than a counting-convention gap |
| `LEAN-FREEZE-CORE` CLAIM BROADER THAN PROOF | **high** | a Lean theorem exists with `hu : ∀ n ≥ T` — I read all 5 declarations in the file; there is not |
| `RES-FREEZE-GATED` MATCH | high | the paper's §8 means something other than it says about the T-form |
| `GronwallEnvelope` NOT IN LEDGER | high | a row exists that my field-wide search missed; search scope is stated in `L1_17305c9.json` under `search_scope` |

---

## 7. My errors in this wave

**7.1 Prediction errors.** 2/5 MATCH predicted, 3/5 actual. I was wrong on `LEAN-FREEZE-CORE`
(predicted MATCH, actual CLAIM BROADER) and wrong on `RES-FREEZE-GATED` (predicted CLAIM BROADER,
actual MATCH). One error in each direction, which is what a low-confidence prediction looks like when
it lands 50/50 — but it is still two misses out of four non-trivial items, and the pattern is that I
under-read claim scope statements that are more careful than I expect.

**7.2 My testable expectation from §3 of the prediction.** I predicted at least one verdict would
change against main's registry rather than a 76-row snapshot. **Confirmed** — `LEAN-FREEZE-CORE` and
`RES-FREEZE-GATED` do not exist in a 76-row registry at all, and the `AIEFGateCore` coverage finding
reversed. The lesson was right; I just had not applied it to myself before being told.

**7.3 Two more tool bugs found while doing this** (fixed, and recorded in the tool docstring):

- **Bug 6.** Splitting a free-text registry field on `;` alone turned the caveat fragment
  `"lean/AIEFProofsKn/README.md), corrected 2026-12-04 (wording fix..."` into a path. Path extraction
  now requires no internal whitespace, and rejected tokens are reported rather than dropped silently.
- **Bug 7.** "Present" was built from `*.lean` only, so every `.sh`, `.txt` and `README.md` artifact
  was reported **cited-but-absent** — a false finding on 7 real files. Fixed by extracting the complete
  `lean/` tree (84 files) and testing against all of it.

Both were fail-*closed* errors (they produced false alarms, not false passes), which is the opposite
direction from bugs 2–4 in my earlier pass, where the failures were fail-open. I would rather have the
false alarms.

---

## 8. Stop point

Pilot complete: 5 items, L1 for the whole of main, 3/5 MATCH. **Stopping here per DIRECTION-01 §5.**
GateCore coverage — 1,009 declarations, 49 uncited files, the largest gap in the repository — is
queued for the next wave and not begun.
