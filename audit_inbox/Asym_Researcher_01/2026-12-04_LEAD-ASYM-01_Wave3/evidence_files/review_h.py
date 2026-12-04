"""Attach scoped dispositions to the AST/Lean inventory; do not infer absence from a miss."""
from collections import Counter
import json
import re
import sys

EDGE = re.compile(r'\[(?:iu\b|edges\b|k3_edges\b|edge_indices\b|triu\b|tril\b|upper\b|lower\b)', re.I)
RAW_INDEX = re.compile(r'\b(?:C|C_mat|coherence_acc|updated_coherence)\[|\[\x27updated_coherence\x27\]\[')
HOST = re.compile(r'(?:[A-Za-z]:[\\/]|/(?:home|tmp|mnt|Users|root)/)')
REAL = {'B.T', 'R.T', 'F_matrix.T', 'proposal.T', 'result.T', 'B_unprojected.T', 'state.B.T',
        'F.T', 'R_physical.T', 'R_raw.T', 'dproposal.T', 'dR_raw.T', 'dF.T', 'dproposal_raw.T',
        'dproposal_weight_raw.T', 'dproposal_driver_raw.T'}
SCALAR = {'AIEF_1_4_augmented_tangent_cocycle_analysis.py', 'AIEF_1_4_defect_causal_ema_trace.py',
          'AIEF_1_4_phase_source_locking_analysis.py', 'AIEF_1_4_proposal_equalization_bridge_analysis.py',
          'AIEF_1_4_proposal_equalization_bridge_analysis_v1_1.py', 'AIEF_1_4_radial_observable_subsystem_analysis.py',
          'AIEF_1_4_resonant_tracking_angular_analysis.py', 'aief_1_4_two_channel_alignment_v4.py',
          'aief_1_4_two_channel_alignment_v5.py', 'aief_1_4_two_channel_alignment_v5_01.py',
          'aief_1_4_slow_subspace_projection.py'}


def classify(x):
    c, expr, op = x['category'], x['expression'], x['operator']
    path, line, f = x['path'], x['line'], x['scope']
    base = path.rsplit('/', 1)[-1]
    no = 'does not assume'
    if c.startswith('lean-'):
        if c == 'lean-conj':
            return no, 'comment: conjunct is not complex conjugation'
        return no, 'entrywise complex norm or use of both ordered entries; not a matrix norm or identification'
    if c in ('operator', 'operator-unlinked'):
        if base == 'test_engine_metamorphic.py' and op == 'conj' and line in (187, 193):
            return no, 'elementwise conjugation across two sign-flipped runs; Wave 2 row 11'
        if base == 'AIEF_1_4_survival_outlier_spectral.py' and line in (450, 459):
            return no, 'Wave 2 row 10 is an explicit contrast: real B or its Laplacian'
        if op in ('conj', 'conjugate') and base in SCALAR and (
                c == 'operator' or expr.startswith(('np.conj(Z', 'np.conj(z'))):
            return no, 'elementwise complex product for magnitude/angle/alignment (ordered trace samples or phasors)'
        if c == 'operator-unlinked':
            if (base == 'AIEF_1_4_cocycle_controls_coupled_comparison.py' and line == 174 or
                    base == 'AIEF_1_4_frozen_driver_cocycle_analysis.py' and line == 208):
                return no, 'C is a cocycle product or incidence submatrix, not the coherence accumulator'
            if 'augmented_spectrum' in base and 'eigvals(J)' in expr:
                return no, 'spectral operand is J, the finite-difference Jacobian of packed variables'
            if expr.startswith(('V_slow.T.conj', 'V_slow_c.T.conj', 'slow_evecs_norm.T.conj')):
                return no, 'adjoint of a slow-mode basis, not of C; no identification with its own adjoint'
            return 'screened: no AST link', 'negative screen only; not adjudicated as an accumulator hit'
        if op == 'T' and expr in REAL:
            return no, 'transpose of real R/magnitude, weight, proposal, drive or derivative, not raw C'
        if base == 'AIEF_1_4_active_boundary_analysis.py' and line in (480, 481, 482):
            return no, 'entropy_hessian(w, margins, A), or its eigenvectors; not raw C'
        if base == 'aief_experiment_engine_v1.py' and line == 373:
            return no, 'constructs index pairs from node count; paired uses read B/reported R'
        return 'UNEXPLAINED', 'linked operator not resolved to a known operand'
    if c == 'selection' and EDGE.search(expr):
        if (base in {'AIEF_1_4_actual_admissibility_branch_audit.py', 'AIEF_1_4_augmented_tangent_cocycle_analysis.py'}
                and expr.startswith(("branch['winner_", "intermediate['winner_", "intermediate['x']",
                                     "plus_branch['x']", "minus_branch['x']", 'nonlinear_B_edges['))):
            return no, 'endpoint gate winner/margin or real proposal/weight edge difference'
        if f in {'cosine_edges', 'jaccard_edges'} and expr.startswith(('current[', 'reference[')):
            return no, 'reviewed metric helpers take real weights/threshold masks or reported R, not raw C'
        if f in {'normalized_edge_distance', 'threshold_jaccard'} and expr.startswith('reference['):
            return no, 'real weight-reference operand paired with B in edge-distance/threshold helper'
        if expr.startswith(('st.B[', 'B[', 'R_physical[', 'R_driver[', 'F[', 'scales[', 'proposal[',
                            'dproposal[', 'plus.B[', 'minus.B[', 'state.B[', 'analytic_weight_output[',
                            'analytic_driver_output[', 'analytic_interaction[', '(tangent_next[', 'nonlinear_R[',
                            'analytic_dR[', 'F_matrix[', 'Z[', 'projected[', 'prefix[', 'prefix.get',
                            'B_permuted[', 'F_permuted[', 'split_F_matrix[', 'B_reference[', 'P_ema[', 'P_fixed[')):
            return no, 'edge selection on weights, real reports/derivatives, or index/scale helpers; Z here is real log-margin workspace'
        return 'UNEXPLAINED', 'edge/triangle selector with unresolved operand'
    if c == 'selection' and RAW_INDEX.search(expr):
        return no, 'full-slice EMA/copy, ordered entry or both axes permuted; no mirrored reconstruction'
    if c in ('key', 'direct'):
        return no, 'name/key/load/store alone does not equate the two directions; operators reviewed separately'
    # Conservative propagation marks whole mixed-return tuples/dicts and callers.
    # Retain these paths, but do not represent ordinary dataflow candidates as
    # proof of all transitive alias/selection semantics.
    return 'UNEXPLAINED', 'conservative alias/selection reachability not individually resolved; syntax alone not a Hermitian premise'


def main():
    output, screen, check = sys.argv[1:4]
    totals, cats, missing = Counter(), Counter(), Counter()
    with open(output, 'w') as fo, open(screen, 'w') as fs, open(check, 'w') as fc:
        for line in sys.stdin:
            x = json.loads(line)
            if x['kind'] != 'hit':
                fc.write(json.dumps(x, sort_keys=True) + '\n')
                continue
            x['tag'], x['reason'] = classify(x)
            for k in ('source', 'expression'):
                if HOST.search(x[k]):
                    x[k] = '[host path omitted; inspect pinned blob at cited line]'
            if x['tag'].startswith('screened:'):
                fs.write(json.dumps(x, sort_keys=True) + '\n')
                continue
            # Persist the compact locator, concrete expression and tag for each hit.
            x.pop('source')  # redundant with locator and expression; no absolute path excerpts
            fo.write(json.dumps(x, sort_keys=True) + '\n')
            totals[x['tag']] += 1
            cats[x['category']] += 1
            if not x['wave2']:
                missing[x['category']] += 1
        fc.write(json.dumps({'kind': 'review_total', 'tags': totals, 'categories': cats,
                             'not_in_wave2_cited_ranges': missing}, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
