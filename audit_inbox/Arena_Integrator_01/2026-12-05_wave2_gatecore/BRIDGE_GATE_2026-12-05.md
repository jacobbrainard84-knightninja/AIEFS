# Part B — gate guard

Written 2026-12-05T01:08:10Z GMT (`date -u`). Subject `f1ea145ff127eeed8ba2496545b401b034ccdeb1`; engine SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`, independently hashed from the Git blob. Prediction: MIRRORS — **NOT BLIND (evidence partly seen before commit)**.

**Verdict: MIRRORS at the idealised predicate level, conditionally**, not bit-for-bit Python equivalence. With a nonempty finite vertex set and a faithful correspondence between the symmetric zero-diagonal matrix and the Lean edge representation, the existential gap test corresponds mathematically to the minimum gap test. Lean's `EngineGate` is an additional parameter relation, not itself the guard; exact reals and Python/NumPy floating-point arithmetic can disagree near the strict threshold. No machine-checked cross-language linkage has been established here.

Source quotes at `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/GateMap.lean`:

```lean
-- lines 117–123
/-- Unsigned incidence coefficient `A_{i e}` (1 per endpoint equal to `i`). -/
def incCoeff (i : V) (e : E) : ℝ :=
  (if G.src e = i then 1 else 0) + (if G.dst e = i then 1 else 0)
/-- Unsigned incidence action `(A h)_i = Σ_e A_{i e} h_e`; for `h = x` this is the row sum `q_i`. -/
def incAct (h : E → ℝ) (i : V) : ℝ :=
  ∑ e, incCoeff G i e * h e
-- lines 133–140
/-- Engine gate test `min_i (a - q · q_i) < delta` (engine `:804-805`). -/
def GateOn (x : E → ℝ) : Prop :=
  ∃ i, p.gapA - p.gapQ * incAct G x i < p.gapDelta
open Classical in
/-- One `B`-only engine step: gate applied iff the gate test fires (engine `:808-823`). -/
def stepB (drive B : E → ℝ) : E → ℝ :=
  if GateOn p G (prop p drive B) then gated p G (prop p drive B) else prop p drive B
-- lines 393–397
structure EngineGate (p : Params) : Prop where
  link : p.cap * p.gapQ = p.gapA - p.gapDelta
  gapQ_pos : 0 < p.gapQ
  cap_pos : 0 < p.cap
  eps_pos : 0 < p.ε
```

Python `aief_experiment_engine_v1.py` lines 795–797, 803–805 and 810–812:

```python
B_unprojected = np.maximum(B_unprojected, 0.0)
B_unprojected = 0.5 * (B_unprojected + B_unprojected.T)
np.fill_diagonal(B_unprojected, 0.0)
row_sum_pre = np.sum(B_unprojected, axis=1)
g_min_pre = float(np.min(config.a - config.q * row_sum_pre))
pre_violation = bool(g_min_pre < config.delta)
if pre_violation:
    scale = np.minimum(1.0, config.capacity / (row_sum_pre + config.scale_epsilon))
    B_projected = B_unprojected * np.minimum.outer(scale, scale)
```

This does **NOT** say that Lean's edge proposal equals the engine's symmetrised matrix proposal on arbitrary inputs, that floating-point comparisons always match real comparisons, or that full trajectories or the science are verified. The correspondence of representations and actual inputs is assumed, not proven. Engine execution, Lean build, axiom checks, and CI log retrieval: NOT RUN.

**Scaling comparison — MIRRORS conditionally** (`f1ea145`): Lean `gated` multiplies each edge by the minimum of its endpoint scales (GateMap.lean:125–131), matching the elementwise `np.minimum.outer(scale, scale)` multiplication (engine:810–813) under the same edge/matrix and scale correspondence; exact real versus floating-point differences and the engine’s diagonal clearing remain qualifications.
