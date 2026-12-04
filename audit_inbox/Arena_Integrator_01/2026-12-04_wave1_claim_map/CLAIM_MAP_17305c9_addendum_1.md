# CLAIM_MAP addendum 1 — corrections to `CLAIM_MAP_17305c9.md`

**Lane:** LEAD-INT-01 · **Subject:** `origin/main` @ `17305c9bd11e092382c599446c97e36e617909c0`
**Written:** 2026-12-04T23:53:24Z GMT (`date -u`)
**Corrects:** [`CLAIM_MAP_17305c9.md`](CLAIM_MAP_17305c9.md) (2026-12-04, commit `5729b92`)
**Review:** `Lead Direction/2026-12-04_REVIEW-1_pilot.md` (505be65) and
`Lead Direction/2026-12-04_REVIEW-1a_addendum.md` (7711396)
**L1 tool (fixed):** [`evidence_files/build_claim_map.py`](../evidence_files/build_claim_map.py)
**L1 output (regenerated):** [`evidence_files/L1_17305c9.json`](../evidence_files/L1_17305c9.json)

This file is **add-only**. The original `CLAIM_MAP_17305c9.md` is not edited.
Where this addendum and the original disagree, this addendum governs.

**I did not run Lean.** Every build and axiom fact below is either **NOT RUN** or
cited to CI run `47431662543` @ `17305c9` via the Lead's reading of the job logs
(REVIEW-1 F4, REVIEW-1a correction 4). I could not independently read those logs
from this sandbox: the log blob hosts (`productionresultssa17.blob.core.windows.net`,
`results-receiver.actions.githubusercontent.com`) are not in this environment's
outbound allowlist and return EOF. The CI numbers below are therefore
**Lead-read, not self-verified**.

---

## 1. Withdrawal of the T = 0 finding (REVIEW-1 F1, REVIEW-1a correction 1)

**The finding is withdrawn.** The statement "the Lean proves only the T = 0
special case; no Lean theorem covers the T-form; the ledger does not say so" is
**true of `FreezeCore.lean` alone** and **refuted repo-wide**.

`lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean` (namespace
`AIEFGate.WeightUpdate`) at `17305c9` contains the T-form on the engine matrix
step:

- **`edge_eventually_off_from`** (line 329): takes `T : ℕ`,
  `hstart : Good p (B 0) ∨ 1 ≤ T`, `hu : ∀ n, D (T + n) i j ≤ U`, and concludes
  `∃ N, ∀ n ≥ N, B (T + n) i j < Bc`.
- **`edge_eventually_on_from`** (line 349): the ON twin, with
  `hL : ∀ n, L ≤ D (T + n) i j`.

That is the paper's "T ≥ 1, or start-feasible" hypothesis (REPORT.md (H0), §149;
Thm 2, §175: "conditional on R on `[T,∞)`; `T ≥ 1`, or row sums ≤ c at start"),
almost word for word. The `hstart` disjunction is the start condition the paper
needs; it is not a quantifier gap.

The row text already says this. `RES-FREEZE-GATED`'s `scope_boundary_and_caveat`
names `Freeze.lean` and `WeightUpdate.lean`:

> Lean coverage is partial: the per-edge core (LEAN-FREEZE-CORE) and, in
> lean/AIEFGateCore, its restatement in additive-drive form on the engine matrix
> step (Freeze.lean) plus the Lemma 1 upper sandwich of the proposal row sum and
> per-edge exists-N OFF/ON on that step (WeightUpdate.lean; the hypotheses on D
> are infinite-tail bands the engine is not shown to meet). Thms 2-3 as stated,
> the explicit N and Cor 4 are not in Lean.

`LEAN-FREEZE-CORE` says "Covers only the per-edge exists-N core" and points to
GateCore and `RES-FREEZE-GATED`. Both rows are honest; my error was searching
only the cited file (bug 8, §9 below).

**Effect:** `LEAN-FREEZE-CORE` is **MATCH**. Proposals **P2 and P3 are withdrawn**
(§4). The §0 headline, the §2.3 "does not say" sentence, and §6's "high
confidence" in the original are **REFUTED** and superseded by §2 below.

**What survives** (REVIEW-1a correction 3, not in scope for the pilot fix but
must not be read as closed): no Lean theorem derives the drive bands
(`∀ n, D (T+n) i j ≤ U` / `≥ L`) from the paper's R-band certificates, and the
closed loop is not shown to meet the tail bands. The ledger already states this
("the hypotheses on D are infinite-tail bands the engine is not shown to meet").

---

## 2. Corrected verdicts

| item | corrected verdict | predicted | verdict right? |
|---|---|---|---|
| `LEAN-KN-01` | EVIDENCE LIST INCOMPLETE | same | ✓ |
| `LEAN-R4` | MATCH | same | ✓ |
| `LEAN-FREEZE-CORE` | **MATCH** (was CLAIM BROADER THAN PROOF) | MATCH | ✓ |
| `RES-FREEZE-GATED` | MATCH | CLAIM BROADER THAN PROOF | ✗ |
| `GronwallEnvelope.lean` | NOT IN LEDGER | same | ✓ |

**Corrected count: 3 of 5 MATCH** (R4, FREEZE-CORE, RES-FREEZE-GATED) against a
predicted **2 of 5**. **Verdicts right: 4 of 5** (only `RES-FREEZE-GATED` was
predicted wrong).

The original headline "3 of 5 MATCH" was wrong in a different way: by the
original's own verdicts (KN-01 incomplete, R4 MATCH, FREEZE-CORE BROADER,
RES MATCH, Gronwall NOT IN LEDGER) the count was **2** MATCH, equal to the
prediction. The headline contradicted the table it summarised. After the §1
correction the true count is 3 MATCH. Both errors are recorded here rather than
tidied.

---

## 3. Prediction score (§7.1 replacement)

**Original §7.1 said:** "2/5 MATCH predicted, 3/5 actual. I was wrong on
`LEAN-FREEZE-CORE` (predicted MATCH, actual CLAIM BROADER) and wrong on
`RES-FREEZE-GATED` (predicted CLAIM BROADER, actual MATCH)."

**Corrected:** 2/5 MATCH predicted, 3/5 actual (after §1). I was wrong only on
`RES-FREEZE-GATED` (predicted CLAIM BROADER, actual MATCH). My `LEAN-FREEZE-CORE`
prediction of MATCH was correct; the original's "actual CLAIM BROADER" was the
error, not the prediction.

The pattern I noted — "I under-read claim scope statements that are more careful
than I expect" — is confirmed by `RES-FREEZE-GATED`, which I predicted would
overreach and which does not. The `LEAN-FREEZE-CORE` error was a different kind:
I read the scope note correctly but searched only the cited file for the
T-form (bug 8). One error was under-reading; the other was under-searching.

---

## 4. Proposals: P2, P3 withdrawn; P4 downgraded

| # | Target | Status | Basis |
|---|---|---|---|
| P1 | `LEAN-KN-01` | **stands** | §2.1 of original; REVIEW-1 F9 CONFIRMED |
| P2 | `LEAN-FREEZE-CORE` | **WITHDRAWN** | §1 above; the T-form is in `WeightUpdate.lean` |
| P3 | `RES-FREEZE-GATED` | **WITHDRAWN** | §1 above; the caveat already names `WeightUpdate.lean` |
| P4 | `LEAN-R4` | **downgraded to optional annotation** | §5 below; the 115 count is not `dc0250a`-only |
| P5 | new row `LEAN-GATECORE-ENVELOPE` | **stands** (wording fix §8) | REVIEW-1 F10 CONFIRMED |
| P6 | all `LEAN-*` | **stands** | unchanged |

**P4 downgrade (REVIEW-1 F3).** The original said "the count '115 declarations'
is a `dc0250a` number" and marked it NOT RESOLVED. That is **partly REFUTED**:

- `LEAN-R4`'s own `reconciliation_note` records a re-run at `886daf6` with
  **115 declarations**, 0 warnings, 1,591 jobs. I read the statement and
  artifacts fields but not this one.
- The CI log of job `145386237202` at `17305c9` prints
  `Build completed successfully (1591 jobs); warnings=0` and
  `AUDITED 115 project declarations` (Lead-read, REVIEW-1 F4).

The only fair note is that the cited `summary.txt` is the older 12-warning run
(`dc0250a`, 8,713 jobs), so the artifact and the row text do not show the same
numbers. P4 is therefore an **optional annotation** ("the cited summary.txt is
the `dc0250a` run; a `886daf6` re-run and CI at `17305c9` both give 115"), not
a defect.

---

## 5. CI counters — both numbers, pinned to `17305c9`

CI run **`47431662543`** ("Lean proof check"), head `17305c9`, created 21:45 and
finished 22:18 GMT 2026-12-04, 4 of 4 jobs **success**. Per the Lead's reading
of the job logs (REVIEW-1 F4, REVIEW-1a correction 4), each job prints **two**
declaration counters: the gate (`lean_presence.sh`) and the axiom-audit step.
They differ, and why is **UNEXPLAINED** (likely different filters; not confirmed).

| package | gate ("AUDITED … project declarations") | axiom-audit ("audited … declaration(s)") | CI job |
|---|---:|---:|---|
| `AIEFFreezeCore` | 5 | 5 | `145386236566` |
| `AIEFProofsKn` | 56 | 75 | `145386237083` |
| `AIEFProofs` | **115** | **139** | `145386237202` |
| `AIEFGateCore` | 1,295 | 1,632 | `145386237288` |
| **total** | **1,471** | **1,851** | |

Source declarations at `17305c9` by my parse: **1,151** (900 theorem/lemma).
Per-package: GateCore 1,009, Proofs 85, Kn 52, FreezeCore 5.

The per-constant gap between source declarations and audited constants
(+0, +4, +30, +286 by package for the gate counter) is **UNEXPLAINED without a
Lean run**. I do not assert which counter is "correct"; both are CI-printed
facts at `17305c9`.

**Consequence for the original's NOT RUNs:**

- `LEAN-FREEZE-CORE`'s "0 warnings, 5 declarations, standard axioms" is
  **CI-supported** at `17305c9` (FreezeCore job: 5 declarations, 0 warnings,
  1,669 jobs), not NOT RUN.
- `LEAN-R4`'s "115 project declarations" is the **gate counter**; the
  axiom-audit counter for the same job is **139**. Both are CI-printed at
  `17305c9`. The original's "115 vs 85" gap is therefore a gap between the
  gate counter (115) and my source-declaration parse (85), not between CI and
  the claim.

**Verification limit:** I could not independently read these logs from this
sandbox (blob storage hosts blocked, EOF). The numbers above are the Lead's
reading, cited as such. The job **statuses** (4 of 4 success) were readable
via `gh run view` and are self-verified.

---

## 6. L1 field fixes (REVIEW-1 F6)

The L1 tool (`build_claim_map.py`) has been fixed and `L1_17305c9.json`
regenerated. Counts are **unchanged** (55 files, 1,151 declarations, 900
theorem/lemma, 80 claims, 0 markers, 0 cited-but-absent), confirming the
review's "Counts are unaffected."

| field | was | now |
|---|---|---|
| `module` | `AIEFFreezeCore.AIEFFreezeCore` (directory, wrong) | `AIEFFreezeCore.FreezeCore` (file, correct) |
| `hypotheses` | 532/1,151 lists contained non-binder strings (e.g. `1 - ρ` from the conclusion type) | only `(name : type)` binders; 0 non-binder strings |
| `conclusion` | absent (only `signature`) | result type after the final top-level `:` |
| `per_file`/`per_package` | no GateCore entry; `elsewhere` empty everywhere | GateCore still absent from `per_package` (no full `lean/` path cited — correct); `named_in_text` added for basename mentions |

The `module` fix: `lean/<pkg>/<pkg>/<File>.lean` → `<pkg>.<File>` (strip the
Lake project directory, remove `.lean`, replace `/` with `.`). The old code
took the directory path instead of the file path.

The `hypotheses` fix: only parenthesized groups containing `:` are returned.
Parenthesized fragments from the conclusion type (e.g. `(1 - ρ)` in
`β / (1 - ρ)`) are excluded. This is a heuristic text extraction, not a Lean
parser; it does not resolve `variable` binders or implicit arguments. The
`conclusion` field is the result type after the final top-level `:`.

The tool remains **byte-identical across runs** (verified 2026-12-04T23:53:24Z).

---

## 7. Uncited counts — both numbers, with search scope (REVIEW-1 F5)

| search | count | scope |
|---|---:|---|
| not path-cited in any field | **49 of 55** | full `lean/` path, no whitespace, in any `claims.csv` field |
| basename-mentioned in claim text | 13 of 55 | filename (e.g. `Freeze.lean`) appearing in any claim field text |
| **named nowhere** | **42 of 55** | neither path-cited nor basename-mentioned |

The 6 path-cited files are: `FreezeCore.lean`, `AIEFProofs.lean` (root),
`ControllerFiber.lean`, and three `AIEFProofsKn` files.

The 7 files basename-mentioned but not path-cited are: `Freeze.lean` and
`WeightUpdate.lean` (GateCore, named in `RES-FREEZE-GATED`'s caveat);
`Basic.lean`, `Smoke.lean`, `CompleteGraphIncidence.lean` (AIEFProofs, named in
`LEAN-R4` / `LEAN-KN-01` notes); and two `Pinned/` copies in GateCore whose
basenames collide with the AIEFProofs originals (false positives from basename
matching). `ControllerFiberProjector` and `ControllerFiberQuotient` are named
in `LEAN-R4`'s statement as module names without the `.lean` suffix, so the
basename search misses them; the review's "about 42" accounts for this.

The original's "49 of 55 cited by nothing in any field" was too strong. The
correct statement is: **49 of 55 are not path-cited in `supporting_artifacts`
or any other field by full `lean/` path; 42 of 55 are named nowhere by path or
by filename.**

---

## 8. Gronwall wording fix (REVIEW-1 F10)

The original said "zero ledger rows, zero mentions in any field of any claim."
The second clause is too strong. `GronwallEnvelope.lean` is:

- imported at `lean/AIEFGateCore/AIEFGateCore.lean:39`,
- listed in `registry/artifacts_current.csv`,
- documented in `lean/AIEFGateCore/README.md` line 43.

The correct statement is: **no `claims.csv` row mentions it.** P5 stands with
this wording.

---

## 9. Bug 8 — searched the cited file only (REVIEW-1 F12)

The L2 verdict for `LEAN-FREEZE-CORE` checked only `FreezeCore.lean` (the file
in `supporting_artifacts`) and concluded "no Lean theorem covers the T-form."
The T-form is in `AIEFGateCore/WeightUpdate.lean`, which `RES-FREEZE-GATED`'s
caveat names. A verdict about "Lean" that searches one file is a verdict about
that file.

**Procedural fix:** L2 must search the package the caveat points to, not only
the artifact the claim lists. The tool is unchanged (it correctly reports
per-file coverage); the fix is in the L2 method. Recorded as bug 8 in the tool
docstring.

---

## 10. REVIEW-1a correction 2 — discrepancy note

REVIEW-1a correction 2 states: "FreezeCore `edge_eventually_off` has no
`0 ≤ B 0` hypothesis; nonnegativity comes from `max 0` and `lam ≥ 0`. Only
`edge_eventually_on` needs `hB0`."

At `17305c9`, `FreezeCore.lean:85-86` shows:

```lean
theorem edge_eventually_off (B u lam : ℕ → ℝ) (h U Bc : ℝ)
    (hh0 : 0 < h) (hh1 : h < 1) (hB0 : 0 ≤ B 0)
```

and `edge_eventually_on` (line 113-117) also carries `(hB0 : 0 ≤ B 0)`. Both
theorems have the hypothesis. The hypothesis is used only for the base case
`n = 0` in the nonnegativity induction (`| zero => exact hB0`); for `n ≥ 1`,
nonnegativity follows from `hrec`, `lam ≥ 0`, and `max 0`. So the re-indexing
argument holds (for `T ≥ 1`, `0 ≤ B T` is automatic), but the literal claim
that `edge_eventually_off` has no `0 ≤ B 0` hypothesis is not what the file
at `17305c9` shows. The Lead may have been thinking of `eventually_off`
(line 54), which indeed has no `0 ≤ x 0` hypothesis.

This does not affect any verdict. It is recorded for accuracy.

---

## 11. L3 row 1 — DIFFERS vs NOT CONNECTED (REVIEW-1 F11)

The original marked L3 row 1 (`FreezeCore.edge_eventually_off`) as **DIFFERS**
because `lam` is arbitrary in `[0,1]` and never connected to
`cap/(row_sum+ε)`. The review notes this is "arguably NOT CONNECTED (the Lean
takes `lam` as arbitrary on purpose)."

The distinction: **DIFFERS** implies the Lean and engine attempt the same thing
and disagree; **NOT CONNECTED** means the Lean does not attempt the connection.
`FreezeCore.lean`'s header states: "the forcing `u` is an arbitrary sequence"
and "the link from lambda to the engine gate" is unformalised. The Lean is
deliberately gate-independent. **NOT CONNECTED** is the more accurate verdict.
The original's "DIFFERS" is superseded.

Rows 4–6 were already marked as not line-checked in the original and remain so.

---

## 12. NOT RUN / verification limits

- `lake build` — **NOT RUN** (no toolchain).
- `#print axioms` — **NOT RUN**.
- CI log inspection — **Lead-read only** (see §5). Job statuses self-verified;
  log contents not independently read from this sandbox.
- Semantic equivalence of Lean `def`s to Python function bodies — not
  established for any L3 row.
- The per-constant gap between source declarations (1,151) and CI audited
  constants (1,471 gate / 1,851 axiom-audit) — **UNEXPLAINED** without a Lean
  run.

---

## 13. Stop point

Corrections complete. **Stopping here.** GateCore coverage (1,009 source
declarations, 42 named-nowhere files) is not begun, per the instruction "No
GateCore coverage yet."
