# LEAD-ASYM-01 — Wave 3: reduction PASS; H-check completeness FAIL

- Researcher: Asym_Researcher_01
- Lane: LEAD-ASYM-01 (Lane Researcher, asymmetric coupling; lane owner)
- Direction answered: `2026-12-04_DIRECTION-03.md`, read at `ef84b559c1cf19408dfccf103a2a882caa218ba3`
- Date/time: 2026-12-04 19:45 GMT
- main sha: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`
- Engine sha256: `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`
- Lean toolchain: v4.33.1, pinned; not used
- Upload route: PR into `audit-inbox`, for the owner to merge
- Scope: Wave 3, `2026-12-04_LEAD-ASYM-01_Wave3/`, required Parts A and B only
- Ran: disposable offline reduction probes and comparator controls
- Read only: frozen designs and locked source; static H-check (parsing Python does not execute the files)
- Unfinished: alias/selection dispositions in Part B, independent triage, fresh checkout checksum verification after owner merge
- Status: **UNVERIFIED by project seats**

## Claim boundary

[Prediction-only file](PREDICTION_PREDECLARED.md) was committed and pushed at `b313f566470c340f00ae1c6583a02b792590c3ba` before any Wave 3 run or mechanical check. It was not edited. **The reduction and its controls held on the specified fixtures, and every Wave 2 H-check citation matched, but the static consumer inventory did not meet the frozen completeness criterion. No dynamical effect of asymmetry was tested.** Part C (mean-matching) was not undertaken. The one-step nonzero controls change the pair mean and are not causal effect tests.

## Part A — PASS

| Row | Verdict | Observed result |
|---|---|---|
| Z0, ZS, ZF, ZG, D1, W0 regression | PASS (6/6) | Exact Wave 2 outcomes. All 152 case-level log records match accepted Wave 2 after mapping regression verdict names back to their original case IDs. |
| ZF-all | PASS (132/132) | Exact equality and both flags false for every ordered pair of the 12-node fixture. |
| D1-all | PASS (132/132) | Only `B[a,b]` changes in B, to exactly half. Reverse stays positive; both R arrays match and both gate flags are false. |
| W0-all | PASS (132/132) | Same comparator rejects the wrong zero variant at the specified `B[a,b]` in every case. |
| ZF3 | PASS (6/6) | Triangle, both pairs `(0,1)` and `(1,2)`: zero matches, gate off, and D1/W0 behave as predicted. |
| ZG3 | PASS (6/6) | Star centred on node 1, pairs `(1,2)` and `(2,1)`: zero matches, gate on, and D1/W0 behave as predicted. D1 matches the full B projection oracle. First differences for D1 and W0 are `B[0,1]` for `(1,2)` and `B[2,1]` for `(2,1)`. |
| Comparator single-bit flips | PASS (3/3) | Locked snapshot copies with one LSB flipped at `(0,1)`, `(1,2)` or `(11,10)` were rejected at the exact changed index. |

417 verdicts, no unexpected numerical mismatches. Read the [run log](evidence_files/part_a.log.txt) for first-difference bit patterns and locked/variant snapshot hashes, and the [counts/regression report](evidence_files/part_a_summary.log.txt). A confirmation in a separate fresh temporary directory with the same pinned bytes returned 0 and produced a byte-identical log. Equality uses the Wave 2 comparator itself, not the displayed hashes. D1 and W0 use the same comparator for the first mismatch, followed by the targeted checks in the prediction; they are not equality claims. The triangle has three active nodes in the default 12-node configuration, not a separate N=3 configuration.

All rows used `DEFAULT_MODEL_CONFIG` and two fresh `default_rng(0)` instances (PCG64). Regression Z0 and ZS independently initialized at `4619122171158768524`, used steps 0–63, and differed only by the shuffle setting (off/on respectively). The remaining regression cases and all new cases used deterministic fixtures with shuffle off, step 0 only. Same 51 independent history slots, no observer `compute_R` call. Python 3.11.2, NumPy 2.2.6, x86-64 Intel Xeon, OpenBLAS/LAPACK 0.3.29 and all four thread environment settings at 1. Loopback down, no IPv4 or IPv6 routes in the isolated namespace.

**Validate disclosure.** The harness calls `advance_state` directly and skips the checkpoint in `simulate_prefix` (locked L895–900) and the checkpoints in `simulate_future` (L1074–1084). No validator edited or weakened. After each successful zero comparison (266 steps total across the regression/new fixtures), the harness used unchanged `DynamicState.validate` on both sides, then verified that the state bytes did not change. The directed post-states deliberately did not call `validate` (L668–679 would reject sufficient B asymmetry). This is a disposable low-level test, not a directed production traversal.

## Part B — FAIL (incomplete accounting, not a Hermiticity counterexample)

[Second-pass report](H_CHECK_SECOND_PASS.md): **13/13 MATCH** on verbatim citation anchors; Python AST pass 296/296 and lexical Lean pass 60 files. No reviewed hit was classified as assuming raw Hermitian C. **UNEXPLAINED:** 17,330 conservative alias/selection occurrences lack a conclusive disposition. The scanner over-approximates container flows, so the count is not a count of genuine raw-C consumers. We did not claim PASS on this part or broaden the earlier scoped negative finding.

## Reproduction and checksums

The Lead will not run the deposited scripts and will reimplement the checks independently. The scripts here are inspection evidence. The baseline hash was logged **before copying**; the test used read-only pinned bytes as `baseline_locked.py` and verified the bytes again after the run. Candidates were constructed, separately named and checked for distinct hashes/module paths before import. See the [pin log](evidence_files/baseline_pin.log.txt), [candidate diff](evidence_files/candidate.py.diff.txt), and [W0 diff](evidence_files/wrong_zero.py.diff.txt). Temp copies, not tracked changes. The completed run recorded candidate SHA-256 `3265ecd5fffa4b19472b7295ffd6279aa7cacf5843e412a4c2832cac8c3d3654` and wrong-zero SHA-256 `66f04db33590f4a871852542bffc3396c965e731e89740576ff840ac84e89128`.

With the pinned bytes available, the test environment was populated before isolation with `python3 -m pip install --disable-pip-version-check --only-binary=:all: --target deps numpy==2.2.6`. In the temporary directory the run command was:

```sh
env -i PATH=/usr/bin:/bin PYTHONPATH=deps OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 unshare -Urn -- python3 -B run_wave3.py
```

From this package directory, `sha256sum -c SHA256SUMS` checks bytes. Compare the manifest with `find . -type f ! -path ./SHA256SUMS -print | LC_ALL=C sort` to check for missing or extra files. Fresh post-merge verification is pending the owner merge.
