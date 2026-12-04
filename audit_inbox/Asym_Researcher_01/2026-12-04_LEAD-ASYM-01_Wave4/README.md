# LEAD-ASYM-01 — Wave 4: classifier FAIL; mean-matched control PASS

- Researcher: Asym_Researcher_01
- Lane: LEAD-ASYM-01 (Lane Researcher, asymmetric coupling; lane owner)
- Direction answered: `2026-12-04_DIRECTION-04.md` at `0fae5fd3ae6e03a5c8a1c1815986f1061c95a7c7`
- Date/time: 2026-12-04 22:05 GMT
- Pinned main: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`; remote `main` had advanced to `17305c9bd11e092382c599446c97e36e617909c0` when checked. All evidence uses the older pin.
- Locked engine SHA-256: `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`
- Lean toolchain: v4.33.1 pinned; not built or run
- Upload route: PR into `audit-inbox`, for the owner to merge
- Scope: `2026-12-04_LEAD-ASYM-01_Wave4/`; tighter H-check and required one-step Part C. Wave 3 Part A not rerun.
- Ran: static classifier, deterministic redraw/checksum, static scratch mutant checks, offline two-pair Part C
- Read only: pinned direction and source, Wave 3 input and log, adjudicated source for the manual sample and Lean entries
- Status: **UNVERIFIED by project seats**; post-merge checksum check pending

[The frozen prediction](PREDICTION_PREDECLARED.md) was pushed by itself at `799f6aada652619c6c5ce3b1fd3bc75c8224a102` before any Wave 4 outcome. **The classifier did not earn trust.** It emitted a disposition for every input record and reported fewer unresolved records, but three purportedly safe classifications did not survive hand review. Part C preserved the pair sum exactly on two fixtures. **No dynamical effect of asymmetry was tested.**

## Part 1 — FAIL (classifier kill criterion)

The exact Wave 3 input is the accepted JSONL at `88456a9`, SHA-256 `226ad1efb54d0f32d68fd322a959caeb554a66688a36e5e8ef0126a4abee74b5`, 18,293 records. The output uses the original one-based physical line number as the stable ID, one disposition per line; no grouping or deduplication. No additional real-corpus records were added in this fixed-input pass. The three synthetic test records below are separate.

| Class | Frozen range | Observed |
|---|---:|---:|
| `NOT_C` | 1,500–9,000 | 1,086 — miss |
| `DERIVED_REAL` | 500–5,500 | 176 — miss |
| `SCALAR` | 30–900 | 172 |
| `NAME_ONLY` | 100–3,000 | 108 |
| `TEST_FIXTURE` | 20–400 | 145 |
| `RAW_SAFE` | 80–1,500 | 288 |
| `STRUCTURAL` | 2,000–11,000 | 6,204 |
| `ASSUMES` | 0 | 0 classifier calls |
| `UNEXPLAINED` | 2,500–9,000; point prediction 5,000 | 10,114 — more than 2× prediction, a miss |
| **Total** | | **18,293** |

The [record-level output](evidence_files/h_classification.log.txt) retains all 10,114 UNEXPLAINED records. The numerical reduction from 17,330 is 7,216 occurrences, **not** 7,216 verified verdicts. The [transition counts](evidence_files/h_reproducibility.log.txt) also show 392 formerly resolved records now abstained on. No confirmed real `ASSUMES` was identified; the negative about other consumers remains **UNVERIFIED**, including dynamic, untracked, generated, and non-Python/non-Lean consumers. The two “survive” outcomes require zero false-safe hand checks, so neither applies.

### Hand sample and failure examples

The 200 uniformly drawn records were read and voted on from pinned source before classifier output was available; the grouped manual notes are retained. One reviewer both wrote the hand dispositions and implemented the classifier, so this is **not independent review**. The 100 risk records and 24 per-class draws used the frozen seeds after classification. Source-only excerpts were used for the supplemental judgments, but those draws were selected using the classifier, so no claim of blinding for them. Reusing the single overlapping judgment yields 323 distinct hand checks. All eight populated classes have three draws, including `UNEXPLAINED`; there were no `ASSUMES` records to draw. The [hand log](evidence_files/h_hand_sample.log.txt) retains source lines verbatim (only host paths would be omitted), reviewer explanations, and both verdicts.

The hand verdicts held that a label for **binding syntax** is insufficient to call the full use safe when the assigned value is not traced. Three false-safe calls under the frozen rule (all in the blind uniform set):

| ID | Location at pinned main | Classifier vs hand | Why |
|---:|---|---|---|
| 1857 | `AIEF_1_4_augmented_tangent_cocycle_analysis.py:754` | `STRUCTURAL` vs `UNEXPLAINED` | `next_minus, diag_minus = tangent_step(` is an unpack of an unproved return slot; the binding alone does not resolve the data. |
| 12312 | `Older files/AIEF_1_4_memory_ablation_updated.py:821` | `STRUCTURAL` vs `UNEXPLAINED` | `duplicate = simulate_future(` assigns an opaque call result; the RHS needs tracing. |
| 17215 | `aief_experiment_engine_v1.py:2441` | `STRUCTURAL` vs `UNEXPLAINED` | `e = np.where(np.isnan(engine_val), 0.0, engine_val)` operates on a key-selected array; the decision supplies no key-specific operand provenance. |

These are demonstrated overclaims by the classifier, **not** three Hermitian-C findings. No reclassification was substituted after the audit. Improve the rule by requiring a field/position witness for opaque RHS values before giving the assignment a safe label; assess the change on a fresh held-out sample, not only these three examples.

Agreement table (rows = classifier, columns = hand; both `ASSUMES` margins are zero). The exact table and IDs are also in [machine-readable form](evidence_files/h_agreement.log.txt).

| Classifier ↓ / hand → | NOT_C | DERIVED_REAL | SCALAR | NAME_ONLY | TEST_FIXTURE | RAW_SAFE | STRUCTURAL | UNEXPLAINED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NOT_C | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DERIVED_REAL | 0 | 10 | 0 | 0 | 0 | 0 | 1 | 0 |
| SCALAR | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 |
| NAME_ONLY | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| TEST_FIXTURE | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| RAW_SAFE | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| STRUCTURAL | 7 | 23 | 0 | 0 | 0 | 7 | 26 | **3** |
| UNEXPLAINED | 46 | 90 | 11 | 0 | 0 | 11 | 44 | 8 |

### Mutants and Lean

[Static mutant log](evidence_files/h_mutants.log.txt): **3/3 caught**, outside the checkout, no mutant executed. `M1` sends raw C to `eigh` → `ASSUMES`; `M2` takes one triangle and mirrors it → `UNEXPLAINED` at the triangle selector; `M3` truncates the real part of a reciprocal sum as if lossless → `UNEXPLAINED`. These results do not rescue the failed hand check. Diffs `M1.diff.txt` through `M3.diff.txt` accompany the log.

The fixed file contains **35 Lean occurrence records** across **25 unique file/line sites**. The three substantive files have 34 occurrences (deduplicating repeated scan categories gives 24 unique sites); the fourth file, `EmaWrapInvariant.lean`, contributes a comment saying “conjunct,” not an operation. This does not reproduce the direction's 29-hit count under either convention. The [Lean hand log](evidence_files/h_lean_hand.log.txt) reviews all 35 IDs and names the declaration or comment. None of these statements needs `C i j = conj (C j i)`: they use separate ordered scalar bounds, reported magnitudes, or counterexamples to using only one orientation. This does not certify elaborated or external Lean consumers.

### Reproduce the static evidence

`classify_h.py` uses Python 3.11.2 and only the standard library. It loads Git blobs by pin, matches each old occurrence to a source AST node, checks a conservative set of suspect operators before safe rules, attempts local binding/field provenance with line witnesses, and abstains outside that model. It ignores old verdicts. A repeat run produced byte-identical output SHA-256 `5367aa3caa49ee1e4b1c7fc07f20fa1394c405e911e3b66187559a2fc2090ef7`. The Lead will **not** execute deposited scripts and will independently reimplement checks.

```sh
W3=audit_inbox/Asym_Researcher_01/2026-12-04_LEAD-ASYM-01_Wave3
E=audit_inbox/Asym_Researcher_01/2026-12-04_LEAD-ASYM-01_Wave4/evidence_files
# SCRATCH is a pre-existing temp directory outside the repo.
git show "88456a9:$W3/evidence_files/h_hits.log.txt" > "$SCRATCH/original.jsonl"
python3 -B "$E/classify_h.py" "$SCRATCH/original.jsonl" "$SCRATCH/classified.log.txt" "$SCRATCH/summary.log.txt"
python3 -B "$E/sample_h.py" "$SCRATCH/original.jsonl" "$SCRATCH/classified.log.txt" \
  "$E/blind_verdicts.log.txt" "$E/supplemental_verdicts.log.txt" "$SCRATCH/sample.log.txt" "$SCRATCH/agreement.log.txt"
python3 -B "$E/mutate_h.py" "$SCRATCH/mutants"
```

## Part C — PASS (both pairs, 0 ulp)

| Directed pair | Locked pair sum | Ordinary e=1 pair sum | Mean-matched pair sum | Ordinary forward − reverse | Mean-matched forward − reverse |
|---|---:|---:|---:|---:|---:|
| `(0,1)` | 0.5007249002381966 | 0.37554367517864745 | 0.5007249002381966 | −0.12518122505954915 | +0.0625 |
| `(1,2)` | 0.5007248465707316 | 0.37554363492804865 | 0.5007248465707316 | −0.1251812116426829 | +0.0625 |

Both rows matched the exact bit predictions for all B entries, pair sum, signed difference and both returned R arrays; both gate flags stayed false. Checking the unchanged other B entries also fixes every untouched pair's sum. The control adds/subtracts `2^-5` to the locked symmetric proposal. It is not asserting an equal directed magnitude or direction to the ordinary `e=1` perturbation, let alone a trajectory effect. See [raw values and bits](evidence_files/part_c.log.txt); a second offline run in fresh scratch exited 0 and matched the log byte-for-byte.

Use the pinned Wave 3 `run_wave3.py` as comparator/fixture helpers and `candidate.py.diff.txt` saved as `wave3.diff.txt`, alongside `run_part_c.py` and the pinned read-only `baseline_locked.py`, all in scratch. NumPy 2.2.6 was installed before isolating the network; the offline run used PCG64 seed 0 on both pairs, independently for each module, shuffle off and step 0. Python 3.11.2, OpenBLAS 0.3.29, four thread settings at 1. Loopback down, no route. Exact run command from scratch:

```sh
env -i PATH=/usr/bin:/bin PYTHONPATH=deps OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 unshare -Urn -- python3 -B run_part_c.py
```

Baseline checksum logged before copying, after copying, and guarded at load and completion. Variants have separate filenames and hashes: ordinary `3265ecd5fffa4b19472b7295ffd6279aa7cacf5843e412a4c2832cac8c3d3654`; mean-matched `ed3ece5b44a757d784e41af8ebfdf5db31444c975d7031b3da6a2acf5b4d38fa`. See `evidence_files/part_c_pin.log.txt`, `candidate.py.diff.txt` and `mean_matched.py.diff.txt` (each diff against locked). No tracked engine change.

**Validation bypass:** calls `advance_state` directly, not `simulate_prefix` (locked L895–900) or `simulate_future` (L1074–1084). The unchanged validator was separately applied only to both locked post-states and did not mutate either. No post-step validator called on directed results, which need not satisfy locked B reciprocity (L668–679). No observer called `compute_R` separately. This does not validate a directed production traversal.

## Package checksums

`sha256sum -c SHA256SUMS` in this folder: every file except the manifest itself. Compare the manifest list to `find . -type f ! -path ./SHA256SUMS -print | LC_ALL=C sort`. Independent triage and post-merge verification remain pending.
