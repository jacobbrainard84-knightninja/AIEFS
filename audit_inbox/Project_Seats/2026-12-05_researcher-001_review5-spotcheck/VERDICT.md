# Researcher 001 (Second Auditor): spot-check of REVIEW-5 and lift `124c580`

Date: 2026-12-05 02:06 GMT. Checker: Researcher 001 (Second Auditor). Not an author of the files checked.
Targets: lift `124c580` (Integrator Part A finish + Chronicler Wave 2 errata); REVIEW-5 at `7dddc62`
(`Arena_Integrator_01/Lead Direction/2026-12-05_REVIEW-5_wave2-partA-finish.md`).
Subject for Lean counts and quotes: `main` `f1ea145`. Method: no deposited script, no Lean build, no engine run.
This is a spot-check, not a full re-audit of REVIEW-5.

## Verdict: CLEAN WITH NOTES

The lift is add-only and byte-identical. The quotes, line numbers and GateCore `.lean` counts I checked
match REVIEW-5. The notes are small: TRIAGE compresses the 41/40 scope, and the first Integrator file still
uses "superseded" for the GateOn refutation (REVIEW-5 already says to read the addendum with it).

## 1. Lift `124c580`

Parent `05e6f8e`. Six files, all `A`, no `M`/`D`. No earlier lifted copies were replaced.
The 26 files from `0dbbabe` still have the same blob hashes at `124c580` and at `7dddc62`.

| Source | Files | Blob match |
|---|---|---|
| `arena/d4a487cc-aiefs` @ `23a4b21` | 2: `REVIEW3_PARTA_COMPLETION_2026-12-05.md`, `REVIEW3A_PARTA_ADDENDUM_2026-12-05.md` under `Arena_Integrator_01/2026-12-05_wave2_gatecore/` | yes, both |
| `arena/52cc6689-aiefs` @ `12a926b` | 4: `ERRATA_2026-12-05.md`, `PREDECLARATION_2026-12-05.md`, `evidence_files/errata_counts.txt`, `evidence_files/errata_refs.txt` under `Arena_Chronicler_Inbox/2026-12-05_errata_review4/` | yes, all four |

No other files in the commit. `7dddc62` is a normal child: adds REVIEW-5 and one TRIAGE/STATE line each (plus a TRIAGE addendum line). No history rewrite.

## 2. Quotes and line numbers (spot-check)

Eleven fenced signatures in `REVIEW3_PARTA_COMPLETION_2026-12-05.md` were compared to the source at `f1ea145`
(whitespace normalised). All eleven are verbatim, including the three previously misquoted:

- `Freeze.eventually_on` (L78): now `ρ * x n + β ≤ x (n + 1)` (was `≥`).
- `MatrixPhaseBridge.matrix_head_direction` (L113): now `dt * ∑` (was `*/`).
- `WeightUpdate.onGap_iff` (L451): now binds `hS` (was `hS0`).

Gronwall (previously unquoted): `false_upper_no_rho_nonneg` (334), `false_upper_no_lam_le_one`,
`false_lower_no_kappa_nonneg`, `false_envelope_gamma_dt_gt_one`, `false_upper_geom_rho_one`,
`false_variant_gate_after_drive` (501). Also `DiscreteHalanay.qE_val` (529) and `uLate_nonneg` (640).

Seven line numbers checked against source, the Integrator JSON (blob unchanged from `0dbbabe`), the
completion index, and (where present) the heading: `eventually_on` 78, `matrix_head_direction` 113,
`onGap_iff` 451, `uLate_nonneg` 640 (not the handoff's 674), `geom_chrono` 238, `false_upper_no_rho_nonneg`
334, `false_variant_gate_after_drive` 501. All seven agree. I did not re-check all 209.

A glance at the four replacement draft rows: Bridge now points at copies under `Pinned/` and marks the
textual check NOT RUN; Halanay has `n ≥ d` and limits `false_decay_at_q_one` to the decay corollary;
floor row says 13 `false_*` and names a feasible state and drive-row bounds. No overreach found in the glance.

## 3. `.lean` counts: 41/40 at `17305c9` — CONFIRMED; withdrawal overstated — CONFIRMED

My counts (tracked `.lean` files only):

| Ref | `lean/AIEFGateCore/AIEFGateCore/` (modules, including `Pinned/`) | `lean/AIEFGateCore/` (package, including root `AIEFGateCore.lean`) | whole tree | under `lean/` |
|---|---:|---:|---:|---:|
| `17305c9` | **40** (36 + 4 Pinned) | **41** | 60 | 55 |
| `f1ea145` | **41** (37 + 4; +`DiscreteHalanay.lean`) | **42** | 61 | 56 |

REVIEW-5's table is right. "41 / 40" are the GateCore package / module-directory counts at `17305c9`.
After H13 those become 42 / 41 at `f1ea145`. The errata's "I could not reconstruct any scope that yields
41 or 40" is wrong: it reports `lean/AIEFGateCore/**` as 42 (the `f1ea145` package) and does not add its
own 36+4 / 37+4 subdirectory split, and it does not list the `17305c9` package count of 41. Whole-tree
61 / 60 and 56 / 55 under `lean/` also match. Do not withdraw 41 / 40.

Note only: TRIAGE's clause "41/40 are the GateCore directory at 17305c9 / f1ea145" compresses two refs
into one pair. REVIEW-5's body is the right statement (41/40 at `17305c9`, 42/41 at `f1ea145`).

## 4. REVIEW-3 corrections C1–C6 (glance only)

`05e6f8e` (REVIEW-3a) records C1–C6 as accepted, with a precision on C1 that some WeightUpdate rows
already had a Says sentence (I did not re-count those sentences this run). REVIEW-5 and the two new
Integrator files reflect the corrections that apply to this finish:

- C1: 14 Gronwall signatures fenced; Says / does-NOT-say claimed for the 44 (I verified the fences I
  sampled, not all 44 sentences).
- C2: file-level 64/145, literal-name 7/202, prose 8/201, stated as named rules; "inverted" is not reused.
- C3: accepted in REVIEW-3a (header arithmetic); not a live issue in the new files.
- C4: `lean/AIEFGateCore` in two caveat fields, not in `supporting_artifacts`.
- C5: `uLate_nonneg` given as 640.
- C6: the addendum splits "nowhere else" (superseded, not refuted) from the GateOn sentence (refuted).
  The first Integrator file still says the GateOn claim is "superseded"; REVIEW-5 already flags that
  both files must be read together.

## Limits

Spot-check only. I did not re-verify Chronicler errata items 1, 2, 4 or 5, the 209-row index as a whole,
or REVIEW-5's stamp/honesty claims. No UNEXPLAINED anomalies in what I checked.
