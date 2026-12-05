# INVENTORY — QueueComposition (DIRECTION-03 Part A)

Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Path at pin: `lean/AIEFGateCore/AIEFGateCore/QueueComposition.lean`.
Git blob `e273dcbc3df46e59314bc6ba76f9c0b474f4a878`; sha256 `73d21ee7511a111895caddadb3ff8ecd14619dc07e521c206e7090a8d71fab6c`; 140 lines.
Counts from my own extraction (`evidence_files/d03_extraction_2c4a460.json`, d02 counting rule: comments blanked before matching; line numbers 1-based at the kind keyword).

| Quantity | Lead extraction | My extraction | Match |
|---|---:|---:|---|
| theorems | 8 | 8 | ✓ |
| lemmas | 0 | 0 | ✓ |
| private | 0 | 0 | ✓ |
| def | 2 | 2 | ✓ |
| abbrev | 0 | 0 | ✓ |
| `#print axioms` commands | 8 (lines 90–91, 132–135, 137–138) | 8 | ✓ |
| lines | 140 | 140 | ✓ |

## Imports

- `import AIEFGateCore.MatrixPhaseBridge`
- `import AIEFGateCore.ReachableQueue`

## Module header (verbatim)

Lines 9-19:

```
/-!
# Finite queue composed with the matrix bridge (Arena D8)

Research candidate. Views the finite `ReachableQueue` state as the newest-first
`MatrixPhaseBridge` state, transfers consistency, and shows that from a constant initial queue
every fixed-`W` iterate agrees with the matrix reference on every retained circle coordinate.
Value probes and a `false_*` witness are appended (SPEC §17).

Source: audit-inbox `41335f0` MERGE_MANIFEST, verdict D8, deposit sha256 `7a1b1b00…`; proofs and
statements unchanged from the deposit.
-/
```

Lines 93-93:

```
/-! ### Value probes and a negation used by the mutation harness (SPEC §17) -/
```

## Declarations (verbatim signatures, line at the kind keyword)

**def `abstractState:28`** — docstring:

```
/-- Finite oldest-first queue viewed as the earlier newest-first abstract state.
The arbitrary zero tail is never observed in retained slots. -/
```

```
def abstractState (n d : ℕ) (s : ReachableQueue.State n d) : MatrixPhaseBridge.State n
```

**theorem `consistent_transfer:32`** — docstring:

```
/-- Translate the finite queue invariant to the exact hypothesis used by the bridge. -/
```

```
theorem consistent_transfer (n d : ℕ) (s : ReachableQueue.State n d)
    (h : ReachableQueue.Consistent n d s) :
    MatrixPhaseBridge.Consistent n (abstractState n d s)
```

**def `initState:39`** — docstring:

```
/-- Standard initial history contains d+1 copies of the initial theta. -/
```

```
def initState (n d : ℕ) (theta : Fin n → ℝ) : ReachableQueue.State n d
```

**theorem `initialized_consistent:42`**

```
theorem initialized_consistent (n d : ℕ) (theta : Fin n → ℝ) :
    ReachableQueue.Consistent n d (initState n d theta)
```

**theorem `finite_abstract_step:48`** — docstring:

```
/-- The finite and unbounded models agree on retained queue slots after one step. -/
```

```
theorem finite_abstract_step (n d k : ℕ) (dt omega : ℝ)
    (W : Fin n → Fin n → ℝ) (s : ReachableQueue.State n d) (hk : k ≤ d)
    (i : Fin n) :
    ReachableQueue.view n d (ReachableQueue.step n d dt omega W s) ⟨k, by omega⟩ i =
      (MatrixPhaseBridge.engineStep n d dt omega W (abstractState n d s)).history k i
```

**theorem `initialized_trajectory_bridge:69`** — docstring:

```
/-- Starting with a constant finite queue, every fixed-W iterate satisfies the
old bridge hypothesis and the following step agrees with the matrix reference
on every retained circle coordinate. -/
```

```
theorem initialized_trajectory_bridge (n d k t : ℕ) (dt omega : ℝ)
    (W : Fin n → Fin n → ℝ) (theta : Fin n → ℝ) (hd : 0 < d) (hk : k ≤ d)
    (i : Fin n) :
    let s := ReachableQueue.iterate n d
      (fun x => (ReachableQueue.step n d dt omega W x).theta) t (initState n d theta)
    MatrixPhaseBridge.Consistent n (abstractState n d s) ∧
      (ReachableQueue.view n d (ReachableQueue.step n d dt omega W s)
        ⟨k, by omega⟩ i : Real.Angle) =
      (MatrixPhaseBridge.matrixStep n d dt omega W
        (MatrixPhaseBridge.refInput n (abstractState n d s)) k i : Real.Angle)
```

**theorem `probe_abstractState_values:97`** — docstring:

```
/-- The abstract view is newest-first: lag 0 is the newest finite slot `1`, the unobserved tail
`0`. -/
```

```
theorem probe_abstractState_values :
    (abstractState 1 1 ReachableQueue.probeState).history 0 0 = 1 ∧
      (abstractState 1 1 ReachableQueue.probeState).history 1 0 = 0
```

**theorem `probe_initState_values:104`** — docstring:

```
/-- The initial queue holds `d + 1` copies of the initial phase. -/
```

```
theorem probe_initState_values :
    (initState 1 1 (fun _ => 2)).history 1 0 = 2 ∧ (initState 1 1 (fun _ => 2)).theta 0 = 2
```

**theorem `false_transfer_no_consistent:109`** — docstring:

```
/-- Dropping the queue invariant from `consistent_transfer` is false (`ReachableQueue.bad`). -/
```

```
theorem false_transfer_no_consistent :
    ¬ (∀ (n d : ℕ) (s : ReachableQueue.State n d) (_h : True),
      MatrixPhaseBridge.Consistent n (abstractState n d s))
```

**theorem `false_finite_step_head_slot:121`** — docstring:

```
/-- `finite_abstract_step` reading slot `0` of the unbounded step instead of slot `k` is false
(`probeState`, `dt = 0`, `k = 1`: the retained lag-1 value `1` against the new head `0`). Audit
note N5. -/
```

```
theorem false_finite_step_head_slot :
    ¬ (∀ (n d k : ℕ) (dt omega : ℝ) (W : Fin n → Fin n → ℝ) (s : ReachableQueue.State n d)
      (hk : k ≤ d) (i : Fin n),
      ReachableQueue.view n d (ReachableQueue.step n d dt omega W s) ⟨k, by omega⟩ i =
        (MatrixPhaseBridge.engineStep n d dt omega W (abstractState n d s)).history 0 i)
```

## `#print axioms` commands (comment-blanked count; each theorem has exactly one)

- `QueueComposition:90`: `#print axioms finite_abstract_step`
- `QueueComposition:91`: `#print axioms initialized_trajectory_bridge`
- `QueueComposition:132`: `#print axioms false_finite_step_head_slot`
- `QueueComposition:133`: `#print axioms probe_abstractState_values`
- `QueueComposition:134`: `#print axioms probe_initState_values`
- `QueueComposition:135`: `#print axioms false_transfer_no_consistent`
- `QueueComposition:137`: `#print axioms consistent_transfer`
- `QueueComposition:138`: `#print axioms initialized_consistent`

- Comment mention, NOT a command — `QueueComposition:136`: `-- deposit theorems that had no `#print` (a `--` comment; per the direction this is not counted as a command).

## Does NOT say (real negations)

1. `aief_experiment_engine_v1.py` does not occur in the module text; the agreements proved here are with the Lean definitions `MatrixPhaseBridge.engineStep` and `MatrixPhaseBridge.matrixStep` (called "the matrix reference" in the module docstring `QueueComposition:13-14`).
2. `finite_abstract_step` compares retained slots `k ≤ d` only (`hk : k ≤ d`); the module docstring `QueueComposition:27` records that "The arbitrary zero tail is never observed in retained slots."
3. `initialized_trajectory_bridge` assumes `0 < d` (`hd`) and a constant initial queue (`initState`), and compares circle coordinates (`Real.Angle`); the exact-real equality is claimed only in `finite_abstract_step`.
4. Float64 arithmetic is not formalized here; `MatrixPhaseBridge`'s own docstring `MatrixPhaseBridge:17-18` says "Not a formalization of Python, adaptive weights, or a stability theorem."

## Notes

- `abstractState:28` embeds the finite queue into `MatrixPhaseBridge.State n` via `ReachableQueue.view` (newest-first) with an arbitrary zero tail beyond slot `d`.
- Coverage note for the seats: `MatrixPhaseBridge` is not one of the four inventoried modules; its own engine-mirroring claims cite engine commit `0a6a2f62ea9af147cac60a7be30d85d6b37fe52a` in its docstring `MatrixPhaseBridge:30`, not the pinned engine text of this delivery.
