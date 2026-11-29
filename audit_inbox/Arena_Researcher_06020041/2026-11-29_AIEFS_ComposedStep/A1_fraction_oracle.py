#!/usr/bin/env python3
"""Exact rational one-step probe, manually transcribed; NOT Python engine refinement.

Represent each phase as (quarter_pi, rational residual), meaning quarter_pi*pi/2
+ residual. Input phases are integral quarter-turns. The example's new phases are
proved by simple rational bounds to lie in [0,2*pi), so wrap is the identity.
No float, numerical pi, numpy or modified engine is used.
"""
from fractions import Fraction as F
import json

N = 3
DT, GAMMA, ETA, MU = F(1, 100), F(3, 200), F(1, 25), F(3, 100)
ALPHA, CAP, EPS = F(1, 2), F(19, 30), F(1, 10**12)
# current theta and the oldest D=1 queue slot, in units pi/2
THETA, OLDEST, OMEGA = [0, 1, 2], [1, 0, 2], [0, 0, 1]
# tau=pi: ((omega_i + omega_j)/2) tau is (omega_i+omega_j)*pi/2
B = [[F(0), F(1, 4), F(1, 10)],
     [F(1, 4), F(0), F(1, 5)],
     [F(1, 10), F(1, 5), F(0)]]
ROOTS = [(F(1), F(0)), (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1))]

def probe(*, read_newest=False, omit_offset=False, pre_gate=False, old_report=False):
    delay = THETA if read_newest else OLDEST
    # C initially zero: alpha*C+(1-alpha)*exp(i*angle)
    coherence = [[tuple((1-ALPHA)*z for z in ROOTS[
        (THETA[i]-delay[j]-(0 if omit_offset else OMEGA[i]+OMEGA[j])) % 4])
        for j in range(N)] for i in range(N)]
    # For these quarter-turn roots each updated complex norm is exactly 1/2.
    for row in coherence:
        for re, im in row:
            assert re*re + im*im == F(1, 4)
    reported = [[F(0) if i == j or old_report else F(1, 2)
                 for j in range(N)] for i in range(N)]
    drive = [[(ETA+MU)*reported[i][j]-MU for j in range(N)] for i in range(N)]
    proposal = [[F(0) if i == j else max(F(0), B[i][j]+DT*(drive[i][j]-GAMMA*B[i][j]))
                 for j in range(N)] for i in range(N)]
    rows = [sum(row, F(0)) for row in proposal]
    active = any(row > CAP for row in rows)
    scales = [min(F(1), CAP/(row+EPS)) for row in rows]
    weights = [[proposal[i][j]*min(scales[i], scales[j]) if active else proposal[i][j]
                for j in range(N)] for i in range(N)]
    used = B if pre_gate else weights
    residual = [DT*(OMEGA[i] + sum(
        (used[i][j]*ROOTS[(delay[j]-THETA[i]) % 4][1] for j in range(N)), F(0)))
        for i in range(N)]
    # Use only rational bounds 3 < pi < 4: r is small, each phase stays in [0,2*pi).
    assert all(abs(t) < F(1, 100) for t in residual)
    # A negative residual at quarter-turn zero wraps to 2*pi + residual.
    next_theta = [4 if q == 0 and r < 0 else q for q, r in zip(THETA, residual)]
    assert all((q == 4 and r < 0) or (q == 0 and r >= 0) or q in (1, 2)
               for q, r in zip(next_theta, residual))
    return {"coherence_re_im": [[[str(a), str(b)] for a,b in row] for row in coherence],
            "reported": [[str(x) for x in row] for row in reported],
            "proposal_rows": [str(x) for x in rows], "gate_on": active,
            "weights": [[str(x) for x in row] for row in weights],
            "phase_quarter_pi": next_theta, "phase_rational_residual": [str(x) for x in residual],
            "next_history_oldest_quarter_pi": THETA,
            "next_history_newest_quarter_pi": next_theta,
            "next_history_newest_rational_residual": [str(x) for x in residual]}

if __name__ == '__main__':
    base = probe()
    mutants = {name: probe(**kw) for name, kw in {
        'pre_gate': {'pre_gate': True}, 'newest_delay': {'read_newest': True},
        'missing_offset': {'omit_offset': True}, 'old_R': {'old_report': True},
    }.items()}
    differences = {name: sorted(k for k in base if base[k] != val[k])
                   for name, val in mutants.items()}
    assert all(differences.values()), differences
    print(json.dumps({'baseline': base, 'mutant_differing_fields': differences}, indent=2))
