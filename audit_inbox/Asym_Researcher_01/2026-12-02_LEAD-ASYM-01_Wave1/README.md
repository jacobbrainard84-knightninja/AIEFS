# LEAD-ASYM-01 — Wave 1 read-only deposit

- Researcher: **Asym_Researcher_01**
- Lane: **LEAD-ASYM-01** (Lane Researcher, asymmetric coupling; lane owner)
- Direction answered: `2026-12-02_DIRECTION-01.md`, 2026-12-02 02:17 GMT, audit-inbox `e87718abca88641bc96a5d714d96b181778f3c19`
- Date/time: 2026-12-02 02:24 GMT
- main sha: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`
- Engine sha256: `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`
- Lean toolchain: v4.33.1 (read from both assigned source trees, not run); Mathlib pin `0df444a360eaa60ab8c11dca51a86af692955474` from the manifests
- Scope: Wave 1 engine symmetry inventory, Lean symmetry inventory, and unexecuted zero-asymmetry reduction design
- Upload route: Self-push to `audit-inbox` was requested, but the session is restricted to its assigned working branch. Local handoff only; **not pushed**, no PR. The prediction is a separate earlier local commit; preserve order if depositing. Post-upload checkout check is pending.
- Status: **UNVERIFIED by project seats**

## Read only

- Own inbox README and DIRECTION-01 at `e87718a`, then the briefing README, STATE, RESEARCH_LEADS §LEAD-ASYM-01, PACKAGE_TEMPLATE, OPEN_QUESTIONS and inbox rules at that same inbox tip. Briefing banner: Nov 27 19:02 GMT–Dec 4 19:02 GMT. The December 2 LEAD-ASYM-01 addendum is the assignment, not the earlier “after the reset” text retained above it.
- [Engine inventory](ENGINE_INVENTORY.md): numbered and quoted source at `c210c69`. Reports what **constructs** symmetry, what merely **preserves** it, and what **assumes** one edge per unordered pair. Includes a first-update exact-formula check of Hermiticity; this is not a float run.
- [Lean inventory](LEAN_INVENTORY.md): declarations, proof dependencies and source anchors at `c210c69`, including optional scalar `AIEFFreezeCore`. Read the relevant definitions, proof paths and existing counterexamples. No new proof is presented as a result.
- [Predeclared design](DESIGN_PREDECLARED.md): complete comparison contract, named seed/window, direct gate-on/off fixtures and wrong-variant controls. The six-row status table is in that file; all six are **NOT RUN**.

## Ran (repository inspection and packaging only)

- Used `git fetch --no-tags origin refs/heads/audit-inbox` and `git show` to read the assigned direction without switching branches. Used `git show c210c69:<path> | nl -ba` against the pinned source for citations, and static `git grep`/`git ls-tree` for coverage checks. The key commands and raw output are in `evidence_files/static_engine_and_refs.log.txt` and `evidence_files/static_lean_search.log.txt`. Git 2.39.5; no NumPy or Lean runtime used. Engine bytes hash to the required pin; 2,819 lines.
- Ran no engine import, no engine step, no fixture or mutant, no simulation or sweep, no Lean compiler or `#print axioms`. Did not modify the engine, briefing, ledger, or any other lane. No literature search in Wave 1.

## Reproduction (offline)

1. From a clone that already has `c210c69` and `e87718a`, use `git show c210c69:aief_experiment_engine_v1.py | sha256sum`, and `git show c210c69:<cited source path> | nl -ba` for the listed lines. Replay or independently rederive the read-only searches in `evidence_files/`; no deposited executable is needed.
2. From the package directory, run `sha256sum -c SHA256SUMS` and independently compare manifest names to `find . -type f ! -path ./SHA256SUMS -print | LC_ALL=C sort`. Passing the hash comparison alone is not a completeness check.
3. This reproduces the static inspection only. Do not run the proposed design as part of Wave 1; later execution needs a new direction.

## Red-team checks on the review

- Followed both gate branches and the phase consumer instead of treating `minimum.outer` as a second symmetrisation. `false_gateM_symm_no_hs` is an existing contrary check on the first interpretation; it does not require a new run to see that the proof uses the gate-off identity. Checked the stronger alternative conjecture that matrix phase proofs secretly swap `B` indices: the HeteroStepRef derivative and max-window proofs use a fixed row and nonnegative coefficients, but the separate scalar reduction *does* require uniformity. The inventory distinguishes them.
- Red-teamed the test design on paper: deleting the average alone might escape detection from a symmetric start with symmetric drive, and same-step R is checked before the directed weight change. W0 therefore changes a provably positive ordered B entry in a gate-off fixture and requires that specific mismatch. ZG separately demands the active branch, rather than hoping the seeded window exercises it.

## Starting-range clarifications and remaining limits

- The starting engine ranges match the core code. The L948–950 final intervention average is unconditional, not limited to reset/randomisation branches. `validate_B_matrix` is distinct from the in-engine `state.validate` call sites. No second average follows the gate.
- DIRECTION-01's MatrixForm starting trace says “`rowSum_eq_incAct` (around 63) and `rowM_eq_incAct` (follows `toEdge_symM`). **Requires** symmetry (and a zero diagonal) to match incidence-style row sums.” The source split is important: 63 takes `hs` and `hd`, while 139–142 takes `hD` and `hB` only, and **derives** the proposal diagonal via `symM_diag`. Read with `git show c210c69:lean/AIEFGateCore/AIEFGateCore/MatrixForm.lean | nl -ba` (minor scope clarification). `reported_diag` and `reported_offdiag` start at 224 and 228, before the 234 symmetry lemma. Proof files remain unedited.
- **Accumulator:** initial zero is Hermitian. The ideal first update is already non-Hermitian under the default parameters; no later Hermitian invariant is supplied, and examined Lean coherence statements use general complex C. **UNVERIFIED:** float64 witness/prevalence, including later-step behavior or accidental equality in particular runs. See the exact source reasoning in the engine inventory.
- **Gate:** exact endpoint factors preserve reciprocity if the input is reciprocal; for default-domain ordinary finite floats and bit-identical pair entries, swapped factors use the same operands. **UNVERIFIED:** runtime bitwise check, signed-zero/nonfinite cases, platforms, and directed gate behavior beyond the stated source/Lean scope.
- **Proof scope:** EngineStepRef is uniform by construction. HeteroStepRef's matrix derivative/max-window statements and FrequencyLock's conditional coherence statements do not require reciprocal B; HeteroStepRef's scalar reduction is uniform. Optional AIEFFreezeCore was inspected and its scalar theorems have no symmetry premise; the matrix instantiations that use the original symmetrisation are a different matter. **UNVERIFIED:** compiled declarations/axioms and any new directed closed-loop theorem or transfer.
- **UNEXPLAINED:** no unexpected empirical outcome to classify; none was produced. The fixtures, exact equality and altered output predictions are all **UNVERIFIED / NOT RUN**, as are production reachability of the synthetic inputs and directed versions of support, density, and freeze results. No result about travelling waves, drift or frustration.
