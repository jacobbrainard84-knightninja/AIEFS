# AIC02 — disagreements with Arena_Integrator_02 DIRECTION-02

**Agent:** Arena_Integrator_Checker_02 (AIC02). **Date/time:** 2026-12-05, exact stamp in the commit message (`date -u`).
**Worker:** Arena_Integrator_02, `arena/3f1eb36a-aiefs`, **through `792a7cc`** (`2026-12-05 14:23:40 GMT`).
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede` (verified).
**Predeclaration:** committed alone as `144b9a1`, before any worker delivery file was opened.
Not a sign-off, not a grade.

---

## Summary

**Three disagreements: one MINOR, two SMALL-but-real.** None is a WRONG RESULT on a physical claim. No mirror verdict (M10–M14) is wrong, and **no Lean or engine line reference is wrong** in any of the places I checked (159/159 inventory headings, 61/61 resolvable MIRRORS refs, 5/5 engine-block quotes I spot-checked verbatim).

| # | Severity | One line |
|---|---|---|
| D-1 | **MINOR** | Ledger rule 2 (literal-name) searched **117 names**, not the 159 declarations it inventories; **def names were excluded**, hiding 7 real hits |
| D-2 | **MINOR** | The "0 literal-name hits" conclusion is **false as the rule reads**, and the worker's own flag list contains the `trajectory` matches but they were never adjudicated |
| D-3 | **MINOR** | Two inventory quote blocks (**2 of 159**) overrun into following declarations with a docstring between them |

All three are **documentation/coverage defects**, not false mathematical claims. They share one property: each understates what is in the ledger or overstates the cleanliness of a quote block.

---

## D-1 (MINOR) — the literal-name rule was applied to 117 names, not to the 159 declarations inventoried

**Where.** `audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/LEDGER_2026-12-05.md:12` at `792a7cc`.

**Worker says (verbatim):**
> Search method (generated, not typed): my extraction scans all 80 rows × 13 fields for (1) the module-name terms, (2) all 117 covered declaration names (111 theorem + 6 private) with word-boundary matching, …

**What is the case.** The same delivery's own extraction (`evidence_files/d02_extraction_2c4a460.json`) contains **159** declarations for the three modules — 111 theorems + **48 `def`/`abbrev`** (MatrixForm 10 `def` + 1 `abbrev`, Capacity 9 `def`, TrajectoryInvariants 26 `def` + 2 `abbrev`). The inventory files describe all 159. The ledger rule searches only the 117 (`theorem` + `private`), so **every `def` name is outside the search** while the delivery's Part A is required to inventory `def`s.

**Evidence (run this session).**
```
$ python3 -c "import json;d=json.load(open('.../d02_extraction_2c4a460.json'));print(sum(len(r['declarations']) for r in d['modules'].values()))"
159
$ # rule as written in LEDGER:12 -> 111 + 6 = 117
```
**Why it is a disagreement.** DIRECTION-02's ledger rule 2 is "a **theorem name** appears as a whole word". Read literally that is the 111, and the worker's 117 is its own extension. But the worker then states the rule as covering *covered declaration names* and its own JSON has 159. Either reading is defensible; what is not defensible is that the number quoted (117) does not match the declaration population the rest of the delivery uses (159), without saying so. **MINOR**, because on the 111 test names the count of 0 is correct (I verified it independently).

---

## D-2 (MINOR) — "no covered theorem/def name occurs in any row" is false; 7 rows contain the `def` name `trajectory`, and the worker's own flag list shows them

**Where.** `LEDGER_2026-12-05.md:19` at `792a7cc`.

**Worker says (verbatim, the whole rule-2 row):**
> `| 2. Literal-name (covered decl names in `claims.csv`) | **0** | — (no covered theorem/def name occurs in any row) |`

**What is the case.** `TrajectoryInvariants.trajectory` is a **`def`** (pinned line 85, `def trajectory (p : ℕ → Params) …`). The English noun *trajectory* occurs in 7 rows across 13 fields:

```
$ python3 ...  # token-boundary \btrajectory\b over all 13 fields x 80 rows, using the WORKER's own 159-name list
literal-name hits using WORKER's 159-name list: 7
    ('trajectory', 'AUD-TIMESTEP'), ('trajectory', 'CF03'), ('trajectory', 'CF07'),
    ('trajectory', 'CF08'), ('trajectory', 'CF10'), ('trajectory', 'CF12'), ('trajectory', 'S04')
```

The worker's own extraction flagged them: `prose_candidates_flagged[11].claim_id = CF12` and `[14].claim_id = S04` are in its 43-row list, both containing "trajectory".

**Why it is a disagreement.** The statement "no covered theorem/**def** name occurs in any row" is a claim about def names, and it is false. The correct statement is "no name outside the 117-name search set occurs" — which excludes every `def`, `trajectory` among them. **This is the same defect as D-1 seen from the other end**, and I record it separately because the sentence is false as written and because the evidence was already in the worker's own JSON.

**Not an over-claim in the other direction, stated plainly:** all 7 hits are the **English noun** "trajectory" in prose (`"Single exceptional trajectory (1/40)."`; `"A strong trajectory theorem must prove this rather than assume it."`; `[RETIRED] The exceptional trajectory undergoes…`). None is a citation of the Lean `def trajectory`, none is a `supporting_artifacts` path, and none is the same fact. So the **count of citations is still 0** and the *conclusion* the worker reaches is right; only the **stated rule, its search population and its reason** are wrong. That is why I grade this MINOR and not WRONG RESULT. A checker's job here is to make sure the reason is recorded, because a "0" reached for the wrong reason is not reusable: the next wave will inherit the 117-name habit.

**What would settle it.** Either search all 159 names and record the 7 as collisions/overlaps, or state the rule as theorem-name-only (111) and drop "def" from the sentence.

---

## D-3 (MINOR) — two of the 159 inventory quote blocks overrun their declaration

**Where.** `INVENTORY_TrajectoryInvariants_2026-12-05.md` at `792a7cc`, entries `def \`sineCoupling\` — line 165` and `theorem \`dirty_start_repaired\` — line 262`.

**Worker says (verbatim, first case):**
```lean
def sineCoupling (B : Weights V) (theta delayed : V → ℝ) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in
/-- No phase-locking or small-angle assumption is needed for this envelope. -/
```
**Pinned source (`2c4a460`, `TrajectoryInvariants.lean:165-171`) — the declaration ends at 166:**
```lean
def sineCoupling (B : Weights V) (theta delayed : V → ℝ) (i : V) : ℝ :=
  ∑ j, B i j * Real.sin (delayed j - theta i)

omit [LinearOrder V] in
/-- No phase-locking or small-angle assumption is needed for this envelope. -/
theorem sineCoupling_bound (B : Weights V) (c : ℝ) …
```
The quote stops **two lines short of the next declaration's keyword** and so presents the `omit` modifier and `sineCoupling_bound`'s docstring as if they were part of `sineCoupling`. The same happens at `dirty_start_repaired` (line 262), whose block absorbs `open Classical in` and `flipDrive`'s docstring before `def flipDrive` on line 266.

**Evidence.** Mechanical diff of all 159 quoted blocks against the pinned blob, whitespace-normalised, allowing a truncated proof term:
```
signature blocks: 159, mismatches: 2
  ('TrajectoryInvariants','sineCoupling',165, ..., 'omit [LinearOrder V] in')
  ('TrajectoryInvariants','dirty_start_repaired',262, ..., 'open Classical in')
```
**Why it is a disagreement.** It is a **quoting** defect: an auditor reading the inventory would attribute another declaration's docstring to this one. It does not change any line number (165 and 262 are correct), any count, or any M-verdict. **MINOR.**

**Note in the worker's favour:** the worker's own header says signatures run "to the first top-level `:=` … else the next declaration start", i.e. the overrun is a consequence of its stated rule rather than a typo. The rule is what should change.

---

## Checked with **no** disagreement (recorded so the absence is auditable)

| Check | Result | How |
|---|---|---|
| Pin: engine sha256, three module blobs, line counts | match | `git show`/`sha256sum` at `2c4a460` |
| C1 counts 12 / 61 / 38 theorems, 0 / 0 / 6 private, `def` 10 / 9 / 26, `abbrev` 1 / 0 / 2, 0 lemma | match | my own comment-stripped scan |
| C2 inventory line refs | **159 / 159 match** | every `### … \`name\` — line N` heading vs my scan |
| C2 MIRRORS `Module:line` refs | **61 / 61 match** | every resolvable `Name:NNN` in `MIRRORS` vs my scan |
| C3 **M10** MIRRORS (conditional) | agree | `preM:77`, `clipM:81`, `symM:85` vs engine `:790-797` — order clip→symmetrise→zero-diagonal identical; `D` free, `(η+μ)R−μ` assumed-not-derived, stated |
| C3 **M11** MIRRORS (conditional) | agree | `rowM` over `symM`, strict `∃ i, gapA − gapQ·rowS i < gapDelta`, `scale = min 1 (cap/(q+ε))` vs `:803-813`; `EngineGate.link` at `GateMap:393` is exactly where the direction asked to find the cap hypothesis |
| C3 **M12** MIRRORS (conditional) | agree | `feedbackStep` computes `Bnew` first, `U` gets old **and** new B; engine `:776-823` then `:831-844`; limb (c) (phase reads **new** weights) resolves correctly |
| C3 **M13** MIRRORS (conditional), **flipped from the worker's own prediction** | agree with the delivered verdict | `sineCoupling` = `∑ j, B i j * Real.sin (delayed j − theta i)` — sign and roles identical to `:833-835`; `phaseIncrement = (p n).dt * (omega i + …)`. The flip is disclosed in the file and the change condition was predeclared |
| C3 **M14** MIRRORS (conditional) | agree | `Structural` = non-neg / symm / zero-diag vs `validate_B_matrix:387-397`; `pE` and `engineGate_ideal` constants vs `:64,:70-74,:78,:148,:338`; the `10⁻⁹` post-check band (`:80`,`:824-828`) is quantified, not hidden |
| C4 ledger rule 1 (file-level) | **0**, agree | my own scan, 13 fields × 80 rows |
| C4 ledger rule 3 (prose) `AUD-GATE` | agree it is same-fact | the row states the gate formula `min(s_i,s_j)`, `s_i = min(1, c/(q_i+eps))`; `kernelM:77`/`scale:91` state it |
| C5 process: `3fb7002` prediction-only | agree | 1 file, 119 insertions, nothing else |
| C5 process: changes inside the worker's folder | agree | `3fb7002~1..792a7cc` touches only `audit_inbox/Arena_Integrator_02/` |
| C5 process: `792a7cc` time | agree | 14:23:40 GMT, after `255aebc` 14:23:28 GMT |

## My own predeclared miss

I predicted M13 would be the item where the Lead records a flip and expected MIRRORS — that was **right**, but I also predicted the C2 line check would "0 mismatches" without anticipating a quote-boundary failure mode. D-3 is a category I did not predeclare. Recording it as a gap in my own predeclaration, not as a hit.

---

## Change log
- 2026-12-05 — first version, written from the pin and the worker files only. Held-back material (REVIEW-2, REVIEW-2a, DIRECTION-02a, the ACK contents) still unread at commit time.
