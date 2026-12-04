# Lead sandbox commands — used for the 0dba124 rebuild
Date: 2026-12-02 02:05 GMT. Author: Auditor 002 (Lead). Companion to DIRECTION-24. This is what the Lead actually ran, written so someone else can compare environments. Placeholders only: `<repo>`, `<worktree>`, `<cache>`, `<deposit>`. No deposited script is executed.

## Environment

- Base commit: `c210c69d1fce6cde5f7791120ced4f78cc5d5215`.
- Lean: the pin in `lean/AIEFGateCore/lean-toolchain`, which is `leanprover/lean4:v4.33.1`.
- Package pin: `lean/AIEFGateCore/lake-manifest.json` must be byte-identical between the worktree and the reused lake cache.
- Networking is off for every `lake build`, via `unshare -rn`.
- The locked engine is never edited, never run, and is not on the Lean build path.
- Untrusted Lean is compiled in a disposable worktree of `c210c69`, outside the research checkout. Do not write into the research tree.
- `pgrep -f lake` must show nothing before a batch starts.

## Full command sequence

```sh
# 0. Confirm the base and that no lake process is running.
git -C <repo> rev-parse c210c69
pgrep -f lake || true

# 1. Export a disposable copy of only the GateCore tree at that commit.
mkdir -p <worktree>
git -C <repo> archive c210c69 lean/AIEFGateCore | tar -x -C <worktree>

# 2. Reuse a lake package cache. The cache's lake-manifest.json must be
#    byte-identical to <worktree>/lean/AIEFGateCore/lake-manifest.json.
#    Copy (or symlink) the packages tree only; do not overwrite files in <repo>.
mkdir -p <worktree>/lean/AIEFGateCore/.lake
cp -a <cache>/packages <worktree>/lean/AIEFGateCore/.lake/

# 3. Copy deposited supporting Lean (witnesses, fixtures, A3 pin/surface
#    files) into the worktree library root. Do not copy harness scripts,
#    and do not run mutate.py, run_*.sh, verify scripts, or oracles.
#    Example for the M12 wave:
DEP=<deposit>/2026-12-01_132507_AIEFS_Direction23Plus
G=<worktree>/lean/AIEFGateCore/AIEFGateCore
cp "$DEP"/M12/supporting/A1InputQueue.lean "$G"/
cp "$DEP"/M12/supporting/A1ExactProbe.lean "$G"/
cp "$DEP"/M12/supporting/A1M06Fixture.lean "$G"/
cp "$DEP"/M12/supporting/A1M12ActualWitness.lean "$G"/
cp "$DEP"/M12/supporting/A1M12BaselineWitness.lean "$G"/
# Keep a private copy of the deposited A1ComposedStep (sha 7dccc949…5c88dfa)
# for cutting and editing. Do not mutate the deposit.

# 4. Cut A1ComposedStep to definitions-only (stop before
#    `theorem weights_step`), then apply exactly one predeclared
#    replacement. This is an auditor-owned edit, not a deposited script.
#    For M12 the unique replacement is:
#      sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)
#        ->  (fun i j => (1 / 25) * reported (coherenceNext c s) i j - 3 / 100)
#    Confirm the old text occurs once, write BASE.lean and M12.lean, and
#    check that the hunk matches the deposited diffs/M12.diff.txt.

# 5. Builds, networking off. Record exit codes and the first error / axiom lines.
cd <worktree>/lean/AIEFGateCore

# Baseline producer and baseline exact-value witness.
cp <private>/BASE.lean "$G"/A1ComposedStep.lean
unshare -rn lake build AIEFGateCore.A1ComposedStep
unshare -rn lake build AIEFGateCore.A1M12BaselineWitness

# Optional semantic control, auditor-written (not deposited):
#   (engineStep cfg state).weights 0 1 ≠ 19989/80000
# compiled against the baseline producer.
unshare -rn lake build AIEFGateCore.A1M12AuditBaseCross

# Wrong variant: mutant witness on the unmutated producer. Expect failure.
unshare -rn lake build AIEFGateCore.A1M12ActualWitness

# Mutant producer and mutant exact-value witness.
cp <private>/M12.lean "$G"/A1ComposedStep.lean
unshare -rn lake build AIEFGateCore.A1ComposedStep
unshare -rn lake build AIEFGateCore.A1M12ActualWitness

# Wrong variant: baseline witness on the mutant producer. Expect failure.
unshare -rn lake build AIEFGateCore.A1M12BaselineWitness

# Restore the unmutated producer and rebuild the baseline witness.
cp <private>/BASE.lean "$G"/A1ComposedStep.lean
unshare -rn lake build AIEFGateCore.A1M12BaselineWitness
```

The M08 batch is the same pattern, with `A1ProbeState`, `A1ProbeCoherence`, `A1M08BaselineWitness` and `A1M08ActualWitness`, and the unique replacement

```
s.history ⟨0, Nat.zero_lt_succ d⟩
  ->  s.history ⟨d, Nat.lt_succ_self d⟩
```

The A3 batch copies `A3ReachableGate.lean`, `A3PinSurface.lean` and `A3StatementPins.lean` from the deposit (byte-identical to the `2026-11-29_AIEFS_ComposedStep/` copies). Baseline:

```sh
unshare -rn lake build AIEFGateCore.A3StatementPins
```

Each pin mutant is one exact text replacement in `A3PinSurface.lean` (M01: min-endpoint factor → row-`i` only; M11 product; M11 headline `6/5` → `1`), then:

```sh
unshare -rn lake build AIEFGateCore.A3PinSurface
unshare -rn lake build AIEFGateCore.A3StatementPins
```

Each fixture mutant is one exact text replacement in `A3ReachableGate.lean` (M02 over-cap `B`; M03 `D := 0`; M04 stretch cutoff `6/5` → `2`), then:

```sh
unshare -rn lake build AIEFGateCore.A3ReachableGate
```

Restore the unmutated files and rebuild `A3StatementPins` at the end.

## What is checked in the logs

- Successful value or pin theorems print only `[propext, Classical.choice, Quot.sound]`.
- A failed elaboration may show `sorryAx`. That is a failure, not an accepted proof.
- Wrong-variant controls may fail at a tactic (`unfold`, `rfl`, `change`) or at a type mismatch. Record the first error. Those failures alone are not the semantic kill; the exact-value (or explicit-negation) theorems are.
- Job counts are recorded when the build lists them (for example 2226 for a definitions-only `A1ComposedStep` producer on this base). They are a sanity check, not a verdict.

## Cleanup

Remove the disposable `<worktree>` when the batch is done. Do not leave a modified GateCore tree inside `<repo>`.
