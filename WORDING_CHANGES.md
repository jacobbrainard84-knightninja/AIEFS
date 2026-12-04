# Wording changes: ledger and docs (branch `wording/ledger-fixes-2026-12-04`, from `main` c210c69)

Author: Auditor Seat 002 (Lead Auditor). Auditor and PR opener: Researcher 001 (the Second Auditor). The owner's merge is the approval.
Authority: the owner delegated wording fixes 1-3 to the seats under dual control on 2026-11-29 (21:33 GMT). Item 4 (Lean 4.36 / LeanBlueprint) stays with the owner and is **not** touched here.
No claim status changed (`artifact_status` is the same on every row). Every edit narrows or corrects wording; none widens a claim.
Method: `registry/claims.csv` and `registry/lineage_reconciliation.csv` were **regenerated** by `python3 registry/reconciliation/build_claims_reconciliation.py` after editing its text tables (the script is idempotent: it reproduced `main`'s files byte for byte before any edit). Nothing in `claims.csv` was edited by hand. The engine (sha256 `ca4593fd…acdede`) and all hash-pinned files are unchanged. Times are GMT.

Sources: **E27** = `ERRATA_2026-10-28.md` section E27. **Engine** = `aief_experiment_engine_v1.py` L811-812 (`scale = np.minimum(1.0, capacity/(row_sum_pre+eps))`; `B_unprojected * np.minimum.outer(scale, scale)`).

## 1. Gate label and stale-row nits

| Where (line at c210c69) | Old | New | Evidence |
|---|---|---|---|
| `claims.csv` L47 AUD-GATE statement | "s_i = min(1, c/(q_i+eps)) is node-strength multiplicative normalisation" | "scales each edge (i, j) by min(s_i, s_j) ... per-edge min-endpoint capacity scaling, min(s_i, s_j) (E27); reduces to per-node multiplicative normalisation only where the endpoint scales on a row are equal"; E27 added to supporting artifacts | E27 (Miller-MacKay rule is one factor per cell; W1/W2 exact witnesses); Engine L811-812. E27 states idempotence and the no-go use the min form, so status and content are unchanged |
| `claims.csv` L11 CF02 statement | "gated (node-strength-normalised) output" | "gated (per-edge min-endpoint capacity scaling, min(s_i, s_j)) output" | E27 ("CF02's interior claim holds") |
| `lineage_reconciliation.csv` rows 5-7 note | "the gate is multiplicative normalisation, not a projection" | "the gate is per-edge min-endpoint capacity scaling (E27), not a projection" | same |
| `README.md` capacity gate bullet; `CURRENT_STATUS.md` L93 | "multiplicative normalisation" / "node-strength normalisation" | per-edge min-endpoint capacity scaling, with the equal-scale caveat | same |
| `claims.csv` L50 AUD-RATELAW (caveat and `audited_qualifier`) | status `Supported` with text saying the residual is UNEXPLAINED, and no qualifier saying so | caveat and qualifier now say: the ~2e-8 residual stays UNEXPLAINED (E22); "Supported" covers the conditional identity (a)-(e) and the numerical agreement within the stated bounds, not an explanation of the residual. **`artifact_status` left `Supported`** | the row's own text ("so the label stays UNEXPLAINED") and E22; **open point: whether to downgrade `artifact_status` is a decision for the auditor/owner (see "Not resolved")** |
| `claims.csv` L70 LEAN-KN-01 note | "it is not yet built by .github/workflows/lean.yml" | built there as the required `lean (AIEFProofsKn)` row as of main c210c69 | `.github/workflows/lean.yml` matrix (`required: true`); `lean/AIEFProofsKn/README.md` lines 79-81 |
| `claims.csv` L71 LEAN-FREEZE-CORE caveat and `audited_qualifier` | "Branch-only ... not yet on main" | on main (PR #3, merge 2e55eb5); required `lean (AIEFFreezeCore)` row; "Not formalized" scoped to `lean/AIEFFreezeCore`, pointing to GateCore | `git ls-tree c210c69 lean/AIEFFreezeCore`; `lean.yml` matrix. `CURRENT_STATUS.md` L136 "branch only" fixed the same way |
| `claims.csv` L72 RES-FREEZE-GATED statement | "the engine init satisfies this" | "satisfies this only at the production config, B_init_scale = 5e-4, and does not enforce it: REPORT.md (H0)" | `research/freezing/REPORT.md` (H0), lines 8, 149; Engine `initialize_state` (B = B_init_scale * rand, symmetrised, no projection); `FROZEN_B_INIT_SCALE = 0.0005` |
| `claims.csv` L72 RES-FREEZE-GATED caveat | "Not in Lean except the per-edge core (LEAN-FREEZE-CORE)." | partial Lean coverage named: GateCore `Freeze.lean` (restatement, additive-drive form), `WeightUpdate.lean` (Lemma 1 upper sandwich of the proposal row sum, per-edge exists-N OFF/ON on the engine matrix step; hypotheses on D are tail bands the engine is not shown to meet). Thms 2-3 as stated, explicit N and Cor 4 stay "not in Lean" | headers of `lean/AIEFGateCore/AIEFGateCore/WeightUpdate.lean` and `Freeze.lean` |
| `README.md` L5 | "a small Lean 4 proof" | four Lean 4 projects named; later projects marked as required CI rows | `lean/` has 4 projects; `lean.yml` matrix |
| `lean/AIEFGateCore/README.md` counts | "Local result 2026-11-09 ... 2149 jobs ... 439 declarations" presented as the result; "86 mutants (52 + 34)" | first marked as a historical P3-stage snapshot; "86" marked as the P6-stage count, with the current list sizes added: `MUTANTS` 135, `DEF_MUTANTS` 91, `EQUIV_CONTROLS` 23, `TYPO_CONTROLS` 4, `KNOWN_SURVIVORS` 1 | counted by importing `research/lean_gate/lean_mutation_check.py` at c210c69. **A list size, not a fresh mutation or gate run**; no new jobs/declaration count is claimed |

## 2. kappa

Ledger definition: `kappa_k := r_B,k - 1/T_w` (`kappa_exact = r_B_frozen - r_g` in `AI Agent Audits/evidence/scripts/analyze_kappa_tw.py`; AIEFS_audit_response_2.md section 2.2 "kappa_k = r_B,k - r_g, r_g = -log(alpha)/dt = 1/T_w").

| Where | Old | New | Evidence |
|---|---|---|---|
| L50 AUD-RATELAW statement | "kappa_k = k*eta/c - 1/T_w is its dt, eps -> 0 limit" | "kappa_k := r_B,k - 1/T_w ...; the closed form k*eta/c - 1/T_w is the continuous approximation of kappa_k that drops the dt and eps terms; measured gap in AUD-KAPPA-TW" | definition above; `kappa_tw_summary.json` |
| L51 AUD-KAPPA-TW statement | "kappa_k(T_w) = k*eta/c - 1/T_w ... matches the discrete rate within 5.3e-6 ... and the continuous form within 4.5e-4" | kappa defined as above; "5.3e-6" attached to the **discrete** closed form (r_B,k = ln(1 + dt*x)/dt, x = k*eta/(c(1 - gamma*dt))) and "4.5e-4" to the **continuous** k*eta/c - 1/T_w; added: "Because 1/T_w is subtracted exactly, this tests only the k*eta/c component (r_B,k)"; "2*eta/c - 1/T_w (0.069182) is the continuous k = 2 value" | `kappa_tw_summary.json`: `max_abs_err_kappa_vs_disc` 5.26e-6, `max_abs_err_kappa_vs_cont` 4.47e-4; `analyze_kappa_tw.py` lines 12, 19-20, 29-30 (`kappa_formula_cont = k*eta/c - 1/T_w`, `kappa_formula_disc = rdisc - r_g`). The old text had the two forms swapped; the **numbers are unchanged** |
| L51 caveat and `audited_qualifier` | (none) | "tests only the k*eta/c component"; five T_w values (rho 0.5..2); agreement is not evidence about the 1/T_w term | same |
| `lineage_reconciliation.csv` row 21 note | "The 0.06913 envelope **equals** the k = 2 value 2eta/c - 1/T_w = 0.069182" | "is close to, not equal to, the continuous k = 2 closed form" | 0.06913 vs 0.069182 differ at the 5e-5 level; the note's own later numbers (0.0691196 vs 0.0691217) |
| `README.md` rate-law bullet | "kappa_k = k*eta/c - 1/T_w ... matches the discrete rate within 5.3e-6" | same re-labelling and narrowing as L51 | same |
| `CURRENT_STATUS.md` rate-law bullet | "The closed form kappa_k = k*eta/c - 1/T_w needs further ideal hypotheses." | closed form approximates kappa_k := r_B,k - 1/T_w; the audit tests only its k*eta/c component | same |

Algebra check (done by hand, for the discrete form): at eps = 0, lambda_k = (1 - gamma*dt)c/(c + dt(k*eta - gamma*c)) = 1/(1 + dt*x) with x = k*eta/(c(1 - gamma*dt)), so -ln(lambda_k)/dt = ln(1 + dt*x)/dt, which is `rdisc` in `analyze_kappa_tw.py`.

## 3. H12

`research/hebbian_contrast/NOTE.md` section 3 (and the docstring of `energy_redteam_h12.py`, comment only). "validated domain" appeared three times. In two places (NOTE.md L47, script docstring) it meant "the domain `ModelConfig.validate()` accepts" (tau = 0 is rejected), so a literal swap to "tested domain" would have inverted the meaning; those now say "the domain that `validate()` accepts". The overclaim was NOTE.md L75 ("the result does not depend on leaving the validated domain"). It now says the increases also appear at one engine-legal point (tau = dt) and names the exact tested grid, read from `energy_redteam_h12.py` (`SEEDS = range(5)`, `STEPS = 9000`, `run()`, `tau_dt_observation()`): `DEFAULT_MODEL_CONFIG` with only tau and omega changed; seeds 0-4; at most 9000 steps, pre-gate only; tau in {0, dt = 0.01}; omega = production mean in all 12 nodes (rotating frame) or production heterogeneous omega (lab frame, tau = 0 only); the tau = dt sibling is identical-omega rotating frame only; nothing else was run. No numbers changed.

## 4. Not resolved / for the auditor

- AUD-RATELAW: `artifact_status` stays `Supported` with the UNEXPLAINED residual stated in the qualifier and caveat. Downgrading to another vocabulary value is a status decision this branch did not make.
- `audit_inbox` briefing rows (NORTH_STAR AUD-RATELAW/LEAN-FREEZE-CORE/RES-FREEZE-GATED stale-wording notes, STATE owner-items) live on `audit-inbox`, not in this branch. They go stale only after this merges; update them then.
- `CURRENT_STATUS.md` has other stale parts (header date 2026-10-23, `lean/AIEFProofsKn` "research branch" paragraph, "75 rows"). Left alone: out of this batch.
- Lean 4.36 / LeanBlueprint: owner's, untouched.
