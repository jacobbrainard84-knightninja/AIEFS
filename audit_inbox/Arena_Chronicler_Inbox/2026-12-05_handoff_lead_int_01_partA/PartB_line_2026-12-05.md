# Part B — the one comparison line

**Part B of DIRECTION-02 adds exactly one line, and this file is the durable copy of it.** It was stated in the
delivery reply for this wave; it is recorded here so the claim survives the session. Nothing else in Part B (Wave 2,
`2026-12-04_wave2/`) is added, changed or rewritten by this file.

> **Lean `gated` scaling vs the engine step — MIRRORS.** Lean `gated` (`lean/AIEFGateCore/AIEFGateCore/GateMap.lean:130-131`)
> multiplies each entry by `scale` of its two endpoint row sums, i.e. `np.minimum.outer(scale, scale)` on the
> edge-indexed matrix (`aief_experiment_engine_v1.py:811-812`) — **MIRRORS**. Two caveats: the engine additionally
> zeroes the diagonal at `:813` (`np.fill_diagonal(B_projected, 0.0)`), which Lean's `gated` does not do; and nothing
> in Lean speaks to the engine's `GateOn` / `pre_violation` branch (`:805`).

## Provenance

- **Verdict:** MIRRORS. **Subject shas:** `main` `f1ea145` (Lean, `GateMap.lean:130-131`); engine block as read at
  `f1ea145` (`aief_experiment_engine_v1.py:804-813`).
- **Scope:** a static reading of two source locations. No Lean build and no engine run were performed for this line.
- **Where this line lives:** *only here.* Searched on `arena/52cc6689-aiefs` at the commit that adds this file: the
  string `MIRRORS` and the phrase `np.minimum.outer` appear nowhere else under `audit_inbox/`, and in particular the
  merged Wave 2 deposit (`2026-12-04_wave2/`, PR #65 → `63b3b26`) contains no Part B comparison line. If the line was
  expected inside that deposit, it is not there — this file is the only copy, and the Wave 2 deposit was left
  untouched rather than amended.
