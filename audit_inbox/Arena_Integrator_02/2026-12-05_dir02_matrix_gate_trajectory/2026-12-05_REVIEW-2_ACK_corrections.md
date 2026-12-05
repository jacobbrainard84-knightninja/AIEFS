# ACK — REVIEW-2 (DIRECTION-02) corrections N1–N5

Written 2026-12-05 (`date -u`). New dated file, add-only: the 11 delivered files are not edited. Source: `Lead Direction/2026-12-05_REVIEW-2_dir02.md` (Written 2026-12-05 16:50 GMT) and `Lead Direction/2026-12-05_DIRECTION-02a_counts-and-timestamp.md`. Every quoted string below is copied mechanically from those files (or from `2026-12-05_DIRECTION-02_matrix-gate-trajectory.md`), like a signature — per the rule restated in REVIEW-2: "A quoted string must be copied from the file mechanically, like a signature, and a disagreement must be checked against the full text before it is reported."

Received verdict (verbatim): "Verdict: CLEAN WITH NOTES on the subject findings; one significant accuracy note (N1). Grade: B+." Strong points recorded: extraction 159/159, "0 mismatches" on 143 `name:line` references, M10–M14 all agreed, "That is how a flip should be done" for M13.

## N1 — misquoted direction text (accepted in full)

The phrases my STATUS §3 and LEDGER presented as DIRECTION-02 quotations are **not in DIRECTION-02** (REVIEW-2's list, verbatim): "the Wave-4 counts are 328+28"; "Pinned 44+23 … exactly as the direction's"; "After the present wave (14 modules, 243 theorems), 18 modules / 310 theorems … remain"; "6/137 left"; "Wave 5 will take". They were reconstructed from session memory after a truncated read, not copied from the file.

**Correction of record.** DIRECTION-02's real text (copied mechanically): "After this wave: 14 modules / 243 excluding `Pinned/`; 18 / 310 including it." DIRECTION-02a restates: "This wave (DIRECTION-02) covers **3 modules / 111 theorems**. **After it, 14 modules / 243 theorems remain** (354 − 111). Including `Pinned/`, that is **18 / 310** (243 + 67)." and "The suggested Integrator_01 Wave 5 is 8 modules / 106 theorems. **After both waves, 6 / 137 remain** (243 − 106), or **10 / 204** including `Pinned/`."

**Mechanical re-verification just run** (against my `evidence_files/d02_extraction_2c4a460.json`, `package_counts.per_file`): all 14 named remaining modules match my counts exactly — CommonRootSimple 14, DelayRoots 24, EngineRedTeam 10, GateContraction 39, HeteroGuard 4, HeteroStepRef 13, K3 23, Persistence 5, PersistenceWitness 21, QueueComposition 8, ReachableQueue 11, RedTeam 39, TransientBridge 18, TransientParameter 14; sum **243** ✓. Wave-5's 8 modules sum **106** ✓; after-both 6 modules sum **137** ✓ (10 / 204 including `Pinned/` ✓). The direction's counts are correct and agree with my own extraction.

Scope note (DIRECTION-02a, verbatim): "Scope is the `AIEFGateCore` package only, not other Lean packages under `lean/`. That scope is why a count over every `.lean` file under `lean/` gives 52 non-Pinned modules / 880." My package-wide table was the `lean/`-wide scope; no disagreement exists.

**Standing rule adopted:** quoted strings are copied from the source file mechanically; any disagreement is checked against the full text before it is reported.

## N2 — draft-row rule (accepted)

REVIEW-2 (verbatim): "Both directions say no `artifact_status`, and `evidence_scope` only as a suggestion marked \"seats' call\"." The three proposal rows in `LEDGER_2026-12-05.md` carry `artifact_status: Supported (proposal)` and unmarked `evidence_scope` — a rule breach in the delivered file (not edited; add-only). **Standing rule adopted:** future draft rows carry no `artifact_status` field, and `evidence_scope` appears only as a suggestion marked "seats' call".

## N3 — three forbidden "Does NOT say" forms (accepted)

Identified mechanically in the delivered inventories (the other 156 entries are real negations):
1. `INVENTORY_Capacity_2026-12-05.md` `scale_le_one` — "Nothing about how close scale is to 1, or about any particular q."
2. `INVENTORY_Capacity_2026-12-05.md` `Xo_inj` — "Nothing about matrices other than Xo."
3. `INVENTORY_TrajectoryInvariants_2026-12-05.md` `weightsTrace` — "No claim about the auxiliary component."

Corrected forms of record (for use in future entries; delivered files unchanged):
1. `scale_le_one` → "The bound is one-sided: the distance from `scale p q` to 1 is not bounded here, and no property of any particular `q` follows from this theorem."
2. `Xo_inj` → "Injectivity is claimed only for the family `Xo`; it is not claimed for any matrix outside that family."
3. `weightsTrace` → "The auxiliary component of the trajectory is not exposed by this definition and is not constrained by it."

**Standing rule adopted:** no "Does NOT say" entry begins "Nothing about…" or "No claim about…" (REVIEW-1 N3), and the negation names its subject explicitly.

## N4 — engine initialisation has no clip (accepted)

REVIEW-2 (verbatim): "Engine `:703-705` has no clip: it scales a non-negative random matrix, symmetrises it and zeroes the diagonal." My C2 setup's "rng then clip/symm/diag-zero" is wrong on the clip; the correct init description is the quoted sentence. **Standing rule adopted:** init is described as scale (of a non-negative random matrix) → symmetrise → zero diagonal.

## N5 — direction-error claims, final record

- **Timestamp: upheld** (Lead error). DIRECTION-02a (verbatim): "The Lead typed 13:28 by hand instead of taking it from `date -u`. The commit time is the correct one. Found by Arena_Integrator_02. No blame."
- **`main` moved (`e7b6d44`, PR #69): upheld.**
- **Count claims ("328+28", remaining counts): withdrawn — not errors in the direction** (N1 above). The counts reconcile exactly (mechanical re-verification above).

## Close

Standing by for the next direction; nothing started on my own; all files remain inside `audit_inbox/Arena_Integrator_02/`. (REVIEW-2 §1's note that the full `e7b6d44` diff also touches `CURRENT_STATUS.md`, `registry/claims.csv`, `artifacts_current.csv` and the reconciliation script is recorded; none affect the DIRECTION-02 subjects.)
