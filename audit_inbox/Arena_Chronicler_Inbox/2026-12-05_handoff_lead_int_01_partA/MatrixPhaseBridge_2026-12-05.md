# Part A — `MatrixPhaseBridge.lean` (14 top-level declarations, 0 private)

- **Subject:** `main` `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/MatrixPhaseBridge.lean` (264 lines)
- **Extraction:** 14 top-level declarations, statements quoted verbatim; **0 private**
- **Ledger search:** all 13 fields of `registry/claims.csv` @ `f1ea145` (80 rows), on each declaration name and on
  `MatrixPhaseBridge` (`evidence_files/partA_matrixphasebridge_search.txt`)
- **Not run:** Lean, `lake`, axiom check, engine.

**Headline: 14 of 14 are NONE**, and the string `MatrixPhaseBridge` appears in no field of any row. The file's own
header calls itself a research candidate and says it is "not a formalization of Python, adaptive weights, or a
stability theorem", and records an unverified deposit date ("lead-note date conflicts, see note, but no such note is
in the deposited file"). Nothing in the ledger records that it exists.

---

## 1. `matrix_to_scalar` — line 47
```lean
theorem matrix_to_scalar (n d : ℕ) (dt omega b : ℝ)
    (W : Fin n → Fin n → ℝ) (x : ℕ → Fin n → ℝ)
    (hb : 0 ≤ b) (hW : Uniform n W b) (i : Fin n) :
    matrixHead n d dt omega W x i = EngineStepRef.phaseHead n d dt omega b x i
```
- **Says:** for a uniform zero-diagonal `W` with non-negative off-diagonal weight `b`, the matrix phase head equals
  the scalar reference head — the reduction the file exists to justify.
- **Does NOT say:** nothing for non-uniform `W` (that is §6), and `Uniform` is an assumption on the supplied matrix,
  not a property the engine's adaptive weights satisfy.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 2. `matrix_circle_bridge` — line 94
```lean
theorem matrix_circle_bridge (n d k : ℕ) (dt omega : ℝ)
    (W : Fin n → Fin n → ℝ) (s : State n) (hd : 0 < d) (_hk : k ≤ d)
    (hc : Consistent n s) (i : Fin n) :
    ((engineStep n d dt omega W s).history k i : Real.Angle) =
      (matrixStep n d dt omega W (refInput n s) k i : Real.Angle)
```
- **Says:** under `Consistent` (current phase and newest history agree on the circle), the engine-shaped step's
  queue coordinates agree with the reference step's, as angles, for `k ≤ d`.
- **Does NOT say:** nothing without `Consistent` (§7 refutes that), nothing about the real-valued (unwrapped)
  coordinates, and the engine's own validator does not check `Consistent`.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 3. `matrix_head_direction` — line 113
```lean
theorem matrix_head_direction (n d : ℕ) (dt omega Omega theta : ℝ)
    (W : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => matrixHead n d dt omega W
      (EngineStepRef.orbitPath n dt Omega theta v t) i)
      (v 0 i + dt */ ∑ j : Fin n, W i j * (Real.cos ((d : ℝ) * dt * Omega) * (v d j - v 0 i))) 0
```
*(`*/` reproduces the printed line break; the source reads `dt *` then `∑ j`)*
- **Says:** along the orbit path, the directional derivative of the matrix head at `t = 0` carries the `cos(d·dt·Ω)`
  factor on the delayed differences.
- **Does NOT say:** nothing at other points of the orbit, and the dropped-cosine version is false (§14).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 4. `probeW_mean` — line 143
```lean
theorem probeW_mean : (∑ i : Fin 3, ∑ j : Fin 3, probeW i j) / 6 = 2
```
- **Says:** the probe matrix has off-diagonal mean 2 — the value used for the scalar comparison in §6.
- **Does NOT say:** nothing about the matrix beyond this mean.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 5. `probeW_nonuniform` — line 148
```lean
theorem probeW_nonuniform : probeW 0 1 ≠ probeW 0 2
```
- **Says:** the probe matrix is genuinely non-uniform, so §6 is a real counterexample and not vacuous.
- **Does NOT say:** nothing beyond one unequal pair.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 6. `nonuniform_counterexample` — line 152
```lean
theorem nonuniform_counterexample :
    matrixHead 3 1 1 0 probeW probeX 0 ≠ EngineStepRef.phaseHead 3 1 1 0 2 probeX 0
```
- **Says:** replacing a non-uniform `W` by its mean scalar weight changes the head — the uniformity hypothesis in §1
  cannot be dropped.
- **Does NOT say:** it is one probe instance; nothing about how large the discrepancy can get.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 7. `inconsistent_counterexample` — line 161
```lean
theorem inconsistent_counterexample :
    ((engineStep 1 1 1 0 (fun _ _ => 0) inconsistent).history 1 0 : Real.Angle) ≠
      (EngineStepRef.phaseStep 1 1 1 0 0 (refInput 1 inconsistent) 1 0 : Real.Angle)
```
- **Says:** with a deliberately inconsistent state (`theta = 0`, `history = π`), the two steps disagree on the
  circle — `Consistent` cannot be dropped from §2.
- **Does NOT say:** nothing about how the engine's validator would treat such a state, and nothing about states that
  are *nearly* consistent.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 8. `probe_matrixHead_value` — line 195
```lean
theorem probe_matrixHead_value : matrixHead 3 1 1 0 probeW probeX 0 = 1
```
- **Says:** the probe head evaluates to 1, from the single delayed `π/2` term; the docstring records that reading the
  current slot gives 0 and a reversed sine gives −1.
- **Does NOT say:** it is a value probe used by a mutation harness, not a general statement.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 9. `probe_engineStep_shift` — line 199
```lean
theorem probe_engineStep_shift :
    (engineStep 1 1 1 0 (fun _ _ => 0) unequalHistory).history 1 0 = Real.pi
```
- **Says:** the step shifts the queue newest-first — new slot 1 is the old slot 0 (`π`), not the old slot 1 (`0`).
- **Does NOT say:** nothing beyond the one-step shift on a 1-node state.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 10. `probe_engineStep_head` — line 208
```lean
theorem probe_engineStep_head :
    (engineStep 1 1 1 0 (fun _ _ => 1) probeS).theta 0 = 1
```
- **Says:** a value probe on the wrapped head for a 1-node state.
- **Does NOT say:** nothing general; it pins one evaluation of the definition.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 11. `probe_refInput_values` — line 217
```lean
theorem probe_refInput_values :
    refInput 1 inconsistent 0 0 = 0 ∧ refInput 1 inconsistent 1 0 = Real.pi
```
- **Says:** `refInput` uses `theta` at slot 0 and stored history afterwards — the two values on the inconsistent
  probe.
- **Does NOT say:** nothing about `Consistent` states.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 12. `false_bridge_no_consistent` — line 222
```lean
theorem false_bridge_no_consistent :
    ¬ (∀ (n d k : ℕ) (dt omega : ℝ) (W : Fin n → Fin n → ℝ) (s : State n) (_hd : 0 < d)
      (_hk : k ≤ d) (_hc : True) (i : Fin n),
      ((engineStep n d dt omega W s).history k i : Real.Angle) =
        (matrixStep n d dt omega W (refInput n s) k i : Real.Angle))
```
- **Says:** the circle bridge fails if `Consistent` is weakened to `True` — the negation is proved, not asserted.
- **Does NOT say:** nothing about which inconsistent states fail, beyond the witness in §7.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 13. `false_scalar_no_uniform` — line 234
```lean
theorem false_scalar_no_uniform :
    ¬ (∀ (n d : ℕ) (dt omega b : ℝ) (W : Fin n → Fin n → ℝ) (x : ℕ → Fin n → ℝ)
      (_hb : 0 ≤ b) (_hW : True) (i : Fin n),
      matrixHead n d dt omega W x i = EngineStepRef.phaseHead n d dt omega b x i)
```
- **Says:** the scalar reduction fails with `Uniform` weakened to `True`.
- **Does NOT say:** nothing about which non-uniform matrices fail.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 14. `false_head_direction_no_cos` — line 243
```lean
theorem false_head_direction_no_cos :
    ¬ (∀ (n d : ℕ) (dt omega Omega theta : ℝ) (W : Fin n → Fin n → ℝ) (v : ℕ → Fin n → ℝ)
      (i : Fin n),
      HasDerivAt (fun t => matrixHead n d dt omega W
        (EngineStepRef.orbitPath n dt Omega theta v t) i)
        (v 0 i + dt * ∑ j : Fin n, W i j * (v d j - v 0 i)) 0)
```
- **Says:** the directional-derivative formula without the `cos(d·dt·Ω)` factor is false — the factor in §3 is
  necessary.
- **Does NOT say:** nothing about the size of the error, and nothing when `d·dt·Ω = 0`.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

---

## Summary of this file

| Declaration | Line | Ledger | Proposal |
|---|---|---|---|
| `matrix_to_scalar` | 47 | NONE | NOTE ONLY |
| `matrix_circle_bridge` | 94 | NONE | NOTE ONLY |
| `matrix_head_direction` | 113 | NONE | NOTE ONLY |
| `probeW_mean` | 143 | NONE | NOTE ONLY |
| `probeW_nonuniform` | 148 | NONE | NOTE ONLY |
| `nonuniform_counterexample` | 152 | NONE | NOTE ONLY |
| `inconsistent_counterexample` | 161 | NONE | NOTE ONLY |
| `probe_matrixHead_value` | 195 | NONE | NOTE ONLY |
| `probe_engineStep_shift` | 199 | NONE | NOTE ONLY |
| `probe_engineStep_head` | 208 | NONE | NOTE ONLY |
| `probe_refInput_values` | 217 | NONE | NOTE ONLY |
| `false_bridge_no_consistent` | 222 | NONE | NOTE ONLY |
| `false_scalar_no_uniform` | 234 | NONE | NOTE ONLY |
| `false_head_direction_no_cos` | 243 | NONE | NOTE ONLY |

Totals: SUPPORT 0 · CAVEAT ONLY 0 · NONE 14 · NOTE ONLY 14 · CANDIDATE NEW ROW 0.

**Why no new row here**, unlike `EngineWitness`: the file's own header calls it a research candidate, disclaims being
a formalization of Python, and flags an **unverified** deposit date with a missing note. Proposing a registry row for
it before that date question is settled would put an unresolved provenance item into the ledger. If the seats want a
row, the date issue should be closed first.
