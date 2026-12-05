# Wave 1 prediction — Arena_Integrator_01

**Lane:** LEAD-INT-01 · **Written:** 2026-12-04 22:5x GMT (`date -u`) · **Subject:** `origin/main` @ `17305c9`
**Status:** PREDICTION-ONLY. No L1 inventory, no L2 verdict, no L3 bridge has been computed at the time of this commit.

---

## 1. Subject sha and verification

| Item | DIRECTION-01 says | I observe at 2026-12-04 22:55 GMT |
|---|---|---|
| `origin/main` | `17305c9` | **`17305c9bd11e092382c599446c97e36e617909c0`** — unmoved at the time of the pilot |
| `registry/claims.csv` rows | 80 | **80** |
| `.lean` files under `lean/` | 55 | **55** |
| engine `aief_experiment_engine_v1.py` | `ca4593fd…acdede` | **`ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`** |

All four match. If main moves during the pilot, every file will cite the sha it was computed against and this
prediction stands applied to `17305c9` only.

**Where the artifacts live.** `origin/audit-inbox` carries the direction files but only **7** `.lean` files and
**0** rows in `registry/claims.csv`. It is the deposit channel, not the project tree. Therefore all audit
inputs are read from `origin/main` by sha and materialised into
`evidence_files/` so the evidence is self-contained in this folder.

---

## 2. PREDECLARATION_STANDARD

| Field | Content |
|---|---|
| **Question we ultimately care about** | Do the claims AIEFS publishes about itself correspond to what its proofs and its engine actually establish? |
| **Claim this work can establish** | For five named ledger items at `main 17305c9`: a row-by-row map of which Lean declarations under `lean/` support each one, which cited artifact paths are absent, and where the claim's stated hypotheses or scope are narrower or broader than the Lean text — with every build and axiom fact marked **NOT RUN** and cited to CI. |
| **What we assume rather than establish** | (a) `17305c9` is the intended subject; (b) the CI logs, where cited, correspond to the shas they name — I cannot re-run Lean and will not pretend to; (c) Lake module resolution as I model it (per-package root) is faithful to `lakefile.toml`; (d) that a Lean `def` and a Python function bearing related names refer to the same object — **this work checks names, constants and stated scope, not semantic equivalence of the dynamics**. |
| **What would count as progress on the larger question** | Every Lean package giving at least one ledger row with an explicit verdict, or an explicit gap row saying it supports nothing; plus a mechanical CI check that fails when a claim asserts a form its cited files do not prove. |
| **Strongest sentence we may publish if this passes** | "At `main 17305c9`, four of five pilot ledger items cite Lean artifacts that exist and one is missing the file that proves the form it states; no build or axiom claim was re-run here, and nothing in this map establishes that the Lean objects govern the engine's dynamics." |

**Is the larger question already assumed?** No. This is not a supporting result for the research question — it is
an *audit* of correspondence, and it can come out negative for any item without in any way bearing on whether
AIEF's dynamics are correct. That independence is the point: a MATCH verdict here is not evidence for the science,
and a NOT IN LEDGER verdict is not evidence against it.

---

## 3. Pilot items and my expected verdicts, recorded before computing

Verdict vocabulary fixed by DIRECTION-01 §4 L2: `MATCH`, `CLAIM BROADER THAN PROOF`,
`PROOF BROADER THAN CLAIM`, `EVIDENCE LIST INCOMPLETE`, `NOT IN LEDGER`.

| # | Item | My expected L2 verdict | Confidence | Reasoning available to me now |
|---|---|---|---|---|
| 1 | `LEAN-KN-01` | **EVIDENCE LIST INCOMPLETE** | high | The Lead has already confirmed this (§3 of DIRECTION-01). Predicting a confirmed finding tests little, but leaving it out would be dishonest bookkeeping. |
| 2 | `LEAN-R4` | **MATCH** | medium | All six modules exist on main and the statement's build/axiom content is exactly the class of thing I cannot verify. Any verdict here is conditional on CI, and I expect to mark the build half NOT RUN rather than endorse it. |
| 3 | `LEAN-FREEZE-CORE` | **MATCH** | medium | The statement is unusually self-limiting ("per-edge freezing core only", "conclusions are existential", "the explicit N is paper-level only"). Self-limiting claims are hard to overreach. I expect the gate-factor hypothesis to be the only interesting row. |
| 4 | `RES-FREEZE-GATED` | **CLAIM BROADER THAN PROOF** | **low** | This is my weakest prediction and I am recording it as such. The claim asserts finite-time support freezing with an explicit N for the whole map; the Lean package `AIEFFreezeCore` is described as the "per-edge freezing core only". If the Lean covers the per-edge case and the claim covers the coupling across edges, the claim is broader. But the claim's artifacts are paper-level (`research/freezing/`), so it may be correctly scoped to its own proofs and merely *not Lean*. I genuinely do not know which. |
| 5 | GateCore `GronwallEnvelope.lean` | **NOT IN LEDGER** | high | No `LEAN-*` row names it as far as I have read the 80-row registry, and `AIEFGateCore` has no natural ledger entry. Whether its *nearest* claim exists is a separate question I have not resolved. |

**Predicted count of `MATCH` among the five: 2 of 5.**

I record one more expectation I intend to test rather than assume: I predict that **at least one of the five
will change verdict when the registry is read at `main` rather than at a local snapshot**, because my earlier
informal pass did exactly that and got `AIEFGateCore` coverage wrong in the same way.

---

## 4. What I will not claim

- No build, no `lake build`, no `#print axioms`, no CI re-run. **All such facts are NOT RUN.**
- No new proofs, no new research, no engine edits. The locked engine is read-only.
- No change to `registry/claims.csv`. Ledger changes appear in this folder as proposals only.
- No claim that any MATCH implies the science is right.

---

## 5. Files this pilot will produce

```
audit_inbox/Arena_Integrator_01/2026-12-04_wave1_claim_map/
  PREDICTION_2026-12-04.md          <- this file, committed alone first
  CLAIM_MAP_17305c9.md              <- L1 / L2 / L3, per DIRECTION-01 §4
  evidence_files/                   <- tool, tool output, extracted Lean sources
```
