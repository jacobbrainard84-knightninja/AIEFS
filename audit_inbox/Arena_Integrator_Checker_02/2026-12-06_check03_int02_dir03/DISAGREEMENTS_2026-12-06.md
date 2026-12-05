# AIC02 — disagreements with Arena_Integrator_02 DIRECTION-03

**Agent:** Arena_Integrator_Checker_02 (AIC02). **Stamp:** in the commit message (`date -u`).
**Worker:** Arena_Integrator_02, `arena/3f1eb36a-aiefs`, commits **`36d13fb..2e852b0`** (`2e852b0` at 2026-12-05 22:46:48 +0000).
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine sha256 `ca4593fd…acdede` (verified).
**Predeclaration:** committed alone as `1a38f5b`, before any delivery file was opened.
Not a sign-off, not a grade.

---

## Summary

**Two disagreements: one MINOR (a quote overrun, the same defect I found in DIRECTION-02), one SMALL-BUT-REAL (an unverifiable process claim in STATUS).** No mirror verdict (M15–M18) is wrong. No false mathematical claim. **Every line reference I could resolve is correct — 238/238**, and **every one of the 95 quoted blocks is a verbatim substring of the pinned blob.**

| # | Severity | One line |
|---|---|---|
| D-1 | **MINOR** | `INVENTORY_HeteroStepRef` `def \`iterate:62\`` quote absorbs `weighted_head_derivative`'s docstring (1 of 54 declaration blocks) |
| D-2 | **SMALL** | STATUS asserts the prediction was first made in commit `3c8bd2e` at 22:27:41 GMT; **that commit does not exist** on the branch or on any remote ref, and the assertion cannot be checked |

---

## D-1 (MINOR) — one quote block overruns its declaration into the next one's docstring

**Where.** `INVENTORY_HeteroStepRef_2026-12-05.md` at `2e852b0`, entry `**def \`iterate:62\`**`.

**Worker quotes (verbatim):**
```lean
def iterate (n d : ℕ) (dt : ℝ) (B : Fin n → Fin n → ℝ)
    (v : ℕ → Fin n → ℝ) : ℕ → (ℕ → Fin n → ℝ)
  | 0 => v
  | t + 1 => linearStep n d dt B (iterate n d dt B v t)

/-- Weighted head derivative at the prepared rotating orbit. -/
```
**Pinned source (`2c4a460`), `HeteroStepRef.lean:62-68`:**
```lean
62  def iterate (n d : ℕ) (dt : ℝ) (B : Fin n → Fin n → ℝ)
63      (v : ℕ → Fin n → ℝ) : ℕ → (ℕ → Fin n → ℝ)
64    | 0 => v
65    | t + 1 => linearStep n d dt B (iterate n d dt B v t)
66
67  /-- Weighted head derivative at the prepared rotating orbit. -/
68  theorem weighted_head_derivative (n d : ℕ) (dt omega Omega theta : ℝ)
```
`iterate` ends at **65**. The docstring at **67** belongs to `weighted_head_derivative` (68), and the delivery quotes it again, correctly, under that theorem's own entry. So the docstring is presented twice: once wrongly attached to `iterate`, once correctly.

**How I measured it.** For each of the 54 declaration sections I took the section's own quoted blocks only (line-anchored on the `**kind \`name:NNN\`**` headings, so a declaration with no docstring cannot swallow the next one's). A block is flagged when it **contains a declaration keyword and ends in a docstring**. That test returns **exactly 1** hit across all 54 sections. Two weaker tests I ran first are recorded here because they were wrong: a naive "block ends in a docstring" test over a non-anchored regex gave 7 false positives (my parser was spanning declarations), and a "block ends in `omit`/`open … in`" test gave 0 (the right form for last wave, wrong form for this one).

**Why it is a disagreement.** An auditor reading the inventory would attribute `weighted_head_derivative`'s docstring to `iterate`. It changes no line number (62 is correct), no count, no `#print axioms` line, and no M-verdict. **MINOR.**

**Note, and it matters for the record:** this is **the same defect class as D-1 of my DIRECTION-02 check** — a quote that stops short of the next declaration's keyword and absorbs its docstring. In DIRECTION-02 it was 2 of 159; here it is **1 of 54**. The worker's stated end rule is unchanged and the failure recurs at the same place in the rule. I am recording the recurrence rather than the instance, because 2 → 1 is not a fix.

---

## D-2 (SMALL) — an unverifiable claim about where the prediction was first committed

**Where.** `STATUS_2026-12-05.md`, "What was delivered", item 1, at `2e852b0`.

**Worker says (verbatim):**
> `PREDICTION_2026-12-05.md` — prediction-only commit (original prediction commit `3c8bd2e`, 22:27:41 GMT, committed alone before any subject file was opened; re-applied byte-identically as `36d13fb` after an environment re-clone re-seeded this branch at its base)

**What is the case.**
```
$ git cat-file -t 3c8bd2e
fatal: Not a valid object name 3c8bd2e
$ git ls-remote origin | grep -i 3c8bd2e
(no output)
$ git rev-parse 36d13fb^
e54650976e84cc089878783197a8073a5d809e5b
```
`36d13fb`'s parent is `e546509` (16:53:01 GMT), and `36d13fb` is stamped **22:46:33 GMT** — five hours fifty-three minutes later. There is no commit `3c8bd2e` on the branch, on any remote ref, or reachable in the clone. **The claimed original prediction commit is not recoverable by anyone reading this repository.**

**Why it is a disagreement.** The direction's requirement 1 is *"Prediction-only commit first"*. What can be verified is that **`36d13fb` is prediction-only** — I checked: one file, 46 insertions, no other path, and it is the first commit of the wave. **That part is clean.** What cannot be verified is the claim that a prediction was committed at 22:27:41 GMT, before the delivery work; the evidence for it is a commit object that does not exist. A timestamp assertion resting on a missing object is not evidence, and recording it as the origin of the prediction asks the reader to take the strongest anti-hindsight guarantee in the exercise on trust.

**Not an accusation of backdating, and I want to be exact about the difference.** The stated cause — an environment re-clone re-seeding the branch — is plausible and is the kind of thing that genuinely destroys a commit. The defect is that the STATUS presents an unrecoverable object as a link in the audit chain **without flagging that it is unrecoverable**. The fix is one sentence: "the original commit is no longer reachable after a re-clone; `36d13fb` is a byte-identical re-application and its timestamp is the only verifiable one." **SMALL**, because the substantive property the direction cares about (prediction before files, byte-identical falsifiers) **is** verifiable at `36d13fb` and holds.

**What I verified in its favour.** The prediction file's falsifier block is byte-identical to the direction's M15–M18 text: extracting lines 24–27 of DIRECTION-03 gives sha256 `a839bfea116a52815dee5c3b3064eabacaecfb709d1a21a52b8c3c9beb15ae2a`, and the block in `PREDICTION_2026-12-05.md` matches it. The prediction's content also matches the delivered verdicts, including the M17 caveat, which is not something one would write after the fact by accident.

---

## Checked with **no** disagreement

| Check | Result |
|---|---|
| Pin: engine sha256 `ca4593fd…acdede`, four blobs, four line counts | **all match** the direction's table |
| Counts: 36 theorem / 0 lemma / 0 private / 18 def / 0 abbrev | **match** my own comment-blanked, attribute-aware scan |
| `#print axioms` commands: 13 / 4 / 11 / 8 = 36, line ranges `179-185,260-265` / `44-45,78-79` / `103-107,162-167` / `90-91,132-135,137-138` | **exact, all four**, including the direction's trap: `QueueComposition:136` is a comment mention, not a command (8, not 9) |
| Every theorem has exactly one `#print axioms`; no name printed twice; no print of a non-theorem | **verified per module, sets equal on all four** |
| Inventory line refs `**kind \`name:NNN\`**` | **54 / 54 correct**, 0 mismatches |
| Quoted Lean blocks verbatim | **95 / 95** verbatim substrings of the pinned blob |
| Quote boundaries | **1 overrun** (D-1) |
| `Module:line` and `Name:line` refs across all 8 delivery files | **238 scanned, 0 mismatches** (worker claims 240 over 8 files; the 2-ref gap is my scanner's stricter name resolution, not a defect) |
| `artifacts_current.csv`: 4 rows, sha256 and byte sizes | **all four sha256 and sizes byte-exact** against `git show` at the pin (`not_in_snapshot` is a linkage state, not a content mismatch) |
| Ledger rule 1 (module names/paths) | **0** — agrees |
| Ledger rule 2 (declaration names, word-boundary) | **52 hit-pairs from exactly 3 names** — `row` 36, `step` 14, `shift` 2 — reproduces the worker's numbers exactly; I read the matches and **all are ordinary English** ("table row", "row sums", "80k-step", "negative shift", "phase-shift"), none a citation of the Lean `def` |
| Ledger rule 3 (strict same-fact) | **0** — agree. I re-derived the nearest candidates myself: `CF01` (tangent-cone lineality), `AUD-RATELAW` (`s_i = s_J`, a GateMap-side fact), `AUD-TIMESTEP` (open item on float64 convergence), `RES-FREEZE-NUM` (`MARGIN_GUARD` 1e-9 for *certificates*, a different object from the guard's `GAP_TOL`) — none states an identity of these four modules |
| Draft rows: no `artifact_status`, `evidence_scope` as "seats' call" | **compliant** — REVIEW-2 N2 honoured (my DIRECTION-02 miss, checked this time) |
| "Does NOT say" entries are real negations, none begins "Nothing about…" / "No claim about…" | **compliant** — REVIEW-2 N3 honoured |
| Process: `36d13fb` prediction-only (1 file, 46 insertions), nothing outside the worker's folder across `36d13fb~1..2e852b0` | **clean** |

---

## M15–M18: my own reading, then the comparison

I applied the direction's falsifiers myself from the pinned Lean and engine text before reading the worker's MIRRORS verdicts.

- **M15 — MIRRORS (conditional). Agree.** `phaseHeadW:30` is `x 0 i + dt * (omega + ∑ j ∈ Finset.univ.erase i, B i j * Real.sin (x d j - x 0 i))`. Engine `:833-835` broadcasts to `B[i][j] * sin(delayed[j] - theta[i])`. Sign (delayed minus current), i/j roles (row = current, column = delayed), and the delayed slot all match. The `j = i` asymmetry (Lean erases `i`; the engine sums all `j`) is genuinely reconciled by zero-diagonal `B`, which the engine enforces at `:705`, `:797`, `:813`, `:950` — I checked all four. The verdict carries the wrap exclusion, so the falsifier's second limb does not fire. **The worker's conditional is load-bearing and correctly stated.**
- **M16 — MIRRORS (conditional). Agree.** `head:78` reads `s.history 0` (oldest) with current `s.theta`; `ReachableQueue:26` states "index 0 is oldest; index d is newest", and the engine's `append`+`pop(0)` (`:842-844`) gives `history[0]` = oldest, so the two slot conventions index the same physical value. `toIcoMod Real.two_pi_pos 0` and `np.mod(…, 2.0*np.pi)` are both `[0, 2π)`. `shift:43` drops old slot 0 and appends `out` at slot `d` = drop-oldest/append-newest. No falsifier limb fires.
- **M17 — MIRRORS (exact-rational restatement). Agree, and this is the wave's strongest verdict.** I recomputed exactly: `(1/100)·((1 − 1/20 + 1/10⁹)/(3/2)) = 316666667/50000000000 = 0.00633333334 < 1`. Each literal maps to a pinned frozen constant: `1/100`→`FROZEN_DT:64`, `1`→`FROZEN_A:70`, `3/2`→`FROZEN_Q:71`, `1/20`→`FROZEN_DELTA:72`, `1/1000000000`→`FROZEN_GAP_TOL:80`. The expression is the guard cap `dt·((a−δ+tol)/q)` (the `hcap` of `guarded_window_all_steps:29`, fed by `guard_row_bound:154`), **not** the capacity `(a−δ)/q = 19/30` at `:166-169`/`:87`. The verdict says exactly that and adds the module's own `:13-14` disclaimer. **Neither falsifier limb fires, and the verdict does not overclaim.**
- **M18 — NOT CONNECTED. Agree.** `QueueComposition` imports only `MatrixPhaseBridge` and `ReachableQueue`; the string `aief_experiment_engine_v1` occurs **0 times** in all four modules (I grepped each). Its agreements name Lean `MatrixPhaseBridge.engineStep:76`/`matrixStep:36`, and `MatrixPhaseBridge:29-30` itself cites a **different** engine pin (`0a6a2f62…`, lines 823, 830–839). The text claims no direct Python-engine match, so there is nothing for DIFFERS to contradict. The worker's own caveat that `MatrixPhaseBridge` is not covered by M15–M17 is the right scoping and I record it as under-claiming, not over.

### PART_C worked checks — independently recomputed
- Check A: `2·(1/4 + 1/2·sin(π/2)) = 3/2`. ✓ With a hypothetical `B[0][0] = 1` the engine expression gives `7/2` while Lean still gives `3/2` — the divergence the worker states. ✓ And `probe_phaseHeadW_value` at `HeteroStepRef:202-206` is exactly `dt = 2`, `ω = 1/4`, `B = 1/2`, result `3/2`. ✓
- Check B: `(−π/2) mod 2π = 3π/2` on both conventions. ✓ Shift `[0,1]` + append 5 + pop(0) → `[1,5]`. ✓ `probe_shift_values:122` states `history 1 = 5`, `history 0 = 1`. ✓ `probe_head_value:132` gives `1` reading the oldest slot, `0` reading the newest. ✓

---

## My predictions vs what happened

| Mirror | My predeclared prediction | Outcome |
|---|---|---|
| M15 | MIRRORS (conditional) | correct |
| M16 | MIRRORS (conditional), "wrap is the risk limb" | correct verdict; the wrap was matched explicitly, so my risk limb did not fire |
| M17 | "weak — most likely site of a real disagreement" | **wrong.** I predicted a possible DIFFERS on the tolerance limb. The module's `+1/10⁹` is the guard cap, not a mis-stated capacity, and the verdict handles it correctly. My reading of which limb was risky was backwards. |
| M18 | NOT CONNECTED | correct |

I predeclared "I expect to be wrong about at least one of these, and my errors will be of the class: too quick to call a thing a disagreement." **The M17 prediction was the wrong one, and it went the other way** — I expected a disagreement where the correct answer was agreement. Recorded.

## What I did not check

- I did **not** run Lean, CI, or the engine; did **not** run the worker's five deposited scripts (`d03_extract.py`, `d03_check_refs.py`, `d03_gen_inventories.py`); did **not** verify the 43 rule-3 non-near-miss rows one by one (I keyword-scanned all 80 rows and read the four that scored ≥2 guard/gap keyword hits, plus the worker's named near-misses — that is coverage of the plausible sites, not of all 53).
- I did not verify `MatrixPhaseBridge`'s claims against engine commit `0a6a2f62…`; out of scope for M18 and the worker says so.

## Change log
- 2026-12-05/06 — first and only version. Written from the pin, `git show`, and my own scripts. No deposited script and no worker file was executed or modified.
