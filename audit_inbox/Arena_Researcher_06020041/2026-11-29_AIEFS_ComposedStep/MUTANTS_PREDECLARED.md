# Mutation plan — committed before proof or test results

DIRECTION-19, base main `4325e45856ba4b54a60c267d0c994717d265c678`. These are predictions and targets, not results. Proposed theorem names are pins; if implementation changes a name, the final note must give the mapping. Every attempted mutant, including survivors, invalid mutations and surprises, must be reported. Never use `sorry` to make a mutant elaborate.

## Predicted KILLED

1. **M01 / A3 witness — gate form.** Replace `min (scale row_i) (scale row_j)` with row-i-only factor in the gate identity or independently checked exact output. Target `false_row_only_gate` or witness's exact entry pin. Expected: KILLED; directed factor destroys the min-endpoint result.
2. **M02 / A3 admissibility — row above cap.** Modify a selected admissible initial row to be greater than `pE.cap`; target `witness_feasible`. Expected: KILLED.
3. **M03 / A3 positive drive.** Replace the witness drive by zero and retain both gate-on assertions; target `witness_gate_on`. Expected: KILLED.
4. **M04 / A3 magnitude.** Tighten the exact stretch lower bound to a value larger than the verified witness ratio; target `witness_stretch`. Expected: KILLED. The chosen cutoff must be specified before actually running this mutant and justified independently.
5. **M05 / A1 ordering — old B.** Coupling reads the pre-gate B in place of post-gate B; target `post_gate_coupling_pin` and exact probe. Expected: KILLED.
6. **M06 / A1 ordering — wrong R.** Use B-updated/post-phase data in place of pre-update coherence input; target `coherence_before_phase_pin` and exact probe. Expected: KILLED.
7. **M07 / A1 wrapping.** Remove phase wrap but retain `[0,2π)` range claim; target `theta_range` or `false_unwrapped_range`. Expected: KILLED.
8. **M08 / A1 delay index.** Read newest history slot rather than oldest in coherence/phase input; target `oldest_delay_pin` and exact probe. Expected: KILLED.
9. **M09 / A1 offset.** Drop the pairwise frequency-delay offset from the coherence phasor; target `offset_pin` and an exact case if possible. Expected: KILLED.
10. **M10 / A1 drive bound.** Replace coherence-driven R by arbitrary feedback yet retain the bound `D≤1/25`; target `false_arbitrary_feedback_bound` or headline pin. Expected: KILLED.
11. **M11 / statement pin.** Change the claimed per-edge factor from min-endpoint to product or change the headline drive bound; a separately compiled statement-pin import test must fail. Expected: KILLED.
12. **M12 / A1 drive coefficient.** Replace `(η+μ)R−μ` by `ηR−μ`, leaving the derivative/range and exact-probe assertions unchanged; target `drive_formula_pin` and exact oracle. Expected: KILLED.

## Predicted SURVIVE — controls, not purported defects

13. **S01 / unused diagonal in phase coupling.** Change diagonal B entries only in the phase-head input for zero-diagonal admissible B (or use an equivalent erased-self sum). Target anti-drift / coupling theorem restricted to zero-diagonal matrices. Expected: SURVIVE, because self coupling is zero under the admissibility hypothesis.
14. **S02 / symmetric transpose.** Replace B by its transpose at the phase-coupling use site, while all affected theorems explicitly assume B symmetric. Target the symmetric-model coupling identity. Expected: SURVIVE because Bᵀ=B on that domain.

## Guardrails

D≤0 control is subject to the assumptions needed to ensure `1−γ·dt ≥ 0`; signed-ρ at `γ·dt>1` is excluded, not a counterexample. `rows≤cap` is only a necessary engine-state condition unless an image-of-step or trajectory proof is supplied. A1 exact-real, homogeneous-ω model does not prove Python/NumPy refinement, off-synchronous stability, adaptive Jacobian, κ, or Halanay rates. No modified locked engine may be run.
