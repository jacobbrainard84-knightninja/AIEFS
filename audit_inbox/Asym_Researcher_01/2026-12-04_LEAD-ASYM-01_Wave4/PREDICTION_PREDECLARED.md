# Question, claim, and gap

| Field | Predeclaration |
|---|---|
| Question we ultimately care about | What does asymmetric coupling do to the network over time, independent of a change in the pair mean? |
| Claim this work can establish | A deterministic classifier and independently hand-read sample can shrink the fixed raw-C audit backlog and test whether the classifier catches explicit planted assumptions; a two-pair, one-step control can match the locked pair sums and inject a known signed asymmetry. |
| What we assume rather than establish | The locked engine is the reference; Part 1 covers a fixed static corpus, not all dynamic consumers; the ordinary e=1 path is not mean-preserving; directed validation is bypassed only in the scratch low-level runner; the gate-off fixtures are synthetic. |
| What would count as progress on the larger question | A separately predeclared multi-step comparison or proof using a mean-matched control, with a named dynamical endpoint and applicability conditions. |
| Strongest sentence we may publish if this passes | On the fixed static corpus the classifier survived the evidence checks at the stated completeness level, and two one-step controls matched the locked pair sums with known directional differences; Part 1 did not test any dynamical effect of asymmetry and Part C was a control, not an effect test. |

# LEAD-ASYM-01 — Wave 4 prediction only (no results)

Direction `2026-12-04_DIRECTION-04.md` at `0fae5fd3ae6e03a5c8a1c1815986f1061c95a7c7`. Current remote main observed `17305c9bd11e092382c599446c97e36e617909c0`; work remains pinned to `c210c69d1fce6cde5f7791120ced4f78cc5d5215`. Locked engine SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`. Wave 3 Part A is not rerun. No runtime action on a project module except the Part C disposable harness.

## Part 1 — fixed-corpus static classification

Input is the 18,293 records (one-based physical JSONL record ID in original order) in Wave 3 `evidence_files/h_hits.log.txt`, merge `88456a9`, SHA-256 `226ad1efb54d0f32d68fd322a959caeb554a66688a36e5e8ef0126a4abee74b5`. No deduplication in output. Tie every value-type label to a pinned source witness. Treat each record in source context: name-level labels do not excuse a dangerous consuming operation. When no witness distinguishes a conservative alias from real flow, abstain. Report new records separately. In Lean hand-check the full detected site set as well as the Lead's stated scope of 29 hits; report count differences without silently dropping occurrences.

| Class | Meaning | Predicted count range (original records) |
|---|---|---:|
| NOT_C | Non-raw, non-C-data operand, with assignment or field/schema/call witness; not just a variable spelling | 1,500–9,000 |
| DERIVED_REAL | Real report, magnitude or downstream real calculation with no reciprocal-C identity | 500–5,500 |
| SCALAR | Ordered scalar complex access/arithmetic with no matrix symmetry premise | 30–900 |
| NAME_ONLY | Key, attribute reference or export/reload label with no use of raw symmetry | 100–3,000 |
| TEST_FIXTURE | Reviewed synthetic test fixture or comparison; state its Hermiticity scope | 20–400 |
| RAW_SAFE | Full ordered C use (e.g. entrywise EMA, full clone/pack/validation) retaining both directions | 80–1,500 |
| STRUCTURAL | Observable non-C-law structure such as a binding, explicit container/metadata operation, or Lean syntax/statement whose operation doesn't identify reverse entries; see source context | 2,000–11,000 |
| ASSUMES | Treats raw C as Hermitian, whether explicitly or by an operation requiring it | 0–0 |
| UNEXPLAINED | No sufficient witness, including ambiguous calls/receivers | 2,500–9,000 |

**Predicted UNEXPLAINED residue: 5,000.** More than 10,000 is a prediction miss; do not move the goalposts. The intervals are marginal predictions, not a claim that their endpoints add up. Predicted 0 false-safe hand checks; three planted assumptions must all return ASSUMES or UNEXPLAINED. Test separate variants of the locked source, outside the checkout, by parsing only, with (i) `eigh` on raw C, (ii) triangular-only reconstruction as the whole raw C, (iii) real truncation of `C[i,j]+C[j,i]` treated as lossless. The mutant test must visit the same record decision procedure, not classify by filename or prior Wave 3 tags.

**Sampling fixed ahead of the classifier.** CPython 3.11 `random.Random(421404).sample(range(1,18294),200)`, then sort IDs; read original pinned context and record a hand verdict before using classifier output for that sample. For the second draw, take the union of ASSUMES and UNEXPLAINED, use all if size ≤100, otherwise draw 100 IDs without replacement from sorted IDs with `Random(421405)`; for each nonempty class in lexicographic class-name order draw `min(3,n)` IDs from sorted IDs with one `Random(421406)` instance (reuse a hand verdict if already selected; disclose overlap and whether supplemental review was blind). Zero-population classes have no sample. Report agreement and all original candidate dispositions.

**KILL — Hermitian assumption found:** even one confirmed ASSUMES on the real corpus kills the scoped negative; report exact path, line, and anchor as a finding, not a test failure. **KILL — classifier untrustworthy:** one hand-checked false “does not assume” (hand verdict requires ASSUMES or abstention on a purported safe record), or one planted mutant classified safe, means Part 1 FAIL. Different safe categories are disagreements to tabulate, not false-safe verdicts. **SURVIVE complete:** all old and new records accounted for separately, zero ASSUMES, zero false-safe sample calls, all mutants detected, zero unresolved. **SURVIVE partial:** the same except unresolved >0, all listed UNEXPLAINED and count reported; no global negative inferred. Non-Python/Lean, dynamic, untracked or generated consumers remain UNVERIFIED.

## Part C — one-step mean-matched control

Fresh Wave 3 ZF-style gate-off pair fixture separately for `(0,1)` and `(1,2)` under `DEFAULT_MODEL_CONFIG` (N=12), reciprocals `1/4`, other B zeros, theta zero, 51 independent zero history arrays, complex C all `1+0i`; independent PCG64 `default_rng(0)`, shuffle off, step 0 only. Compare locked baseline vs the ordinary Wave 3 `e=1` candidate and a second scratch candidate that uses the symmetric proposal and offsets only the named ordered reciprocal entries at `e=1` by `+2^-5` at `[a,b]` and `-2^-5` at `[b,a]` (other proposal entries identical). No validation after directed steps; verify locked post-step validator only. All three start bit-identical, both R channels match and gate flags stay false. No observer `compute_R` call.

Let `m = B_locked[a,b] = B_locked[b,a]`. For the ordinary candidate the forward value is exactly `m/2`, reverse exactly `m`, so forward-minus-reverse is exactly `-m/2`. The rounded pair sum must be bit-identical to `np.float64(1.5)*m` (0 ulp). For the mean-matched candidate the forward value is `m+2^-5`, reverse `m-2^-5`, both positive, pair sum bit-identical to `2*m` and forward-minus-reverse exactly `+2^-4` (0 ulp). Source gate-off bounds place `m` just above 1/4 and far below 1/2, so the additions by the dyadic offset, cancellation, and doubled sum in the control are representable exactly; even if this expectation fails, do not widen tolerance. All other B entries and other unordered pair sums bit-identical to locked for both variants (0 ulp). Bitwise shape, dtype and finite checks apply. Any unexpected mismatch fails the affected case; record the first field, index, and both raw bit patterns. No optional new dynamic run.
