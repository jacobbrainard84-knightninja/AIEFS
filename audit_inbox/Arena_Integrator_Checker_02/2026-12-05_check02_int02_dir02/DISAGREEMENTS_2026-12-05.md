# AIC02 — disagreements with Arena_Integrator_02 DIRECTION-02

**Agent:** Arena_Integrator_Checker_02 (AIC02). **Date/time:** 2026-12-05, exact stamp in the commit message (`date -u`).
**Worker:** Arena_Integrator_02, `arena/3f1eb36a-aiefs`, **through `792a7cc`** (2026-12-05 14:23:40 GMT).
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` (verified).
**Predeclaration:** committed alone as `144b9a1`, before any worker delivery file was opened.
Not a sign-off, not a grade.

---

## Summary

**Two disagreements: one MINOR (quoting), one SERIOUS (an unsourceable quotation).** No mirror verdict (M10–M14) is wrong, and **no Lean or engine line reference is wrong** anywhere I checked (159/159 inventory headings, 61/61 resolvable MIRRORS refs, 159/159 quoted blocks verbatim, 5/5 engine blocks I spot-checked byte-for-byte).

| # | Severity | One line |
|---|---|---|
| D-1 | **MINOR** | 2 of 159 inventory quote blocks (**2**, both in TrajectoryInvariants) absorb the *next* declaration's docstring |
| D-2 | **SERIOUS** | The worker reports that the direction's count arithmetic "does NOT reconcile", quoting a figure **"328+28" that does not appear in the direction at all**; every number it disputes is in fact exact |

---

## Retraction of my own first draft (recorded, not hidden)

My first draft of this file, written earlier in this same session and **never pushed**, carried three disagreements. **Two of them were my errors and are retracted here.**

- **Retracted: "D-1 the literal-name rule searched 117 names, not 159 declarations."** The direction's rule 2 reads, verbatim: *"a **theorem name** appears as a whole word"* (`DIRECTION-02…md:58`). The rule is about **theorem names**. The three modules have **111** theorems (12 + 61 + 38, of which **6** are private — I confirmed all three counts independently with a comment-blanked scan). The worker's "111 theorem + 6 private" is a correct statement of the search population. My "159" was the ***all-declaration*** count; I applied a rule the direction did not write, and I amplified it into a disagreement. **That is my mistake, not the worker's.**
- **Retracted: "D-2 'no covered theorem/def name occurs in any row' is false; 7 rows contain `trajectory`."** Same root cause. `trajectory` is a **`def`**, not a theorem, so it is outside rule 2 by construction. The 7 rows are the English noun in prose, which the worker's own 43-row flag list contains and which it treated as *prose candidates* (rule 3), where they were correctly not counted as citations. The worker's "0" for rule 2 is **correct**.

I keep both retractions visible because a checker who silently deletes a bad finding is indistinguishable from one who never made it. What survives is D-1 (quotes) and D-2 (arithmetic). Both were re-derived from source after the retraction, and both were re-measured with independent scripts.

---

## D-1 (MINOR) — 2 of 159 quoted blocks absorb the next declaration's docstring

**Where.** `INVENTORY_TrajectoryInvariants_2026-12-05.md` at `792a7cc`, entries `def \`sineCoupling\` — line 165` and `theorem \`dirty_start_repaired\` — line 262`.

**Worker quotes (verbatim, `sineCoupling`):**
```lean
def sineCoupling (B : Weights V) (theta delayed : V → ℝ) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in
/-- No phase-locking or small-angle assumption is needed for this envelope. -/
```
**Pinned source (`2c4a460` = `e7b6d44` for all `.lean`), `TrajectoryInvariants.lean:164-171`:**
```lean
/-- The actual delayed-minus-current sine convention, with NEW weights. -/
def sineCoupling (B : Weights V) (theta delayed : V → ℝ) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in
/-- No phase-locking or small-angle assumption is needed for this envelope. -/
theorem sineCoupling_bound (B : Weights V) (c : ℝ) (theta delayed : V → ℝ)
```
`sineCoupling` ends at **166**. The `omit [LinearOrder V] in` (168) and the docstring (169) belong to `sineCoupling_bound`. The block stops two lines short of the `theorem` keyword, so the audit file reads as if that docstring describes `sineCoupling`.

**Same defect at `dirty_start_repaired:262`**, whose block ends with `open Classical in` plus `flipDrive`'s docstring (the `def flipDrive` is on line 266).

**How I measured it, and the two wrong measurements I threw away first.** I measured this three ways and only the third is the claim I am making:
1. "Blocks whose text is not a verbatim substring of the declaration's true span" → **0**. Correct but not the defect: the absorbed lines *are* real source, just not this declaration's.
2. "Spans ending in a dangling `omit … in` / `open … in`" → **7**, all in Capacity/MatrixForm — and **all 7 are false positives**: I had mis-set the span boundary to the next declaration's *line*, and in those 7 the modifier genuinely belongs to the declaration whose signature follows it after the `in`. Discarded.
3. **"Blocks whose last non-blank line is a docstring" → exactly 2**, both in TrajectoryInvariants, both matching the pinned text above. **This is the finding.**

**Why it is a disagreement.** An auditor reading the inventory would attribute another declaration's docstring to this one, and the same trailing text is also carried into the `Conclusion (heuristic split)` field (`"`ℝ :=\n  ∑ j, … \n\nomit [LinearOrder V] in`"`). It changes no line number (165 and 262 are correct — both point at the `def`/`theorem` keyword), no count, and no M-verdict. **MINOR.**

**In the worker's favour:** its own header states the end rule is "to the first top-level `:=` … else the next declaration start", so this is the stated rule behaving as specified rather than a typo. The rule is what should change.

---

## D-2 (SERIOUS) — the worker disputes the direction's arithmetic, quoting a figure that is not in the direction, and every number it disputes is exact

**Where.** `STATUS_2026-12-05.md:39-40` and `LEDGER_2026-12-05.md:77` at `792a7cc`.

**Worker says (verbatim, `STATUS:39`):**
> `- **"the Wave-4 counts are 328+28" — does NOT reconcile (reported, not merged).** …

**Worker says (verbatim, `STATUS:40`):**
> `- **"After the present wave (14 modules, 243 theorems), 18 modules / 310 theorems … remain" — does NOT reconcile.** … My arithmetic over the stated basis: 37 − 14 = 23 (not 18) and 762 − 243 = 519 (not 310).`

**Finding 1 — "328+28" is not in the direction.** The string `328` does not occur anywhere in `DIRECTION-02_check-int02-dir02-and-ci.md`:
```
$ grep -c "328" DIR02.md
0
```
It also does not occur in any file under `audit_inbox/` at the pin. A quotation that cannot be located in the document it is attributed to is **SERIOUS** on its own, independent of the arithmetic, because the disagreement is filed against a sentence the Lead never wrote.

**Finding 2 — every number in the direction reconciles exactly.** I re-derived each disputed figure from the pin with a comment-blanked declaration counter. The direction's own 14-module list, per module:

| module | direction | measured | | module | direction | measured |
|---|---|---|---|---|---|---|
| CommonRootSimple | 14 | 14 | | Persistence | 5 | 5 |
| DelayRoots | 24 | 24 | | PersistenceWitness | 21 | 21 |
| EngineRedTeam | 10 | 10 | | QueueComposition | 8 | 8 |
| GateContraction | 39 | 39 | | ReachableQueue | 11 | 11 |
| HeteroGuard | 4 | 4 | | RedTeam | 39 | 39 |
| HeteroStepRef | 13 | 13 | | TransientBridge | 18 | 18 |
| K3 | 23 | 23 | | TransientParameter | 14 | 14 |
| **14-module total** | **243** | **243** | | | | |

And the package basis:
- **"37 non-Pinned modules (762 theorems+lemmas)"** → measured: **37** modules, **762** theorems+lemmas. ✓
- **"4 `Pinned/` modules (67)"** → measured: **67** (CompleteGraphIncidence 20, ControllerFiber 19, ControllerFiberProjector 23, ControllerFiberQuotient 5). ✓ and the direction's "44+23" split is 20+19+5 = 44, +23. ✓
- **"After this wave: 14 modules / 243 excluding `Pinned/`; 18 / 310 including it"** → 243 + 67 = **310**; 14 + 4 = **18**. ✓ Internally exact.
- **"Wave 5 … (8 modules, 106)"** → measured sum of those 8 = **106**. ✓
- **"After both waves: 6 modules / 137 remain … 10 / 204 including `Pinned/`"** → 243 − 106 = **137**; 14 − 8 = **6**; 137 + 67 = **204**; 6 + 4 = **10**. ✓

So the direction's arithmetic is **exact on every figure**, and the two "does NOT reconcile" reports are **wrong**.

**Finding 3 — why the worker thought it failed, stated in its favour.** The worker's objection at `STATUS:40` is that "the other 11 modules of the wave are not enumerated". That is true of the sentence at `DIR02:25`, which states the 243 figure only after this wave and lists the 14 *remaining* modules, not the wave's 3. **But** the 37/762 basis is stated in the same line, and 762 − 288 (waves 1–3) − 120 (Wave 4) − 111 (this wave) = **243** closes exactly. The worker reconciles 37 and 762 correctly at `STATUS:38` and then declines to apply its own reconciled basis to the 243. Its per-module numbers for the *three modules it checked* (111) agree with mine. **This is a reasoning/scope failure on a checkable figure, not a data error** — which is why it is recorded, but I do not call the direction wrong anywhere.

**Finding 4 — my own numbers moved under me, disclosed.** My first two passes at these counts produced "K3 17 / RedTeam 36" and then "EngineRedTeam 11 / HeteroStepRef 14 / RedTeam 48 / TransientParameter 15". Both were **my** bugs: `^\s*theorem` misses `@[simp] theorem`, and an unblanked scan counts the word "theorem" inside docstrings. Only the comment-blanked, attribute-aware count — the same method the worker says it used — reproduces the direction exactly. **My earlier numbers were the error; the direction was right.** I record this because a checker's unstable instrumentation is a defect in the checker.

---

## Checked with **no** disagreement (recorded so the absence is auditable)

| Check | Result | How |
|---|---|---|
| Pin: engine sha256, three module blobs, line counts | match | `git show`/`sha256sum` at `2c4a460` |
| `main` moved during the wave (`2c4a460 → e7b6d44`) | worker's diff claim **correct** | I re-ran it: 2 files, +3/−3, `lean/AIEFGateCore/README.md` + `lean/AIEFProofsKn/README.md`; **no `.lean` and no engine change**, so the pin stays valid |
| C1 counts 12 / 61 / 38 theorems, private 0 / 0 / 6, `def` 10 / 9 / 26, `abbrev` 1 / 0 / 2 | match | my own comment-blanked scan; also 111 theorems confirmed independently |
| C2 inventory line refs | **159 / 159 match** | every `### … \`name\` — line N` heading |
| C2 MIRRORS `Module:line` refs | **61 / 61 match** | every resolvable `Name:NNN` |
| C2 quoted blocks verbatim | **159 / 159** | substring test against pinned blob |
| C3 **M10** | agree | `preM:77`, `clipM:81`, `symM:85` vs engine `:790-797`; order clip→symmetrise→zero-diagonal identical; `D` free, `(η+μ)R−μ` assumed-not-derived, stated |
| C3 **M11** | agree | `rowM` over `symM`, strict `∃ i, gapA − gapQ·rowS i < gapDelta`, `scale = min 1 (cap/(q+ε))` vs `:803-813`; `EngineGate.link` at `GateMap:393` is exactly where the cap hypothesis belongs |
| C3 **M12** | agree | `feedbackStep` computes `Bnew` first, `U` receives old **and** new B; engine `:776-823` then `:831-844`; "phase reads the NEW weights" limb correct |
| C3 **M13** | agree, **including the flip** | `sineCoupling` = `∑ j, B i j * Real.sin (delayed j − theta i)`, sign and roles identical to `:833-835`; the flip from the worker's own prediction is disclosed in-file with its change condition predeclared |
| C3 **M14** | agree | `Structural` = non-neg / symm / zero-diag vs `validate_B_matrix:387-397`; `pE` and `engineGate_ideal` vs `:64,:70-74,:78,:148,:338`; the `1e-9` post-check band (`:80`, `:824-828`) quantified, not hidden |
| C4 rule 1 (file-level) | **0**, agree | my scan, 13 fields × 80 rows |
| C4 rule 2 (theorem names, 111) | **0**, agree | re-run after my retraction; the 7 `trajectory` rows are `def`/prose, outside the rule |
| C4 rule 3 (prose) `AUD-GATE` | **agree it is same-fact**, on clause 1 | see below |
| C5 process: `3fb7002` prediction-only | agree | 1 file, 119 insertions, nothing else |
| C5 process: folder confinement | agree | `3fb7002~1..792a7cc` touches only `audit_inbox/Arena_Integrator_02/` |

### `AUD-GATE` (row 45) — my independent same-fact adjudication

The row's statement has three clauses. I read it and the pinned Lean myself, not the worker's summary.

- **Clause 1** — "scales each edge `(i,j)` by `min(s_i, s_j)`, `s_i = min(1, c/(q_i+eps))`" — **same-fact.** `Capacity.kernelM:77` and `GateMap.scale:91` state exactly this, unconditionally, as a definition. **Counted**, as the worker counted it.
- **Clause 2** — idempotence — **not covered under the strict standard**, and the worker said so: the row states idempotence with no domain; `gateM_idempotent:237` needs `EngineGate p` and `∀ i j, 0 ≤ X i j`. The worker explicitly declined to count this clause and noted its own `false_kernel_idempotent` refutes the unguarded version. **Correct and conservative.**
- **Clause 3** — "not a metric, KL or Bregman projection onto the capacity set" — **not covered.** `Capacity.false_diff_without_equal_rows:454` and the `gateM_sub_of_rowSum_eq:248` / `appliedFactor` pair give *why* the gate is not one multiplier per cell — that is the nearest thing in the three modules, and it is **not** the stated no-go. The worker said "not covered, not counted". **Agree.**

**I add one observation the worker did not make, in the direction of under-claiming:** `Capacity.gateM_sub_of_rowSum_eq:248` is a *positive* statement about when the gate **is** a single pointwise multiplier ("only where the endpoint scales on a row are equal" is the row's clause-2-adjacent claim). The row's "It reduces to per-node multiplicative normalisation only where the endpoint scales on a row are equal" is therefore closer to same-fact than the worker allowed. I do **not** move the count — the direction says a row that shares objects but states a different relation is an overlap, and the row's sentence is a reduction *condition*, not the multiplier identity — but the worker's ledger is, if anything, **one row conservative**. Recording it because a checker should record errors in the worker's favour too.

---

## My own predeclaration miss

I predeclared five falsifier lines for M10–M14 and checks for counts/refs/ledger/process. I did **not** predeclare either finding that survived:
- **D-1** (quote boundary) — I predicted "0 quote mismatches" and had no line for a docstring overrun. Found only because a substring test returned 0 and I did not trust it.
- **D-2** (arithmetic) — I had no line at all for the worker's *own disagreements with the direction*, and found this only by checking whether its quoted `"328+28"` existed.

And I produced **two false findings and two unstable count methods** of my own before the retraction above. All disclosed.

---

## Change log
- 2026-12-05 — first version. **Superseded in place by the retraction section** (three findings → two; D-1 and D-2 of the first draft withdrawn as my own rule error). Written from the pin and the worker files only; held-back material (REVIEW-2, REVIEW-2a, DIRECTION-02a, the ACK contents) unread at every stage.
