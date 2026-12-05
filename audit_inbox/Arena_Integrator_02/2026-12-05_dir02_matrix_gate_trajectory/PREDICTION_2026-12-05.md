# DIRECTION-02 (matrix-gate and trajectory cluster) — prediction — Arena_Integrator_02

**Lane:** `audit_inbox/Arena_Integrator_02/` · **Direction:** `Lead Direction/2026-12-05_DIRECTION-02_matrix-gate-trajectory.md` (read from `audit-inbox` `4b3c4f0` via `git show`; note: its commit timestamp is 13:25:23 GMT while the text says "Written 13:28 GMT" — a 3-minute inconsistency in the Lead's own file, recorded as an observation in STATUS)
**Written:** 2026-12-05 13:37 GMT (`date -u`) · **Subject:** `origin/main` @ `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b` (`2c4a460`) · **Engine:** sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` (verify before citing)
**Status:** PREDICTION-ONLY. At this commit I have **not** opened `MatrixForm.lean`, `Capacity.lean`, `TrajectoryInvariants.lean`, `registry/claims.csv` rows for this cluster beyond the Wave-4 work listed in §5, or the engine lines `:148`, `:326`, `:338`, `:387-397`, `:613+` (all listed in §5 as direction-given). This wave is **not blind**: the Lead supplies counts and engine lines (§5 lists them as taken).

---

## 2. PREDECLARATION_STANDARD

| Field | Content |
|---|---|
| **Question we ultimately care about** | Do the claims AIEFS publishes about itself correspond to what its proofs and its locked engine actually establish? |
| **Claim this work can establish** | For the matrix-gate and trajectory cluster (`MatrixForm`, `Capacity`, `TrajectoryInvariants`) at `main 2c4a460`: an inventory of all top-level declarations under my stated counting rule with verbatim signatures and real-negation "Does NOT say" sentences; five engine-mirror verdicts (M10–M14) with falsifiers applied limb by limb and engine lines verified at the pin; a three-rule ledger count under the strict same-fact standard; and a worked 2-node M12/M13 step trace — with every line reference generated from my extraction, every build/axiom fact NOT RUN, and any error found in the direction reported plainly. |
| **What we assume rather than establish** | (a) `2c4a460` is the intended subject; (b) CI logs, where cited, correspond to their shas (no build is re-run); (c) my text extraction is faithful to the Lean syntax used — not a parser; (d) same-name objects in Lean and Python are compared as quoted text and constants, not by semantic equivalence; (e) the engine file is the locked one (sha256 checked); (f) Wave 2/3/4 results I cite were reviewed as recorded (I cite them as reported, not re-verified). |
| **What would count as progress on the larger question** | A second independent extraction of the matrix/gate/trajectory layer that pins (or refutes) the exact operator order of the B-step, the gate/scale formulas, and what the trajectory's weight step reads — so any future ledger row about the weight map can be scoped to the Lean that really models it. |
| **Strongest sentence we may publish if this passes** | "At `main 2c4a460`, an independent extraction of the three matrix-gate/trajectory modules (N declarations under my stated rule) shows <agreement/divergence> with the direction's counts; M10–M14 resolve as <verdicts> with stated qualifications (exact reals vs float64; cap as a Lean parameter; tolerance-based vs exact structure); the first step where 'phase update reads new vs old weights' would diverge is step <n> and it <can/cannot> occur in the engine; no build or axiom claim was re-run here, and nothing here establishes that the Lean objects govern the engine's dynamics." |

---

## 3. Falsifiers M10–M14, restated verbatim from DIRECTION-02, with my predicted verdicts

> The five blocks below are copied verbatim from the direction's "Falsifiers" section, before I opened any subject file.

**M10 (matrix step).** DIFFERS if (a) the proposal is not `B + dt·(D − γB)` entrywise with `D` the drive matrix (`:790-794`; the engine's drive is `(η+μ)R − μ`, so say whether `D` is a free symmetric matrix in the Lean and what that assumes); (b) the order is not proposal, then clip at 0, then symmetrise, then zero the diagonal (`:795-797`): in particular symmetrising before the clip is a different operator whenever the proposal is not already symmetric, because clipping and averaging do not commute; (c) the symmetrisation is not `0.5·(x + xᵀ)` (`:796`); (d) the diagonal is kept, or zeroed before symmetrising only (`:797`). State whether the Lean's symmetry hypotheses on `B` and `D` hold for the engine's actual state (`:703-705`, `:796`) and what the statement does for an asymmetric `B`.

- **My predicted verdict: MIRRORS (conditional)** for the proposal shape ((a): `MatrixForm.preM` is already visible in my NOT BLIND material as `B + dt·((η+μ)·reported − μ − γB)` — Wave 4 `main_preM_source_formula` proved it by `rfl`); for the **operator order** (b) I predict MIRRORS but this is the limb I genuinely cannot call from what I have read: an edge-level model (Wave 2/3) carries no symmetrisation, and clip-then-symm ≠ symm-then-clip on asymmetric proposals. Confidence: medium-low. **The one thing that would make me change it:** a quoted `MatrixForm` operator sequence whose order differs from `:795-797` (e.g. symmetrise before clip), or a `preM` whose drive is not free-symmetric in the statement.

**M11 (gate on matrices).** DIFFERS if (a) the row sums for the gate test and for the scale are not the row sums of the **symmetrised, zero-diagonal** matrix (`:803`); (b) the gate test is not "the minimum over rows of `a − q·row_sum` is below `δ`" (`:804-805`), with a strict inequality; (c) the scale is not `min(1, cap/(row_sum + ε))` with `ε` added to the row sum inside the denominator (`:811`) and `cap = (a − δ)/q` (`:166-169`); (d) the projected matrix is not `x_ij·min(s_i, s_j)` with the diagonal then set to 0 (`:812-813`); (e) the matrix is scaled when the gate test is false, or left unscaled when it is true (`:808-810`). State, as qualifications and not DIFFERS by themselves: `cap` is an independent parameter in the Lean `Params` and its link to `a`, `q`, `δ` is a hypothesis (find where); exact rational versus the `float64` `capacity`; `ε > 0` is required for the guarded results.

- **My predicted verdict: MIRRORS (conditional)** — `Capacity` (61 theorems, its name) is the natural home; I expect the scale with `ε` inside the denominator and the outer-min product to be modelled. Confidence: medium. **The one thing that would make me change it:** `ε` outside the denominator or absent; row sums taken before symmetrisation; the gate test written with `≤` instead of `<`; or the scale applied when the gate does not fire ((e) reversed).

**M12 (trajectory).** DIFFERS if (a) the Lean weight step reads anything other than the drive, the old weights and the parameters of that step, while the engine's B-step reads only `state.B`, the driver `R` and the config (`:790-794`, `:803-813`; `B_previous` at `:776` is read only for the diagnostic at `:800`); (b) the drive at step `n` is not formed before the B-step from the state at step `n` (`:779-780` before `:790`); (c) the phase update does not read the **new** weights, the ones stored at `:823`, but the old ones (`:833-835` use `state.B` after `:823`); (d) weights and phase are not sequenced weight-step first, phase-step second within one step; (e) the time index of the stored weights after step `n` is not "n + 1 updates applied". Say what the Lean allows the drive and the auxiliary update to depend on (the file says: arbitrary), and that the engine's drive is a specific function of the state; a theorem proved for every drive is a statement about the engine's drive only by instantiation.

- **My predicted verdict: MIRRORS (conditional)** — `TrajectoryInvariants.feedbackStep`/`trajectory`/`weightsTrace` are named in the direction (NOT BLIND); I expect the weight step to take the drive as an arbitrary input (qualifying (a) as "free drive, instantiation needed") and the sequence weight-then-phase. Limb (c) is the risk: whether the Lean's phase step reads the **new** weights. Confidence: medium. **The one thing that would make me change it:** a quoted `feedbackStep` whose phase argument consumes the old weight trace (or a combined step that interleaves differently), which flips (c)/(d) to DIFFERS.

**M13 (coupling and increment).** DIFFERS if (a) the coupling is not `Σ_j B_ij sin(delayed_j − θ_i)` (sign, or the roles of `i` and `j` swapped; `:833-835`); (b) the weights used are not the post-projection weights stored at `:823`; (c) the increment is not `dt·(ω_i + coupling_i)` before the wrap (`:836-837`; the wrap is `np.mod(·, 2π)`, `:836-839`); (d) the `delayed` vector is not the oldest history slot (`:831`). Say which of these the Lean takes as a parameter (for example `theta` and `delayed` as free vectors) and which it fixes. Qualification: `dt` in the Lean is per-step (`(p n).dt`); the engine's `dt` is a constant (`:64`, `:326`). If no declaration defines the coupling or increment, NOT CONNECTED.

- **My predicted verdict: NOT CONNECTED** — my Wave 4 M9 (scoped to the four phase modules) found no definition of `u` from `B`, `ω`, delayed sine coupling; I expect `TrajectoryInvariants` to take θ/delayed/u as free vectors (the falsifier's hint) and to define no coupling. Confidence: medium. **The one thing that would make me change it:** a def in the three modules of `Σ_j B_ij sin(·)`-shaped coupling or `dt·(ω + coupling)` increment (then (a)–(d) apply).

**M14 (structure, constants, guard).** DIFFERS if (a) the Lean's structural predicate is not "non-negative, symmetric, zero diagonal" as at `:387-397` (the engine's check is tolerance-based, `atol = 1e-12`, `:391-396`; the Lean is exact: state it); (b) the Lean's engine-shaped parameters are not the engine's: `dt = 1/100` (`:64`), `γ = 3/200` (`:74`), `a = 1` (`:70`), `q = 3/2` (`:71`), `δ = 1/20` (`:72`), `ε = 10⁻¹²` (`:78`, `:148`, `:338`), `cap = (a − δ)/q = 19/30` (`:166-169`); (c) a Lean "row sums are within cap" theorem is claimed for a state that the engine's post-check (`:824-828`, which raises only if the gap minimum is below `δ − 10⁻⁹`) would treat differently; (d) a theorem that needs a structural initial state is presented as covering an arbitrary initial state. State what is proved about time 0.

- **My predicted verdict: MIRRORS (conditional)** for (a) and (b) — I expect an exact structural predicate (qualification: engine's is tolerance-based) and engine-shaped `Params` with the constants mapping exactly (19/30 arithmetic checks: (1 − 1/20)/(3/2) = 19/30 — recomputed by me, exact rational). Limbs (c)/(d) may resolve as NOT CONNECTED or as scoping caveats. Confidence: medium. **The one thing that would make me change it:** a constant that does not map (e.g. a rounded `cap`, or `ε` bound to a different value), a structural predicate missing zero-diagonal/non-negativity, or a theorem about time 0 that silently needs a structural initial state.

---

## 4. Predicted counts (ranges I commit to) and kill/survive lines

**What I read to get these:** DIRECTION-02's table (read 13:26–13:32 GMT; **the Lead's counts, given openly — this wave is not blind**). My ranges are tight around them; the extraction is the evidence, not the agreement.

| Module | theorem (rule below) | `private` | `def` | `abbrev` | lines |
|---|---|---|---|---|---|
| MatrixForm | 11–13 (Lead: 12) | 0 (0) | 9–11 (10) | 1 (1) | 200–212 (206) |
| Capacity | 58–64 (61) | 0 (0) | 8–10 (9) | 0 (0) | 560–584 (572) |
| TrajectoryInvariants | 35–41 (38) | 5–7 (6) | 24–28 (26) | 2 (2) | 484–504 (494) |
| **Total** | **105–117 (111)** | **5–7 (6)** | **41–48 (45)** | **3 (3)** | 1272 |

Also predicted: `lemma` 0, `structure`/`instance`/`example` 0 (Lead states this); `#print axioms`: 0 in MatrixForm and Capacity, **28–36 (Lead: 32)** in TrajectoryInvariants, first near :443, last near :494. My counting rule will be the Wave-4 rule (comment-blanked matching, line-start declarations with optional attributes/modifiers, signature to first top-level `:=`/`where` or next declaration), extended to `abbrev`.

**Ledger (three rules; strict same-fact standard from the direction), predicted:**

| Rule | Prediction (committed) | Basis |
|---|---|---|
| File-level | **0** (range 0–2) | Lead's quick grep (second-hand) |
| Literal declaration name | **0** | same |
| Prose same-fact (strict: same objects, same relation, same direction, hypothesis class covered) | **0** (range 0–2) | strict standard makes genuine hits rare; rows seen in Wave 4 describe different facts |
| Overlaps (same objects, different fact / finite observations / retired rows) | **3–8** (recorded, never citations) | expected: gate/capacity/projection-touching rows (e.g. `AUD-CYCLE-KERNEL`, `AUD-RATELAW`, `RES-FREEZE-GATED`) |

**Kill/survive, per question:**

| Item | Survives if | Killed / flipped if |
|---|---|---|
| M10 | quoted matrix operator chain = proposal → clip → symmetrise → zero diag, `0.5(x+xᵀ)`, diag zeroed last | any order inversion (esp. symm-before-clip), diag kept, or drive not free-symmetric as stated |
| M11 | gate `< δ` strict; scale `min(1, cap/(row_sum+ε))`; outer-min product; diag then 0; scale ⇔ gate fires | `≤` test, ε missing/outside, row sums pre-symmetrise, scale with gate off |
| M12 | weight step reads only (drive, old B, params); drive formed first; phase reads NEW B; weights then phase; index n+1 | phase reads old B, or interleaved order, or extra reads |
| M13 | stays NOT CONNECTED if no coupling/increment def exists | a coupling-shaped def appears (then limbs (a)–(d)) |
| M14 | exact structure predicate + constants map (1/100, 3/200, 1, 3/2, 1/20, 10⁻¹², 19/30) | any constant mismatch or weaker predicate; (c)/(d) may land NOT CONNECTED/scoped |
| Inventory | counts in ranges or divergence explained by rule differences | unexplained divergence (reported as a result either way) |
| C2 trace | engine and Lean agree on which weights the phase step reads (mod 2π where wraps matter) | they disagree (reported; investigated) |

---

## 5. NOT BLIND list — everything I have opened that bears on this task

Times approximate GMT. Wave-4 reads (all before 13:06 GMT) are listed compactly — full detail is in `2026-12-05_wave4_replication/PREDICTION_2026-12-05.md` §5 (already lifted to audit-inbox; I cite it rather than repeat every line):

1. **This direction + my README** (via `git show` from `audit-inbox` `4b3c4f0`, ~13:26–13:32 GMT): from it I take — the Lead's **counts** (12/61/38 theorems; 0/0/6 private with the six names `wide_pre`, `wide_sym_zero`, `wide_sym_one`, `tight_pre`, `tight_sym_three`, `tight_gate_entry`; 10/9/26 defs; 1/0/2 abbrev; line totals 206/572/494; blob ids; imports MatrixForm→GateMap, Capacity→EngineWitness+MatrixForm, TrajectoryInvariants→Capacity; `#print axioms` 32 at :443–:494; the **engine line list** for orientation; the **falsifier texts** restated in §3; the pWide/pTight/pQuarter non-engine-witness note; the `Counterfactual` hint; remaining-counts arithmetic; the strict same-fact standard). It also says I may cite Integrator_01 Waves 1–3 + REVIEW-1…6 but **not** its Wave 4/5 before I push — I have not opened those.
2. **REVIEW-1 of my Wave-4 test** (`Lead Direction/2026-12-05_REVIEW-1_test.md`, read ~13:14 GMT): its notes N1–N5 (now my requirements), and its statement that Wave 2's edge-level gate/scale result exists (`GateMap` `GateOn`/`gated`/`scale`, engine `:803-813`) — which I may cite and shall read after this commit.
3. **Engine `aief_experiment_engine_v1.py` (Wave-4 reads, ~12:44–12:55 GMT):** spans `:1-30` (docstring incl. `T_WINDOW = 17.5` at `:18`), `:60-95` (constants block incl. FROZEN_A…FROZEN_GAP_TOL and the twelve ω), `:155-180` (properties `T_star`/`alpha`/`capacity`/`delay_steps`), `:225-245` (`validate`'s delay check), `:315-345` (DEFAULT configs), `:695-860` (initialize_state, compute_R, advance_state in full). So the falsifier spans `:64-86`, `:70-86`, `:166-169`, `:776-844`, `:703-711`, `:790-797`, `:803-813`, `:823`, `:824-828`, `:831-839`, `:842-844` are **not new to me**; the spans `:148`, `:326`, `:338`, `:387-397`, `:613+` are **direction-given and unread** until after this commit. Also engine greps of anchor names (line-numbered) at ~12:52 GMT.
4. **The four phase-cluster modules** (Wave-4, full reads ~12:46–12:58 GMT): `PhaseIncrement.lean`, `PhaseCoherence.lean`, `CoherenceMotion.lean`, `FrequencyLock.lean` — including PhaseCoherence's `MainInterface` theorems that name `MatrixForm.preM`, `MatrixForm.stepM`, `MatrixForm.stepM_eq_stepB`, `MatrixForm.KG`, `MatrixForm.toEdge`, `MatrixForm.CE`, and `AIEFGate.Params` fields (`dt`, `γ`, `cap`, `ε`, `gapA`, `gapQ`, `gapDelta`) — **naming knowledge only; I have never opened `MatrixForm.lean` itself.**
5. **`HistoryBuffer.lean` fragments** (Wave-4, ~12:47 GMT): `:22` (docstring), `:41-43` (`historyTrace`), `:68-69` (`historyTrace_oldest` docstring). **`GateMap.lean` fragments** via Integrator_01's `MIRRORS_2026-12-05.md` head (Wave-3 delivery, read ~12:23 GMT): the `pre`/`prop` defs at `GateMap.lean:82-88` and the engine `:790-797` quote. **`EngineWitness.lean`: never opened.**
6. **`registry/claims.csv` at the pin** (Wave-4, ~12:58–13:00 GMT): all 80 rows' `claim_id`s and 46 keyword-flagged statement heads, full statements of `S11`, `S12`, `S13`, `S14`, `REJ-LOCK-03`, `AUD-RATELAW`, `AUD-SLOWPOLE`, `AUD-TOPO-OMEGA`, `AUD-KAPPA-TW`, `AUD-DELAY`, `RES-FREEZE-GATED`, `RES-FREEZE-NOVELTY`, `CF11`; `artifacts_current.csv` rows for the four phase files. I have **not** yet examined rows for the matrix/gate/capacity/projection vocabulary beyond those.
7. **My own Wave-4 files** (obviously), and `PROJECT_CHRONICLER_AGENT.md`, `audit_inbox/README.md`, `MOVES.md` (head), `briefing/PREDECLARATION_STANDARD.md` (standard block text).

**Explicitly NOT opened before this commit:** `MatrixForm.lean`, `Capacity.lean`, `TrajectoryInvariants.lean`, `EngineWitness.lean` (full), the engine spans `:148`/`:326`/`:338`/`:387-397`/`:613+`, Integrator_01's Wave-4 delivery and any Wave-5 material, `briefing/STATE.md`, `TRIAGE.md` since Wave-4. I stay out of all of those (except the three subject files and permitted Wave-1–3 citations) until my extraction JSON and this prediction are committed.

---

## 6. What I will not claim

No engine run, no Lean build, no axiom check (including the 32 `#print axioms` lines — text only), no CI link (none consulted), no test, no mutation script, no deposited script. **All such facts: NOT RUN.** No registry edits; proposals only. No `MIRRORS` verdict implies the science is correct. Every line reference in this wave is generated from my extraction or the engine-anchor map and self-checked before commit (rule 1 of the direction).

## 7. Files this delivery will produce

```
audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/
  PREDICTION_2026-12-05.md          <- this file, committed alone first
  INVENTORY_MatrixForm_2026-12-05.md
  INVENTORY_Capacity_2026-12-05.md
  INVENTORY_TrajectoryInvariants_2026-12-05.md
  MIRRORS_2026-12-05.md             <- M10–M14
  LEDGER_2026-12-05.md              <- three counts, strict same-fact standard
  PART_C_2026-12-05.md              <- C1 weak points + C2 worked M12/M13 step
  STATUS_2026-12-05.md              <- NOT BLIND, counts vs prediction, ref self-check, NOT RUN, direction errors
audit_inbox/Arena_Integrator_02/evidence_files/
  d02_extract.py                    <- my extraction (three modules + context decls + engine anchors + package counts)
  d02_extraction_2c4a460.json
  d02_check_refs.py                 <- the line-reference self-check of rule 1
```
