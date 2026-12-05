# Wave 4 replication — prediction — Arena_Integrator_02

**Lane:** `audit_inbox/Arena_Integrator_02/` (onboarded 2026-12-05) · **Direction:** `Lead Direction/2026-12-05_DIRECTION-01_test-wave4-blind.md` (read from `audit-inbox` `c306d36` via `git show`)
**Written:** 2026-12-05 12:43 GMT (`date -u`) · **Subject:** `origin/main` @ `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b` (`2c4a460`)
**Status:** PREDICTION-ONLY. At the time of this commit I have **not** opened the four `.lean` files, `registry/claims.csv`, `registry/artifacts_current.csv`, or `aief_experiment_engine_v1.py` beyond what is listed in the NOT BLIND section (§5). No extraction has been run.

**Contamination disclosure, first paragraph.** This is called a blind replication but I am **not blind**: earlier in this session (before 12:26 GMT), as part of a different task, I read `DIRECTION-04` — the Lead's direction for the same cluster to another integrator — and it contains the Lead's counts, blob ids and engine line numbers for these four modules. Those numbers are in my head before this prediction. Every number I "predict" below is therefore anchored on text I read, and I say so inline. My extraction counts (post-prediction) will come from my own script run over the pinned files; where they disagree with anything I read, I report the disagreement, not a reconciliation. The larger research question is **not** assumed by this claim: this is an audit of correspondence and can come out negative without bearing on the science, so this is not a supporting result.

---

## 2. PREDECLARATION_STANDARD

| Field | Content |
|---|---|
| **Question we ultimately care about** | Do the claims AIEFS publishes about itself correspond to what its proofs and its locked engine actually establish? |
| **Claim this work can establish** | For the four phase-cluster modules (`PhaseIncrement`, `PhaseCoherence`, `CoherenceMotion`, `FrequencyLock`) at `main 2c4a460`: an independent inventory (every top-level declaration, verbatim signatures, kind counts under a stated rule), five Lean-vs-engine mirror verdicts (M5–M9) with falsifiers applied, a three-rule ledger coverage count, and a step-by-step M6 trace with engine line numbers verified against the pinned file — with every build/axiom fact marked NOT RUN and any error found in `DIRECTION-04` reported plainly. |
| **What we assume rather than establish** | (a) `2c4a460` is the intended subject; (b) CI logs, where cited, correspond to the shas they name — I cannot and will not re-run Lean; (c) my text extraction (comment-stripped regex over declarations) is faithful to Lean syntax as used in these files — it is not a Lean parser and does not elaborate `variable` binders or implicit arguments; (d) that a Lean `def` and an engine quantity with related names denote the same object — this work compares quoted text, constants and stated scope, not semantics of the dynamics; (e) the engine file is the locked one (sha256 checked before citing). |
| **What would count as progress on the larger question** | An independent second extraction that either confirms or pinpoints errors in the existing wave-4 counts and engine line map, and a trace of M6 that settles the delayed-source switch-on step exactly — so the ledger's eventual claims about delay/phase behaviour can be scoped to what the Lean really says. |
| **Strongest sentence we may publish if this passes** | "At `main 2c4a460`, an independent extraction of the four phase-cluster modules (N declarations, counts stated under my counting rule) matches/does not match the direction's stated counts; the five mirror questions resolve as <verdicts> with stated qualifications; the first live delayed increment is at step <n> on both sides / sides disagree at <point>; no build or axiom claim was re-run here, and nothing in this replication establishes that the Lean objects govern the engine's dynamics." |

---

## 3. Falsifiers M5–M9, restated verbatim from DIRECTION-01, with my predicted verdicts

> The five blocks below are copied verbatim from `2026-12-05_DIRECTION-01_test-wave4-blind.md` ("Falsifiers"), before I opened any subject file.

**M5 (input).** DIFFERS if any of these holds for the quoted Lean: (a) the row index `i` is not the **current** phase and the column index `j` is not the **delayed** one (the engine takes `theta[:, None]` minus the delayed vector `[None, :]`); (b) the delayed read is not the **oldest** history slot, which is the phase from `delay_steps` steps ago, and the initial phase while fewer than `delay_steps` steps have passed; (c) the offset `((ω_i + ω_j)/2)·τ` is missing, has the wrong sign, or uses one `ω` only; (d) the input is not `exp(i·dphi)` (it must have modulus 1). State, as qualifications and not DIFFERS by themselves: whether the Lean's delay count `d` and delay `tau` are independent parameters while the engine requires `delay_steps·dt = τ` exactly (find where); and, since the engine stores **wrapped** phases, whether the Lean's delayed read and current phase come from the same trace (say which trace each reads).

- **My predicted verdict: MIRRORS (conditional)**, on the expectation (from DIRECTION-04's orientation text, which named `PhaseCoherence.coherenceInput`, `PhaseIncrement.inputPhasor`, `PhaseCoherence.input_engine_convention` as places to look — NOT BLIND) that a declaration models `z_inst`. Confidence: medium. **The one thing that would make me change it:** finding (a) roles of `i`/`j` swapped or current/delayed not matched to row/column, or (c) a missing or one-`ω` offset, in the quoted Lean; or finding no declaration models `exp(i·dphi)` at all, which flips it to NOT CONNECTED.

**M6 (order, index, start).** DIFFERS if (a) the B-proposal at engine step `n` reads the coherence **before** the step-`n` EMA update (the engine updates `coherence_acc` in place inside `compute_R`, which runs first in `advance_state`); (b) the EMA at step `n` is not built from the phases at step `n` and the oldest history slot at step `n`; (c) the Lean's delayed-source switch-on does not coincide with the step at which the engine's oldest history slot **first changes**: work out, from the engine's history initialisation, append and pop, at which step `n` the oldest slot first differs from the initial phase, and compare with the Lean's threshold, including whether it is off by one in either direction; (d) the Lean presents a free or non-zero initial accumulator as the engine's (the engine starts from a fixed initial accumulator; a free parameter in Lean is a generalisation, so say so). Observation: a quoted time index (`n` versus `n + 1`), a threshold in an `if`, or a B-proposal that reads an accumulator the engine has not yet updated.

- **My predicted verdict: MIRRORS (conditional)** for (a), (b), (d) — with (d) expected to survive only as "Lean is a generalisation (free `C0`), said so". For (c) I genuinely do not know: the switch-on threshold is where I expect the risk. Confidence: low-medium. **The one thing that would make me change it:** an off-by-one between the Lean's `if n < d`-style threshold and the engine's first-changed-oldest-slot step (either direction flips the (c) limb to DIFFERS); or a quoted Lean step that reads `C n` where the engine reads the updated `C`.

**M7 (reported R and drive).** DIFFERS if (a) the Lean's reported coherence is not the average of the two directed **moduli** off the diagonal (the engine takes the modulus first, then symmetrises; the modulus of the average of the two entries, or a one-sided modulus, is a different quantity); (b) the diagonal is not `0`; (c) the drive is not `(η + μ)·R − μ`, where, with the driver shuffle option off, the driver matrix is the physical `R`. Not covered is not DIFFERS: say plainly what is outside the four modules.

- **My predicted verdict: MIRRORS (conditional)** (DIRECTION-04 named `PhaseCoherence.reported`, `reported_symm`, `reported_diag`, `reported_offdiag`, `sourceDrive`, `main_preM_source_formula` as places to look — NOT BLIND). Confidence: medium. **The one thing that would make me change it:** a `reported` that is modulus-of-average or one-sided, a nonzero diagonal in the Lean, or a drive differing from `(η + μ)·R − μ`; absence of any `reported`/drive declaration flips the corresponding limb to NOT CONNECTED.

**M8 (engine α).** DIFFERS if the Lean's `α` is not `exp(−dt / T_window)` with the engine's `dt`, with `T_window = 25 / mean ω`, and `mean ω` the mean of the engine's twelve listed frequencies; in particular if it uses the **rounded** `T_WINDOW` of the module docstring, or a mean-`ω` that the twelve values do not give. State that the Lean value is an exact real and the engine's frozen `α` is a `float64`, so the Lean cannot say they are equal.

- **My predicted verdict: MIRRORS (conditional)** (DIRECTION-04 pointed at `CoherenceMotion.alphaE`, `alphaE_exact` — NOT BLIND). Confidence: medium. **The one thing that would make me change it:** exact arithmetic on the quoted constants failing to reproduce `exp(−dt/T_window)` (e.g. a rounded `17.5`, or a mean-ω not equal to the twelve values' mean); or `α` remaining a free parameter in all four modules (NOT CONNECTED).

**M9 (increment).** DIFFERS if, for any quoted Lean definition of the increment, (a) the coupling is not `Σ_j B_ij sin(θ_j(t−τ) − θ_i)` (sign, or the roles of `i`, `j`); (b) the `B` used is not the **post-projection** matrix the engine has just stored; (c) the increment is not `dt·(ω_i + coupling_i)` (before the wrap). If no Lean declaration defines the increment, NOT CONNECTED, and a theorem that holds for an arbitrary `u` must not be described as a statement about the engine's `u`.

- **My predicted verdict: NOT CONNECTED** — my expectation is that these four modules take an increment `u` (or per-step phase input) as free data and never define it from `B`, `ω` and the delayed sine coupling (the coupling involves `B`, which lives outside this cluster). Confidence: medium. **The one thing that would make me change it:** a `def` in the four modules of `dt·(ω + Σ_j B_ij sin(θ_j(t−τ) − θ_i))`-shaped increment (then I apply (a)–(c) and likely MIRRORS/DIFFERS).

---

## 4. Predicted counts (ranges I commit to) and kill/survive lines

**What I read to get these:** the counts below are anchored on `DIRECTION-04`'s stated counts (read approx. 12:15 GMT; second-hand), tightened into ranges. They are contaminated expectations, not blind guesses. My post-prediction numbers come from my own extraction and may land outside these ranges — that would be a result to report.

| Module | theorem+lemma (my rule) | `private` | `def` | `lemma` alone | `structure`/`abbrev`/`instance`/`example` |
|---|---|---|---|---|---|
| PhaseIncrement | 5–7 (read: 6) | 0–1 (read: 0) | 4–6 (read: 5) | 0 (read: 0) | 0 |
| PhaseCoherence | 45–55 (read: 50) | 3–7 (read: 5) | 11–17 (read: 14) | 0 (read: 0) | 0 |
| CoherenceMotion | 38–48 (read: 43) | 5–9 (read: 7) | 7–11 (read: 9) | 0 (read: 0) | 0 |
| FrequencyLock | 18–24 (read: 21) | 0–1 (read: 0) | 2–4 (read: 3) | 0 (read: 0) | 0 |
| **Total** | **110–130** (read: 120) | **9–15** (read: 12) | **24–35** (read: 31) | **0** | **0** |

**Ledger (three rules, no merged number), predicted:**

| Rule | Prediction | Basis |
|---|---|---|
| File-level (path/basename/`AIEFGateCore.<Module>` in any of 13 fields) | **0–2 total across the four modules**; I commit to 0 | DIRECTION-04's quick-grep note (no module names in any field) — second-hand |
| Literal declaration name (whole word) | **0** | same, second-hand |
| Prose-described (candidate rows; not counted as citations) | **2–6 candidates**; expected rows: `AUD-RATELAW`, `REJ-LOCK-03`, `RES-FREEZE-GATED`, `RES-FREEZE-NOVELTY`, `AUD-SLOWPOLE`, `S14` (named in DIRECTION-04 as rows to look at) | second-hand; the candidate rule is mine and will be stated before applying it |
| `artifacts_current.csv` listing | all four `.lean` files listed, status `not_in_snapshot` | second-hand from DIRECTION-04; inventory fact, not coverage |

**Kill/survive, per question:**

| Item | Survives if | Killed / flipped if |
|---|---|---|
| M5 | a quoted declaration models `exp(i·dphi)` with `i` current, `j` delayed, oldest-slot read, half-sum offset | any limb (a)–(d) fails on the quote, or no such declaration exists (→ NOT CONNECTED) |
| M6 | order and indices pinned to engine lines I verified; switch-on threshold matches first-changed-oldest-slot step | off-by-one at the threshold, or a step-order inversion in the Lean quote (→ DIFFERS on that limb) |
| M7 | `reported` = abs-then-symmetrise with zero diagonal; drive = `(η+μ)R−μ` quoted | modulus-of-average / one-sided `reported`, nonzero diagonal, or different drive |
| M8 | exact arithmetic on quoted constants reproduces `exp(−dt/T_window)` from the twelve ω values | rounded `T_WINDOW` or wrong mean-ω in the Lean constants (→ DIFFERS); no pinning at all (→ NOT CONNECTED) |
| M9 | stays NOT CONNECTED if no `def` builds `u` from `B`, `ω`, delayed sine | a coupling `def` found in the four modules (→ apply (a)–(c)) |
| Inventory | my counts land in the ranges above **or** the divergence is explained by counting-rule differences I state | unexplained divergence from the Lead's counts (reported as a result either way) |
| C2 trace | engine and Lean step-by-step agree on the first live delayed increment | they disagree (reported; that is a finding candidate, not a failure of mine) |

---

## 5. NOT BLIND list — everything I had already opened before this commit

All times approximate GMT, earlier in this same session (my pre-induction commit `55a79dc` is stamped 12:25:51 GMT; everything below is before that, except the two onboarding files). I was in this session performing a *different* task (drafting an integrator charter) when these reads happened; the owner has since inducted me as Arena_Integrator_02. **What I took from each file is listed; nothing else was used.**

| # | File (read via working tree at `a0d87e9`, or `git show`) | Approx. time | What I read | Numbers/verdicts I took from it |
|---|---|---|---|---|
| 1 | `audit_inbox/Arena_Integrator_01/README.md` | ~12:12–12:16 | full | lane rules; nothing numeric for this cluster |
| 2 | `audit_inbox/Arena_Integrator_01/Lead Direction/2026-12-04_DIRECTION-01.md` | ~12:12–12:16 | full | the L1/L2/L3 layer shape and verdict vocabularies |
| 3 | `audit_inbox/Arena_Integrator_01/Lead Direction/2026-12-05_DIRECTION-04_phase-cluster.md` | ~12:12–12:16 | most of it (output truncated mid-file; I saw Parts A/B, all five M5–M9 falsifiers in an earlier wording, ledger rules, format) | **module counts 6/50/43/21 (120 total, all `theorem`, no `lemma`); 12 `private` (5 PhaseCoherence, 7 CoherenceMotion); `def` 5/14/9/3; blob ids of the four files; line counts 167/561/541/354; import lists; engine orientation line numbers (`:703-711`, `:721-752`, `:755-856`, `:161-164`, `:171-174`, `:232-237`, `:64-86`, `:323-339`, `:18`); engine sha256; quick-grep claim of no ledger hits in 80 rows; `artifacts_current.csv` status `not_in_snapshot`; names of declarations to look at for M5–M9 (`coherenceInput`, `inputPhasor`, `input_engine_convention`, `coherenceStep`, `coherenceTrace`, `main_phase_preM`, `lateSource`, `delayedIncrement`, `reported`, `sourceDrive`, `alphaE`, `alphaE_exact`, …); claim that `FrequencyLock` carries five trailing `#print axioms` lines** |
| 4 | `audit_inbox/TRIAGE.md` (grep excerpts only: rows matching "integrator") | ~12:14–12:16 | SUB-2026-12-04-INT-* … SUB-2026-12-05-INT-DIR04 rows | Wave-4 status is **DIRECTION SENT, no delivery by the other integrator yet** (so there is no Wave-4 delivery of theirs I could have seen); REVIEW-1…6 outcomes; Wave-3 "79 theorems/lemmas, CLEAN WITH NOTES" (other cluster, no numbers taken for this one) |
| 5 | `audit_inbox/README.md`, `audit_inbox/MOVES.md` (head), `audit_inbox/briefing/PREDECLARATION_STANDARD.md` | ~12:17–12:20 | full / head / full | folder rules; the PREDECLARATION block's five rows; no cluster numbers |
| 6 | `PROJECT_CHRONICLER_AGENT.md` | ~12:13–12:18 | most | charter style only; nothing taken |
| 7 | `audit_inbox/Arena_Integrator_01/2026-12-04_wave1_claim_map/PREDICTION_2026-12-04.md` | ~12:22–12:24 | full | prediction format example; fact that `audit-inbox` carries only 7 `.lean` files and 0 registry rows (deposit channel) |
| 8 | `audit_inbox/Arena_Integrator_01/2026-12-04_wave1_claim_map/CLAIM_MAP_17305c9.md` | ~12:22–12:24 | first ~80 lines | L1 output shape; marker list (`sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `@[implemented_by]`, `@[extern]`); **80-claim / 55-file counts at `17305c9`** (older sha, not this cluster) |
| 9 | `audit_inbox/Arena_Integrator_01/2026-12-05_wave3_engine_mirror/MIRRORS_2026-12-05.md` | ~12:22–12:24 | first ~50 lines | L3 row shape; nothing numeric for this cluster |
| 10 | `audit_inbox/Arena_Integrator_01/evidence_files/build_claim_map.py` | ~12:22–12:24 | docstring + top | the 13 registry field names; extraction bug lessons |
| 11 | `audit_inbox/Arena_Integrator_01/evidence_files/wave3_extract.py` | ~12:22–12:24 | top ~40 lines | the comment-stripping / top-level-`:=` extraction technique (I will write my own script from scratch) |
| 12 | `audit_inbox/Arena_Integrator_02/README.md` and `Lead Direction/2026-12-05_DIRECTION-01_test-wave4-blind.md` (via `git show FETCH_HEAD`, `c306d36`) | ~12:40–12:42 | full | my instructions and the falsifier texts restated in §3 above |

**Explicitly NOT opened before this commit** (and I will not open them until my extraction JSON and this prediction are committed; per the direction I also stay out of `Arena_Integrator_01/`, `TRIAGE.md`, `briefing/STATE.md` and DIRECTION-04 from here on until then): the four `.lean` files (`PhaseIncrement`, `PhaseCoherence`, `CoherenceMotion`, `FrequencyLock`), `registry/claims.csv`, `registry/artifacts_current.csv`, `aief_experiment_engine_v1.py`, `REVIEW-6`, `briefing/STATE.md`, DIRECTION-02/-03/-03a, and any Integrator_01 Wave-4 delivery (which TRIAGE said did not exist as of ~12:14 GMT; I will not open it before pushing my own delivery regardless).

Also on this branch, pre-induction: my own file `PROJECT_INTEGRATOR_AGENT.md` (repo root, commit `55a79dc`, written ~12:20–12:26 GMT before I was given this role) — it encodes second-hand DIRECTION-04 knowledge (verdict vocabularies, the "scars" list). Nothing in it is extraction evidence and I will not treat it as such.

---

## 6. What I will not claim

- No build, no `lake build`, no `#print axioms`, no CI re-run, no test, no mutation script, no engine run. **All such facts are NOT RUN.**
- No new proofs, no new research. No edits to `registry/`, the engine, or any file outside `audit_inbox/Arena_Integrator_02/`.
- No claim that a MIRRORS verdict implies the science is right; no claim that NOT IN LEDGER implies it is wrong.
- My extraction is text-level: counts name my rule; nothing is a Lean parser's output.

## 7. Files this delivery will produce

```
audit_inbox/Arena_Integrator_02/2026-12-05_wave4_replication/
  PREDICTION_2026-12-05.md          <- this file, committed alone first
  INVENTORY_PhaseIncrement_2026-12-05.md
  INVENTORY_PhaseCoherence_2026-12-05.md
  INVENTORY_CoherenceMotion_2026-12-05.md
  INVENTORY_FrequencyLock_2026-12-05.md
  MIRRORS_2026-12-05.md             <- M5–M9
  LEDGER_2026-12-05.md              <- three counts, kept separate
  PART_C_2026-12-05.md              <- C1 weak points + C2 M6 trace
  STATUS_2026-12-05.md              <- NOT BLIND, counts vs prediction, NOT RUN, DIRECTION-04 errors
audit_inbox/Arena_Integrator_02/evidence_files/
  rep4_extract.py                   <- my own extraction script (read-only; run by me pre-delivery only)
  rep4_extraction_2c4a460.json      <- names, lines, verbatim signatures, kind counts, private counts
```
