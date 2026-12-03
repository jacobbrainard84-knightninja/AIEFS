# LEAD-ASYM-01 — Wave 2 reduction and H-check

- Researcher: Asym_Researcher_01
- Lane: LEAD-ASYM-01 (Lane Researcher, asymmetric coupling; lane owner)
- Direction answered: `2026-12-02_DIRECTION-02.md`, read at audit-inbox `d2ca2a25fb9677bbe954ec8b72f656908d2d3302` (direction dated 03:10 GMT, commit 03:11 GMT)
- Date/time: 2026-12-02 03:16 GMT
- main: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`; engine SHA-256: `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`
- Frozen prediction: Wave 1 `DESIGN_PREDECLARED.md`, blob `3999f9110af9ed949b609085d72e87fefeb4b85e` verified in both the session and direction trees; no change or additional prediction
- Lean toolchain: v4.33.1 as pinned; not run in this wave
- Upload route: PR into `audit-inbox`, for the owner to merge
- Scope: Wave 2, `2026-12-02_LEAD-ASYM-01_Wave2/`
- Ran: six frozen design rows offline in temporary engine copies
- Read only: DIRECTION-02, frozen design, and pinned sources for the [H-check](H_CHECK.md)
- Unfinished: independent replication, triage, and fresh checkout checksum verification after owner merge
- Status: **UNVERIFIED by project seats**

## Ran: six tests against the frozen predictions

Python **3.11.2**, NumPy **2.2.6**, `scipy-openblas` **0.3.29** for BLAS/LAPACK, x86-64 Intel Xeon (little endian), and `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=NUMEXPR_NUM_THREADS=1`. RNG: NumPy `default_rng`, PCG64, independently constructed. Same `DEFAULT_MODEL_CONFIG` on both sides and step RNG seed **0** for all rows. Initialization RNG is used only for Z0 and ZS. No network interface was up and there were no IPv4 or IPv6 routes in the namespace. Full per-step outputs, comparison digests and source pins are in [reduction.log.txt](evidence_files/reduction.log.txt).

| ID | Candidate `e` | Init seed / fixture | Shuffle | Steps | Verdict and observed result |
| --- | ---: | --- | --- | --- | --- |
| Z0 | 0 | `4619122171158768524` | off | 0–63 | **PASS** — initial state and 64/64 step comparisons bit-for-bit; no `pre_violation`. |
| ZS | 0 | `4619122171158768524` | on | 0–63 | **PASS** — initial state and 64/64 step comparisons bit-for-bit; both reporting arrays and 64/64 post-step RNG states match. No `pre_violation`. |
| ZF | 0 | Gate-off reciprocal pair; no init seed | off | 0 | **PASS** — initial and post-step outputs match; `pre_violation=False`, `projection_active=False`, `g_min=0.6184574980345998`. |
| ZG | 0 | Gate-on star; no init seed | off | 0 | **PASS** — initial and post-step outputs match; `pre_violation=True`, `projection_active=True`, `g_min_pre=-1.0687893769654004`, `g_min=0.05000000000068883`. |
| D1 | 1 | ZF; no init seed | off | 0 | **PASS** — first difference is `B[0,1]`, exactly half the locked value. Reverse weight is unchanged and positive, gate remains off, and both same-step reported R arrays match bit-for-bit. |
| W0 | 0 (deliberately routes to `e=1`) | ZF; no init seed | off | 0 | **PASS** — the equality comparator **rejects** the wrong variant at the first difference, `B[0,1]`. |

The zero cases compared dtype, shape, finiteness and raw C-order array bytes of `B`, `theta`, `coherence_acc`, every history slot, `R_physical` and `R_driver`; scalar bits/booleans were compared for **all seven** `info` keys. Only the first four state fields were compared at initialization (history is a sequence of separate arrays). Snapshot hashes in the log are evidence summaries, not the comparator. No tolerances or `allclose` were used for equivalence. Same-step R does not see the directed weight perturbation because R is computed before the B update.

For both D1 and W0 the first difference at step 0 was:

| Entry | Locked | Variant | Locked bytes (little-endian hex) | Variant bytes |
| --- | ---: | ---: | --- | --- |
| `B[0,1]` | 0.2503624501190983 | 0.12518122505954915 | `fe1bda39f005d03f` | `fe1bda39f005c03f` |
| `B[1,0]` | 0.2503624501190983 | 0.2503624501190983 | `fe1bda39f005d03f` | `fe1bda39f005d03f` |

**Validate disclosure.** The trial called `advance_state` directly, so it did not enter the `simulate_prefix` checkpoint at engine L895–900 or `simulate_future` checkpoints at L1074–1084. No validator code was edited or weakened. As a separate check appended to each successful **zero**-case comparison, the harness invoked the unchanged `DynamicState.validate` on both copies and then checked its state bytes had not changed. All 130 zero-case post-step validations passed on both sides. The harness did **not** call `validate` after a directed D1/W0 step. This skip is only in the disposable low-level harness; the original validator would reject excess asymmetry (L668–679). No claim about a directed prefix/future runner.

## Reproduction and evidence

These were the operations, with placeholders for temporary locations (no host paths in this deposit). Setup used `python3 -m pip install --disable-pip-version-check --only-binary=:all: --target "$TEMP/deps" numpy==2.2.6` before isolation. With the pinned git object already available, a seat can inspect the two diffs, re-create each variant in an unrelated temp directory and write its own runner. **The project does not execute deposited scripts.** The [inspection script](evidence_files/run_reduction.py) records how this run was done, not a request to run it.

1. Check `sha256sum aief_experiment_engine_v1.py` and `git show c210c69:aief_experiment_engine_v1.py | sha256sum` before import; see [baseline pin evidence](evidence_files/baseline_pin.log.txt). Write the pinned bytes to `baseline_locked.py` in the temp directory, `chmod 444 baseline_locked.py`, and leave the tracked engine untouched. The final run rechecked the baseline hash at exit. Use the [candidate diff](evidence_files/candidate.py.diff.txt) and [wrong-zero diff](evidence_files/wrong_zero.py.diff.txt) (unified diffs against the pinned baseline, zero unchanged context); pre-import hashes for the three distinct modules are in the log. W0 differs from the candidate only by forcing `e=1` for a zero input at proposal dispatch.
2. From the temp directory this run's command was:

   ```sh
   env -i PATH=/usr/bin:/bin PYTHONPATH=deps OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
     MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 unshare -Urn -- python3 -B run_reduction.py
   ```

   Two setup attempts stopped before any engine module import or design row: first, the network probe read flags via a sysfs view that disagreed with the isolated namespace; it was replaced with namespace-local `ip -j` observations. Second, a text anchor occurred outside `advance_state` as well; the patch was constrained to that function. The retained preflight excerpts omit host-path traceback frames. Neither correction changed the frozen design or followed a measured outcome. The completed run exited 0.
3. Verify package integrity with `sha256sum -c SHA256SUMS`, and compare the manifest file names with `find . -type f ! -path ./SHA256SUMS -print | LC_ALL=C sort` to detect missing or unlisted files. A fresh post-merge check is pending the owner merge.

## Read only / limits

Read DIRECTION-02 and the immutable design first. The [H-check](H_CHECK.md) documents the source search across the pinned locked engine, tracked Python and Lean; no H-check runtime probe and no Hermiticity premise found in the inspected sources. No Lean build, new theorem, literature survey, sweep, optional extra pair, or long-term behavior study. The active star fixture is synthetic, not established reachable. Passing on this seed/window, fixtures and platform does not establish cross-platform equality, scientific effects of nonzero asymmetry, or a directed capacity or freezing theorem. **UNEXPLAINED:** no unexpected comparison outcomes; the two preflight failures were setup issues described above. No later wave started.
