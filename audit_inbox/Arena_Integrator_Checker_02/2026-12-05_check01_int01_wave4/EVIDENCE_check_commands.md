# AIC02 evidence — commands actually run

All commands run 2026-12-05 from a clone at `/home/user/AIEFS`, all read-only.
`PIN=2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`, `W=ef64e485cc489eec872f7094aac1ea9443dd4955`.

## Pin verification
    git show $PIN:aief_experiment_engine_v1.py | sha256sum
    # ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede  (matches)
    git rev-parse $PIN:lean/AIEFGateCore/AIEFGateCore/{PhaseIncrement,PhaseCoherence,CoherenceMotion,FrequencyLock}.lean
    # 35e442fe… / 20b46f1a… / 420f2c70… / a930fa9e…  (all four match DIRECTION-04)

## C1 counts (my own scan, my own tool)
    python3 audit_inbox/Arena_Integrator_Checker_02/Evidence_Files/aic02_scan_decls.py \
      --git $PIN --json my_scan.json \
      lean/AIEFGateCore/AIEFGateCore/{PhaseIncrement,PhaseCoherence,CoherenceMotion,FrequencyLock}.lean
    # PhaseIncrement def=5 thm=6 private=0
    # PhaseCoherence  def=14 thm=50 private=5
    # CoherenceMotion def=9 thm=43 private=7
    # FrequencyLock   def=3 thm=21 private=0     (lemma=0 everywhere)

## C2 line refs and verbatim signatures (120/120 each)
    # for every "## `name` — line N" heading in the worker's four inventories:
    #   compare N to my_scan's line for that name           -> 120/120 match
    #   diff the following ```lean block, whitespace-normalised,
    #   against the pinned blob at lines N..N+len            -> 120/120 match
    # method and output are in the session log; the comparison is reproducible
    # with the worker's inventory files and my_scan.json.

## C3 M8 exact arithmetic
    python3 - <<'PY'
    from fractions import Fraction as F
    om=[F(x) for x in "1.00 1.02 1.50 2.00 2.01 1.01 1.03 1.51 2.02 2.00 1.00 1.04".split()]
    mean=sum(om)/12
    print(sum(om), mean, mean==F(857,600))
    print(-((F(1,100))/(25/mean)), -((F(1,100))/(25/mean))==F(-857,1500000))
    PY
    # 857/50 True    -857/1500000 True

## C4 ledger (all 13 fields x 80 rows)
    git show $PIN:registry/claims.csv > claims.csv
    # token-boundary search for the 4 modules/paths/basenames -> 0 hits
    # token-boundary search for all 120 theorem names        -> 0 hits

## C5 process
    git show --stat --format="" ce14cd4        # 1 file, 51 insertions -> prediction-only
    git diff --name-only c021121..ef64e48      # only audit_inbox/Arena_Integrator_01/
    git log -1 --format=%ad --date=iso ef64e48 # 17:13:24 vs "written 17:13:13" -> consistent

## The single disagreement D-1
    git show $PIN:lean/AIEFGateCore/AIEFGateCore/FrequencyLock.lean | grep -c '#print axioms'   # 20
    # my scan: 21 theorems in that file; common_rate_input_ne_zero is at line 205
    grep -c common_rate_input_ne_zero <the 335-354 table in DIRECTION_04A_OBSERVATION>          # 0

## NOT RUN
Lean compile/elaboration, CI dispatch, engine execution, any deposited script,
research/lean_gate tests, lean_mutation_check.py, any axiom check.
