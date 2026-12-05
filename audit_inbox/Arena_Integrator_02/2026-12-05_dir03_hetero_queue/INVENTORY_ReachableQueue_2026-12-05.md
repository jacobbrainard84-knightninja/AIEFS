# INVENTORY — ReachableQueue (DIRECTION-03 Part A)

Subject `main 2c4a460` = `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Path at pin: `lean/AIEFGateCore/AIEFGateCore/ReachableQueue.lean`.
Git blob `ff56780bd374fd039f2163593c9cb583e29d07a8`; sha256 `358b2a7b4345485cec0474eb047c8acb78a5eac94d7285e0e6ef9b8ddfadaaac`; 169 lines.
Counts from my own extraction (`evidence_files/d03_extraction_2c4a460.json`, d02 counting rule: comments blanked before matching; line numbers 1-based at the kind keyword).

| Quantity | Lead extraction | My extraction | Match |
|---|---:|---:|---|
| theorems | 11 | 11 | ✓ |
| lemmas | 0 | 0 | ✓ |
| private | 0 | 0 | ✓ |
| def | 11 | 11 | ✓ |
| abbrev | 0 | 0 | ✓ |
| `#print axioms` commands | 11 (lines 103–107, 162–167) | 11 | ✓ |
| lines | 169 | 169 | ✓ |

(The file also has 1 `structure` — `State:27` — counted separately from `def` by my rule; the Lead's 11 defs are the 11 `def`s.)

## Imports

- `import AIEFGateCore.EngineStepRef`
- `import Mathlib.Analysis.SpecialFunctions.Trigonometric.Angle`

## Module header (verbatim)

Lines 9-20:

```
/-!
# Reachable finite history queue (Arena D7)

Research candidate. An engine-order finite queue (index 0 oldest, index `d` newest) with a
drop-oldest/append shift. Every reachable state from a consistent start (current phase equals the
newest slot on the circle) stays consistent, for any next-phase rule; `bad_breaks_reference` shows
an inconsistent start breaks the newest-slot reference. Exact reals; not the Python list or
float64. Value probes and `false_*` witnesses for the mutation harness are appended (SPEC §17).

Source: audit-inbox `41335f0` MERGE_MANIFEST, verdict D7, deposit sha256 `7ee20295…`; proofs and
statements unchanged from the deposit.
-/
```

Lines 109-111:

```
/-! ### Value probes and negations used by the mutation harness (SPEC §17)

The probes evaluate `shift`, `view` and `head` at closed data straight from their definitions. -/
```

## Declarations (verbatim signatures, line at the kind keyword)

**structure `State:27`** — docstring:

```
/-- Engine-order queue: index 0 is oldest; index d is newest. -/
```

```
structure State (n d : ℕ)
```

**def `newestIndex:31`**

```
def newestIndex (d : ℕ) : Fin (d + 1)
```

**def `reverseIndex:32`**

```
def reverseIndex (d : ℕ) (k : Fin (d + 1)) : Fin (d + 1)
```

**def `view:35`**

```
def view (n d : ℕ) (s : State n d) (k : Fin (d + 1)) (i : Fin n) : ℝ
```

**def `Consistent:38`**

```
def Consistent (n d : ℕ) (s : State n d) : Prop
```

**def `shift:43`** — docstring:

```
/-- Drop oldest and append next theta. The input next theta can be any function;
this is stronger than restricting to a particular weight or phase rule. -/
```

```
def shift (n d : ℕ) (s : State n d) (out : Fin n → ℝ) : State n d
```

**theorem `shift_consistent:48`** — docstring:

```
/-- The appended value makes even an inconsistent input consistent after one step. -/
```

```
theorem shift_consistent (n d : ℕ) (s : State n d) (out : Fin n → ℝ) :
    Consistent n d (shift n d s out)
```

**def `iterate:54`** — docstring:

```
/-- State-dependent steps preserve consistency for arbitrary numbers of steps. -/
```

```
def iterate (n d : ℕ) (next : State n d → Fin n → ℝ) : ℕ → State n d → State n d
  | 0, s => s
  | t + 1, s => iterate n d next t (shift n d s (next s))
```

**theorem `reachable_consistent:58`**

```
theorem reachable_consistent (n d : ℕ) (next : State n d → Fin n → ℝ)
    (s : State n d) (h : Consistent n d s) (t : ℕ) :
    Consistent n d (iterate n d next t s)
```

**theorem `view_shift:66`** — docstring:

```
/-- Newest-first shift at every nonzero retained lag. -/
```

```
theorem view_shift (n d : ℕ) (s : State n d) (out : Fin n → ℝ)
    (k : Fin (d + 1)) (hk : k.val > 0) (i : Fin n) :
    view n d (shift n d s out) k i =
      view n d s ⟨k.val - 1, by have := k.isLt; omega⟩ i
```

**def `head:78`** — docstring:

```
/-- Matrix head uses oldest stored phase and current theta, as in the engine. -/
```

```
noncomputable def head (n d : ℕ) (dt omega : ℝ) (W : Fin n → Fin n → ℝ)
    (s : State n d) (i : Fin n) : ℝ
```

**def `step:83`**

```
noncomputable def step (n d : ℕ) (dt omega : ℝ) (W : Fin n → Fin n → ℝ)
    (s : State n d) : State n d
```

**theorem `step_reachable_consistent:87`**

```
theorem step_reachable_consistent (n d : ℕ) (dt omega : ℝ)
    (W : Fin n → Fin n → ℝ) (s : State n d) (h : Consistent n d s) (t : ℕ) :
    Consistent n d (iterate n d (fun x => (step n d dt omega W x).theta) t s)
```

**def `bad:93`** — docstring:

```
/-- An inconsistent finite initial history: current phase zero, newest π. -/
```

```
noncomputable def bad : State 1 1
```

**theorem `bad_breaks_reference:97`** — docstring:

```
/-- At lag one the actual retained newest value differs from the reference
that substitutes theta in slot zero. -/
```

```
theorem bad_breaks_reference :
    (view 1 1 (step 1 1 1 0 (fun _ _ => 0) bad) 1 0 : Real.Angle) ≠
    (EngineStepRef.phaseStep 1 1 1 0 0
      (fun k _ => if k = 0 then 0 else Real.pi) 1 0 : Real.Angle)
```

**def `probeState:114`** — docstring:

```
/-- One node, `d = 1`: current phase `0`, slot `j` holds `j` (oldest `0`, newest `1`). -/
```

```
def probeState : State 1 1
```

**def `probeQ:117`** — docstring:

```
/-- One node, `d = 1`: current phase `0`, oldest slot `π/2`, newest slot `0`. -/
```

```
noncomputable def probeQ : State 1 1
```

**theorem `probe_shift_values:122`** — docstring:

```
/-- Shifting in `5`: the newest slot is `5`, the oldest takes the old newest `1`. An unshifted queue
gives oldest `0`; not appending gives newest `1`. -/
```

```
theorem probe_shift_values :
    (shift 1 1 probeState (fun _ => 5)).history 1 0 = 5 ∧
      (shift 1 1 probeState (fun _ => 5)).history 0 0 = 1
```

**theorem `probe_view_values:128`** — docstring:

```
/-- The newest-first view reads slot `d - k`: lag 0 is the newest `1`, lag 1 the oldest `0`. -/
```

```
theorem probe_view_values : view 1 1 probeState 0 0 = 1 ∧ view 1 1 probeState 1 0 = 0
```

**theorem `probe_head_value:132`** — docstring:

```
/-- The head reads the OLDEST slot: `0 + 1·(0 + 1·sin(π/2 - 0)) = 1`; the newest slot gives `0`. -/
```

```
theorem probe_head_value : head 1 1 1 0 (fun _ _ => 1) probeQ 0 = 1
```

**theorem `false_reachable_no_consistent:136`** — docstring:

```
/-- Dropping consistency from `reachable_consistent` is false (`bad`, `t = 0`). -/
```

```
theorem false_reachable_no_consistent :
    ¬ (∀ (n d : ℕ) (next : State n d → Fin n → ℝ) (s : State n d) (_h : True) (t : ℕ),
      Consistent n d (iterate n d next t s))
```

**theorem `false_view_shift_no_pos:145`** — docstring:

```
/-- Dropping `0 < k` from `view_shift` is false (`k = 0`: the newest slot is the appended `5`). -/
```

```
theorem false_view_shift_no_pos :
    ¬ (∀ (n d : ℕ) (s : State n d) (out : Fin n → ℝ) (k : Fin (d + 1)) (_hk : True) (i : Fin n),
      view n d (shift n d s out) k i = view n d s ⟨k.val - 1, by have := k.isLt; omega⟩ i)
```

**theorem `false_step_reachable_no_consistent:154`** — docstring:

```
/-- Dropping consistency from `step_reachable_consistent` is false (`bad`, `t = 0`). Audit note
N5. -/
```

```
theorem false_step_reachable_no_consistent :
    ¬ (∀ (n d : ℕ) (dt omega : ℝ) (W : Fin n → Fin n → ℝ) (s : State n d) (_h : True) (t : ℕ),
      Consistent n d (iterate n d (fun x => (step n d dt omega W x).theta) t s))
```

## `#print axioms` commands (comment-blanked count; each theorem has exactly one)

- `ReachableQueue:103`: `#print axioms bad_breaks_reference`
- `ReachableQueue:104`: `#print axioms shift_consistent`
- `ReachableQueue:105`: `#print axioms reachable_consistent`
- `ReachableQueue:106`: `#print axioms view_shift`
- `ReachableQueue:107`: `#print axioms step_reachable_consistent`
- `ReachableQueue:162`: `#print axioms false_step_reachable_no_consistent`
- `ReachableQueue:163`: `#print axioms probe_shift_values`
- `ReachableQueue:164`: `#print axioms probe_view_values`
- `ReachableQueue:165`: `#print axioms probe_head_value`
- `ReachableQueue:166`: `#print axioms false_reachable_no_consistent`
- `ReachableQueue:167`: `#print axioms false_view_shift_no_pos`

## Does NOT say (real negations)

1. The queue is exact-real: the module docstring `ReachableQueue:15-16` says "Exact reals; not the Python list or float64"; the engine list operations are mirrored in shape, not in arithmetic.
2. `head`'s sum runs over all `j : Fin n`, including `j = i`; this matches the engine's vectorised sum at `:833-835` (which also includes the diagonal entry) and both reduce to the same value only under a zero-diagonal weight matrix — a property `head`'s signature does not require.
3. `reachable_consistent` and `step_reachable_consistent` assume a consistent start (`h : Consistent n d s`); `false_reachable_no_consistent` and `false_step_reachable_no_consistent` refute the forms without that hypothesis, using `bad`.
4. `step` wraps the head with `toIcoMod Real.two_pi_pos 0` and carries no gate, no projection, no weight update and no shuffle; those engine components are not modelled in this module.
5. `bad_breaks_reference` exhibits one inconsistent start (`bad`) breaking the newest-slot reference at lag one; a claim about all inconsistent starts is not part of the statement.
6. `Consistent` compares angles (`Real.Angle`); exact-real equality of `theta` and the newest history slot is not claimed.

## Notes

- Queue convention: index `0` is oldest, index `d` newest (structure docstring `ReachableQueue:26` "Engine-order queue: index 0 is oldest; index d is newest."), matching the engine list order (`pop(0)` drops oldest, `append` adds newest at engine `:842-844`).
- `probe_head_value:132` (docstring at `ReachableQueue:131`): "The head reads the OLDEST slot: `0 + 1·(0 + 1·sin(π/2 - 0)) = 1`; the newest slot gives `0`." — direct closed-number evidence for the delayed slot.
