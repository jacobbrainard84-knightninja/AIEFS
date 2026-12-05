# Part A — `EngineStepRef.lean` (20 top-level declarations, 0 private)

- **Subject:** `main` `f1ea145`, `lean/AIEFGateCore/AIEFGateCore/EngineStepRef.lean` (337 lines)
- **Extraction:** 20 top-level declarations, **0 private**; the file ends with 20 `#print axioms` lines, one per
  declaration, which is how the project records the axiom expectation (I did not run them: **NOT RUN**)
- **Ledger search:** all 13 fields of `claims.csv` @ `f1ea145` (80 rows), on each name and on `EngineStepRef`,
  `EngineStepRef.lean`, `orbitPath` (`evidence_files/parta_enginestepref_search.txt`)
- **Not run:** Lean, `lake`, the `#print axioms` checks, the engine.

**Headline: 20 of 20 NONE.** `EngineStepRef`, `EngineStepRef.lean` and `orbitPath` appear in no field of any row.
The file's own header: "Research candidate. An idealized fixed-weight phase step … Not a proof of correspondence
with the Python engine, and not about adaptive dynamics." Its definitions cite engine lines at a **different** main
sha (`d2a62b7f…`, lines 789–797, 830–839, 841–844) than the subject sha of this inventory.

---

## 1. `orbit_invariant` — line 52
```lean
theorem orbit_invariant (n d k : ℕ) (dt omega b Omega theta : ℝ)
    (hn : 1 ≤ n) (_hk : k ≤ d)
    (horbit : Omega = omega + ((n : ℝ) - 1) * clippedWeight b *
      Real.sin (-((d : ℝ) * dt * Omega)))
    (v : ℕ → Fin n → ℝ) (i : Fin n) :
    phaseStep n d dt omega b (orbitPath n dt Omega theta v 0) k i =
      orbitPath n dt Omega theta v 0 k i + dt * Omega
```
- **Says:** at `t = 0`, the prepared rotating history advances by exactly `+dt·Ω` per step — given the frequency
  equation `horbit`.
- **Does NOT say:** nothing about the adaptive engine (the weight is fixed), and `horbit` is an assumption, not
  something derived here.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 2. `neighbor_derivative` — line 78
```lean
theorem neighbor_derivative (n d : ℕ) (dt Omega theta : ℝ)
    (v : ℕ → Fin n → ℝ) (i j : Fin n) :
    HasDerivAt (fun t => Real.sin (orbitPath n dt Omega theta v t d j -
      orbitPath n dt Omega theta v t 0 i))
      (Real.cos ((d : ℝ) * dt * Omega) * (v d j - v 0 i)) 0
```
- **Says:** the sine of a delayed phase difference has derivative carrying the `cos(d·dt·Ω)` factor.
- **Does NOT say:** nothing at points other than `t = 0`, and the current-slot version is refuted (§20).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 3. `head_derivative_raw` — line 98
```lean
theorem head_derivative_raw (n d : ℕ) (dt omega b Omega theta : ℝ)
    (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => phaseHead n d dt omega b (orbitPath n dt Omega theta v t) i)
      (v 0 i + dt * ∑ j ∈ Finset.univ.erase i,
        clippedWeight b * (Real.cos ((d : ℝ) * dt * Omega) * (v d j - v 0 i))) 0
```
- **Says:** the derivative of the head, with the neighbour sum written explicitly.
- **Does NOT say:** nothing when `b < 0` (the clip is applied but no hypothesis is made) and nothing about the
  further reduction in §4.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 4. `head_derivative_block` — line 120
```lean
theorem head_derivative_block (n d : ℕ) (dt omega b Omega theta : ℝ)
    (hn : 1 ≤ n) (hb : 0 < b) (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => phaseHead n d dt omega b (orbitPath n dt Omega theta v t) i)
      ((1 - ((n : ℝ) - 1) * (dt * b * Real.cos ((d : ℝ) * dt * Omega))) * v 0 i +
        (dt * b * Real.cos ((d : ℝ) * dt * Omega)) *
          ((∑ j : Fin n, v d j) - v d i)) 0
```
- **Says:** with `b > 0` the derivative collapses to a block form in `v 0 i` and the neighbour sum — the shape a
  stability analysis would use.
- **Does NOT say:** nothing about eigenvalues or stability (the header says "not about adaptive dynamics"); `hb`
  makes the clip inactive and is what suppresses `clippedWeight` from the formula.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 5. `phase_step_head` — line 137
```lean
theorem phase_step_head (n d : ℕ) (dt omega b Omega theta : ℝ)
    (hn : 1 ≤ n) (hb : 0 < b) (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => phaseStep n d dt omega b (orbitPath n dt Omega theta v t) 0 i)
      ((1 - ((n : ℝ) - 1) * (dt * b * Real.cos ((d : ℝ) * dt * Omega))) * v 0 i +
        (dt * b * Real.cos ((d : ℝ) * dt * Omega)) *
          ((∑ j : Fin n, v d j) - v d i)) 0
```
- **Says:** the same block formula holds for slot 0 of the *step* (not just the head), i.e. the two agree at `t = 0`.
- **Does NOT say:** nothing for slots `k > 0` (that is §6), and nothing about the wrap.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 6. `history_derivative` — line 146
```lean
theorem history_derivative (n d k : ℕ) (dt omega b Omega theta : ℝ)
    (hk : 0 < k) (v : ℕ → Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun t => phaseStep n d dt omega b (orbitPath n dt Omega theta v t) k i)
      (v (k - 1) i) 0
```
- **Says:** for `k > 0` the step's derivative is just the old slot `k−1` — the queue shift.
- **Does NOT say:** nothing at `k = 0`, and the naive `v k i` is refuted (§19).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 7. `two_node_probe` — line 160
```lean
theorem two_node_probe :
    HasDerivAt (fun t => phaseHead 2 1 1 0 (1/2) (orbitPath 2 1 0 0 twoNodeDirection t) 0) (1/2) 0
```
- **Says:** a concrete two-node value probe on the head's derivative. **Does NOT say:** nothing general.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 8. `self_coupling_probe` — line 172
```lean
theorem self_coupling_probe :
    HasDerivAt (fun t => phaseHead 2 1 1 0 (1/2) (orbitPath 2 1 0 0 selfDelayDirection t) 0) 0 0
```
- **Says:** a probe where the derivative vanishes — the self-slot is excluded from the neighbour sum
  (`Finset.univ.erase i`).
- **Does NOT say:** nothing beyond the probe; it does not prove the sum always excludes the diagonal.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 9. `adjacent_history_probe` — line 183
```lean
theorem adjacent_history_probe :
    HasDerivAt (fun t => phaseStep 2 1 1 0 (1/2) (orbitPath 2 1 0 0 unequalHistoryDirection t) 1 0) 3 0 ∧
      unequalHistoryDirection 1 0 = 7
```
- **Says:** slot 1's derivative is the old slot 0 value — the queue shift, concretely.
- **Does NOT say:** nothing about slot 2 or about the head.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 10. `clipping_probe` — line 194
```lean
theorem clipping_probe :
    HasDerivAt (fun t => phaseHead 2 1 1 0 (-1) (orbitPath 2 1 0 0 twoNodeDirection t) 0) 0 0 ∧
    ((1 - ((2 : ℝ) - 1) * (-1)) * twoNodeDirection 0 0 +
      (-1) * ((∑ j : Fin 2, twoNodeDirection 1 j) - twoNodeDirection 1 0)) = -1
```
- **Says:** with a negative weight the head's derivative is 0 (the clip), while the block formula evaluated at
  `b = −1` gives `−1` — the two sides differ, which is why §4 needs `hb : 0 < b`.
- **Does NOT say:** it does not show *which* hypothesis fails in general; it pins one instance.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 11. `probe_clippedWeight_values` — line 211
```lean
theorem probe_clippedWeight_values : clippedWeight (-1) = 0 ∧ clippedWeight (1/2) = 1/2
```
- **Says:** the clip is `max 0 b`, at two values. **Does NOT say:** nothing beyond those values.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 12. `probe_phaseHead_value` — line 220
```lean
theorem probe_phaseHead_value : phaseHead 2 1 2 (1/4) (1/2) probeHist 0 = 3/2
```
- **Says:** one evaluation of the head. **Does NOT say:** nothing general.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 13. `probe_phaseHead_negative_weight` — line 227
```lean
theorem probe_phaseHead_negative_weight : phaseHead 2 1 2 (1/4) (-1) probeHist 0 = 1/2
```
- **Says:** the head with a negative weight — the clip makes the coupling vanish, leaving the drift term.
- **Does NOT say:** nothing beyond the probe.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 14. `probe_phaseStep_values` — line 237
```lean
theorem probe_phaseStep_values :
    phaseStep 2 1 1 5 1 probeLadder 0 0 = 5 ∧ phaseStep 2 1 1 5 1 probeLadder 1 0 = 0 ∧
      phaseStep 2 1 1 5 1 probeLadder 2 0 = Real.pi
```
- **Says:** three slot values of the step on a ladder history. **Does NOT say:** nothing general.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 15. `probe_orbitPath_value` — line 249
```lean
theorem probe_orbitPath_value : orbitPath 1 2 3 5 (fun k _ => (k : ℝ)) 7 2 0 = 7
```
- **Says:** one evaluation of the orbit path. **Does NOT say:** nothing general.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 16. `false_orbit_backward` — line 253
```lean
theorem false_orbit_backward :
    ¬ (∀ (n d k : ℕ) (dt omega b Omega theta : ℝ) (_hn : 1 ≤ n) (_hk : k ≤ d)
      (_horbit : Omega = omega + ((n : ℝ) - 1) * clippedWeight b *
        Real.sin (-((d : ℝ) * dt * Omega)))
      (v : ℕ → Fin n → ℝ) (i : Fin n),
      phaseStep n d dt omega b (orbitPath n dt Omega theta v 0) k i =
        orbitPath n dt Omega theta v 0 k i - dt * Omega)
```
- **Says:** the sign in §1 cannot be flipped. **Does NOT say:** nothing about other sign conventions in the engine.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 17. `false_orbit_no_frequency` — line 268
```lean
theorem false_orbit_no_frequency : ¬ (∀ (n d k : ℕ) (dt omega b Omega theta : ℝ) (_hn : 1 ≤ n) (_hk : k ≤ d)
      (_horbit : True) (v : ℕ → Fin n → ℝ) (i : Fin n),
      phaseStep n d dt omega b (orbitPath n dt Omega theta v 0) k i =
        orbitPath n dt Omega theta v 0 k i + dt * Omega)
```
- **Says:** the frequency equation `horbit` in §1 cannot be dropped. **Does NOT say:** nothing about how far `Ω` may
  deviate.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 18. `false_block_no_pos` — line 282
```lean
theorem false_block_no_pos : ¬ (∀ (n d : ℕ) (dt omega b Omega theta : ℝ) (_hn : 1 ≤ n) (_hb : True)
      (v : ℕ → Fin n → ℝ) (i : Fin n),
      HasDerivAt (fun t => phaseHead n d dt omega b (orbitPath n dt Omega theta v t) i)
        ((1 - ((n : ℝ) - 1) * (dt * b * Real.cos ((d : ℝ) * dt * Omega))) * v 0 i +
          (dt * b * Real.cos ((d : ℝ) * dt * Omega)) * ((∑ j : Fin n, v d j) - v d i)) 0)
```
- **Says:** `hb : 0 < b` cannot be dropped from the block form. **Does NOT say:** nothing about which `b ≤ 0` fail.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 19. `false_history_no_shift` — line 295
```lean
theorem false_history_no_shift : ¬ (∀ (n d k : ℕ) (dt omega b Omega theta : ℝ) (_hk : 0 < k)
      (v : ℕ → Fin n → ℝ) (i : Fin n),
      HasDerivAt (fun t => phaseStep n d dt omega b (orbitPath n dt Omega theta v t) k i) (v k i) 0)
```
- **Says:** the queue-shift derivative `v (k−1)` cannot replaced by `v k`. **Does NOT say:** nothing beyond slot
  ordering.
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

## 20. `false_neighbor_current_slot` — line 305
```lean
theorem false_neighbor_current_slot : ¬ (∀ (n d : ℕ) (dt Omega theta : ℝ) (v : ℕ → Fin n → ℝ) (i j : Fin n),
      HasDerivAt (fun t => Real.sin (orbitPath n dt Omega theta v t d j -
        orbitPath n dt Omega theta v t 0 i))
        (Real.cos ((d : ℝ) * dt * Omega) * (v 0 j - v 0 i)) 0)
```
- **Says:** the neighbour sine must read the delayed slot `d`, not slot 0. **Does NOT say:** nothing when `d = 0`
  (where the two coincide).
- **Ledger:** NONE. **Proposal:** NOTE ONLY.

---

## Summary of this file

SUPPORT 0 · CAVEAT ONLY 0 · NONE 20 · NOTE ONLY 20 · CANDIDATE NEW ROW 0.

No row proposed: the header disclaims correspondence with the Python engine, and its cited engine sha
(`d2a62b7f…`) is not the subject sha. A registry row would have to state that correspondence question, which this
file explicitly does not answer. If the seats want the derivative formulas recorded, the honest scope line is "for
the fixed-weight reference step, not the engine".
