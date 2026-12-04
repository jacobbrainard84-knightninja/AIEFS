# Lean claim review sheet — `origin/main`

Layer 2 is the judgment layer. For each claim below, answer:

1. Is the Lean theorem's **conclusion** the claim's conclusion?
2. Are its **hypotheses** stronger than the claim admits?
3. Is its **scope note** narrower than the claim's scope?

## `LEAN-CF-01`

**Claim states:** For the 2x3 controller incidence matrix C_{2,7} with rows [1, 1, 0] and [1, 0, 1] over R, ker(C_{2,7}) = span{(1, -1, -1)} (machine-checked in Lean 4 without sorry or extra axioms).

**Scope/caveat:** Formalizes strictly the linear-algebraic kernel identity; physical applicability requires separate replay verification that winner map (7,2,7) holds (CF05).

**Cited artifacts and their declarations:**

- `lean/AIEFProofs/AIEFProofs/ControllerFiber.lean` — 21 declarations: `CCtrl`, `vCtrl`, `CCtrl_00`, `CCtrl_01`, `CCtrl_02`, `CCtrl_10`, `CCtrl_11`, `CCtrl_12`, `vCtrl_zero`, `vCtrl_one`, `vCtrl_two`, `univ_fin3`, `sum_fin3`, `CCtrl_mulVec_apply_zero`
- `lean/AIEFProofs/AIEF_LEAN_PROJECT_LOCK_HASHES.txt` — 0 declarations: 

## `LEAN-R4`

**Claim states:** Round-4 Lean package lean/AIEFProofs (toolchain leanprover/lean4:v4.33.1; modules Basic, ControllerFiber, ControllerFiberProjector, ControllerFiberQuotient, CompleteGraphIncidence, Smoke, imported by AIEFProofs.lean) builds; check_lean.sh audited 115 project declarations using only the standard axioms propext, Classical.choice, Quot.sound; 0 sorry/admit markers in 7 files.

**Scope/caveat:** The formal statements are linear-algebra / incidence facts about the controller fiber; they say nothing about the dynamics (see LEAN-CF-01).

**Cited artifacts and their declarations:**

- `lean/AIEFProofs/check_lean.sh` — 3 declarations: `mod_file`, `imports`, `strip`
- `lean/AIEFProofs/AIEFProofs.lean` — 0 declarations: 
- `AI Agent Audits/evidence/logs/lean_r4/summary.txt` — 0 declarations: 

## `LEAN-KN-01`

**Claim states:** For every n >= 3 and every edge list src, dst : Fin m -> Fin n that lists each pair i < j of K_n exactly once (IsCompleteEdgeList), the repository's unsigned incidence matrix AIEFProofs.CompleteGraphIncidence.inc src dst over Q has full row rank n, m = C(n,2), and dim ker = C(n,2) - n = n(n-3)/2; the repository's rinv src dst is a right inverse. For the 12-node edge list (66 edges), dim ker = 54. Machine-checked in Lean 4 (v4.33.1, Mathlib 0df444a3) without sorry, admit or native_decide, using only the axioms propext, Classical.choice, Quot.sound.

**Scope/caveat:** Linear algebra of fixed matrices only: says nothing about which edges the dynamics keep or that the gate selects these kernels. The general lemma assumes a connected, non-bipartite graph over a field of characteristic != 2; this is sufficient, not necessary (rank = #V - #bipartite components in characteristic != 2), and the result fails in characteristic 2. Mathlib's Sym2-indexed incMatrix has zero columns for diagonal and non-edge pairs, so the matching Mathlib statement uses the edge-restricted matrix edgeIncMatrix.

**Cited artifacts and their declarations:**

- `lean/AIEFProofsKn/AIEFProofsKn/CompleteGraphKn.lean` — 23 declarations: `vecMul_inc`, `inc_mulVecLin_surjective`, `finrank_ker_inc`, `sum_edgeList_eq_sum_edgeFinset`, `card_eq_choose_two`, `finrank_ker_inc_eq_choose`, `inc_apply_eq_incMatrix`, `rinv_eq_rinv`, `inc_mul_rinv`, `src12`, `dst12`, `complete12`, `finrank_ker_K12`, `finrank_ker_K12_eq_54`
- `lean/AIEFProofsKn/AIEFProofsKn/IncMatrixRank.lean` — 17 declarations: `mulVecLin_surjective_of_vecMul_eq_zero`, `finrank_ker_mulVecLin_of_surjective`, `walk_eq_or_eq_neg_of_forall_adj_add_eq_zero`, `eq_zero_of_forall_adj_add_eq_zero`, `vecMul_incMatrix_mk_of_adj`, `incMatrix_mulVecLin_surjective`, `rank_incMatrix`, `edgeIncMatrix`, `edgeIncMatrix_mulVecLin_surjective`, `finrank_ker_edgeIncMatrix`, `not_isBipartite_top`, `connected_top_fin`, `incMatrix_top_mulVecLin_surjective`, `edgeIncMatrix_top_mulVecLin_surjective`
- `lean/AIEFProofsKn/AIEFProofsKn/CompleteGraphRightInverse.lean` — 8 declarations: `J`, `J_mul_J`, `incMatrix_mul_transpose_top`, `Qinv`, `Q_mul_Qinv`, `rinv`, `incMatrix_mul_rinv`, `rinv_apply_of_ne`
- `lean/AIEFProofsKn/check_lean_kn.sh` — 3 declarations: `mod_file`, `imports`, `strip`
- `lean/AIEFProofsKn/AIEF_LEAN_KN_SOURCE_SHA256SUMS.txt` — 0 declarations: 
- `lean/AIEFProofsKn/README.md` — 0 declarations: 
