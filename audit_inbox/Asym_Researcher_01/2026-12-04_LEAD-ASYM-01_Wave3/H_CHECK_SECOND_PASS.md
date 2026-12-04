# Part B — second static pass on raw complex coherence

Pinned source: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`. Wave 2 rows are numbered in order in the accepted `H_CHECK.md` at `ef84b559c1cf19408dfccf103a2a882caa218ba3`. This document does not alter that inventory.

**FAIL against the predeclared completeness criterion.** The verbatim check is 13/13 MATCH, and no reviewed operator or selector was found to assume raw Hermiticity. The AST pass nevertheless leaves **17,330 UNEXPLAINED candidate occurrences**. These are mostly repeated alias names and subscripts in a conservative flow analysis, not that many operations, distinct consumers, or suspected assumptions. “Every hit was accounted for” and “no other consumer assumes Hermitian C” do not follow. Wave 2's engine rows remain separately checked; the broader negative remains scoped and UNVERIFIED.

## Verbatim anchors

`H_CHECK.md` lines and exact anchor text are machine-checked against the pinned blobs, not against current working-tree line numbering. Numbers below are the actual source lines of each quoted anchor, in quote order; the log also records all declared ranges and filenames.

| Wave 2 row | Citation topic | Anchor lines | Status |
|---:|---|---|---|
| 1 | Locked shape/finite and B check | 662, 670 | MATCH |
| 2 | Locked EMA/report | 744, 748, 749 | MATCH |
| 3 | Locked export | 910 | MATCH |
| 4 | Matched-memory loader | 526 | MATCH |
| 5 | Falsification report/shuffle | 363, 421, 426 | MATCH |
| 6 | Augmented tangent derivative | 361, 365 | MATCH |
| 7 | Phase-source geometry | 311, 120 | MATCH |
| 8 | Augmented spectrum directed pack | 138, 139, 174, 268 | MATCH |
| 9 | Full-state packing | 51 | MATCH |
| 10 | Weight/Laplacian spectrum | 450, 458 | MATCH |
| 11 | Metamorphic sign flip | 187, 193 | MATCH |
| 12 | Lean PhaseCoherence | 78, 510 | MATCH |
| 13 | Lean FrequencyLock / EmaNearUnit | 159 / 51 | MATCH |

## AST and Lean candidate list

Read-only command (substitute the package evidence directory for `$E`):

```sh
python3 "$E/check_h.py" | python3 "$E/review_h.py" \
  "$E/h_hits.log.txt" "$E/h_operator_screen.log.txt" "$E/h_citations.log.txt"
```

`git ls-tree` enumerates **296 Python and 60 Lean files**. Python uses `ast.parse` (296/296, no parse errors) without importing scanned modules. The seed tokens are raw accumulator attrs/names, export/reload keys (including literal pieces of formatted keys), known intermediate names, and the short snapshot key `coherence` where tied to `state.coherence_acc`. The tool propagates through same-file assignments, local call/return summaries, iterable unpacking, and containers; it logs selectors and reachable `.T`, `.H`, conjugation, eigen/SVD and triangle calls. The broad operator screen also retains locations the propagation did not connect; it does not infer that these are nonconsumers. Lean uses a lexical entrywise norm/conjugation scan and a declaration-span scan for both orientations, not a Lean elaborator. No Lean build.

- [Candidate disposition log](evidence_files/h_hits.log.txt): one record per AST occurrence (or Lean text hit). `wave2` gives citing row(s) whose declared range contains that hit; `[]` means Wave 2 did not list that location. `category`, `tag`, and `reason` distinguish name/key hits, selectors, raw scalar operations, derived real operations and unresolved candidates. The 17,330 unresolved occurrences are individually locatable there. They are not silently discarded. The 133 linked operator occurrences have dispositions; all flagged edge/triangle selection hits were assigned operands. Mere names/keys have no premise of their own; that tag is not a verdict on all downstream uses.
- [Loose operator screen](evidence_files/h_operator_screen.log.txt): operator locations with no detected link and no separate adjudication. These are not counted as confirmed accumulator hits. A missed link is not a proof of nonreachability; the late-stage flip comparison below demonstrates this.
- [Citation and count log](evidence_files/h_citations.log.txt): includes all out-of-Wave-2 counts by category and the cited-range comparison. The mechanical reachable list missed **row 10** (correctly a contrast: eigensolver on B/L, not raw C); the supplemental loose screen found and classified it. It also missed the raw flow to the cross-run `np.conj(Ca)` in row 11 at L193; row 11 itself was independently located at L187. L193 was manually traced through L128–140 and L182–194. The `EmaNearUnit` anchor in row 13 is a `coherenceTrace` application rather than the syntactic norm `‖C i j‖`; the row was linked through FrequencyLock, not this EmaNearUnit clause.

### New or separately resolved hits (all at the pinned SHA)

| Path and lines | Verbatim anchor / disposition |
|---|---|
| `AIEF_1_4_defect_causal_ema_trace.py:139–148,286–289,344–347` | `np.conj(midpoint) * difference` — **does not assume**. Scalar linearization of magnitudes, with forward and reverse samples read separately. Not in Wave 2. |
| `AIEF_1_4_radial_observable_subsystem_analysis.py:87–98,373–387` | `np.conj(reference) * difference`; `A_a = float(np.real(np.conj(C_a) * z_a))` — **does not assume**. Scalar chart rotation/alignment, not an adjoint of the accumulator. Not in Wave 2. |
| `AIEF_1_4_active_boundary_analysis.py:469–482` | `H = entropy_hessian(w, margins, A)`; `np.linalg.eigh(H)` — **does not assume**. C can be upstream of the analysis without being the eigensolver's operand. Not in Wave 2. |
| `AIEF_1_4_cocycle_controls_coupled_comparison.py:159–174`; `AIEF_1_4_frozen_driver_cocycle_analysis.py:206–208` | `C = np.eye(3)`; `C = A[np.ix_(active_k3, k3_edges)]` — **does not assume**. The two `svd(C)` lookalikes are a cocycle product and an incidence submatrix, respectively. Not in Wave 2. |
| `AIEF_1_4_augmented_tangent_cocycle_analysis.py:163–172,202–224,792–800,845–850` | `x = proposal[edges]`; `nonlinear_K3 = nonlinear_B_edges[k3_edges]` — **does not assume**. Real proposal/weight, not triangular compression of complex C. Extends Wave 2 row 6. |
| `aief_experiment_engine_v1.py:367–373,782–787,1344–1374` | `np.triu_indices(N, k=1)`; `values = R_physical[edges].copy()` — **does not assume**. The triangle reads here are from reported R and B metrics, not C. Extends Wave 2 engine rows. |
| `research/lean_gate/tests/test_engine_step_order.py:73–81,95–103,144–155` | `assert close(st.coherence_acc, np.full((2, 2), 0.5j))` — **does not assume**. The first fixture happens to be Hermitian for its inputs; the delay fixture explicitly expects non-Hermitian C, and the asymmetric memory test uses both magnitudes. Not in Wave 2. |
| `lean/AIEFGateCore/AIEFGateCore/CoherenceMotion.lean:117–144` | `have hij := complex_step_bounds alpha (C i j)`; `have hji := complex_step_bounds alpha (C j i)` — **does not assume**. Independent ordered bounds summed for reported R. Not in Wave 2. |

**What remains UNEXPLAINED:** the analysis deliberately propagates reachability across mixed tuples/dicts, so names like `intermediate`, `state`, or a NumPy result may be marked even when the selected value is just B, theta, a mask, or configuration. It does not prove the semantic operand behind every conservative alias/selection; the disposition log is the backlog, not an equivalence certificate. A more precise follow-up would preserve return positions, dictionary fields and import-qualified call targets and then manually trace the residual selectors. Do not promote the negative consumer claim based on this pass. Dynamic consumers, generated or untracked code, and other languages are **UNVERIFIED**.
