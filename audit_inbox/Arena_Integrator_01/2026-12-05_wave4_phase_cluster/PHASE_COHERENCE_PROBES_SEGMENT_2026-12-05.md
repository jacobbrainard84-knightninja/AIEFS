# Wave 4 segment: PhaseCoherence helpers and probes

Written 2026-12-05T11:45:26Z GMT (`date -u`). Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. Predictions **NOT BLIND**. This add-only segment supersedes the remaining 31 UNREVIEWED explanations in `PhaseCoherence_2026-12-05.md`; private declarations are explicitly labelled. The earlier deposit is unchanged.

All entries: ledger **NONE by file-level rule**, proposal **NOTE ONLY**, searched across all 13 fields of all 80 rows in `registry/claims.csv` at `2c4a460` for exact full path, basename, qualified module and theorem name with token boundaries. This search is not an exhaustive semantic prose search; prose adjudication remains open. JSON supplies lines and verbatim signatures; section variables are not Lean-elaborated. Red-team statements are source reasoning and selected examples, not mutation runs.

## `reference_zero` — line 287 @ `2c4a460` — private

```lean
private theorem reference_zero (d : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi 0 i j = -1
```

**Says:** For the uniform two-node probe, the initial input phasor is minus one for every pair and delay.
**Does NOT say / red-team:** This private helper does not prove Python wiring; because its phases and frequencies are node-uniform, swapping the row and column in that probe can leave the value unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `reference_step` — line 291 @ `2c4a460` — private

```lean
private theorem reference_step (d n : ℕ) (i j : Fin 2) :
    inputPhasor d probeX probeU probeOmega Real.pi (n + 1) i j =
      inputPhasor d probeX probeU probeOmega Real.pi n i j *
        (if n < d then Complex.I else 1)
```

**Says:** In the uniform probe, each input-phasor step multiplies by i before the delay and by one thereafter.
**Does NOT say / red-team:** This private helper does not establish absolute engine input values or Python update order; swapping the nodes in this uniform probe can leave the statement true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `reference_values` — line 302 @ `2c4a460` — private

```lean
private theorem reference_values (i j : Fin 2) :
    inputPhasor 2 probeX probeU probeOmega Real.pi 0 i j = -1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 1 i j = -Complex.I ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 2 i j = 1 ∧
    inputPhasor 2 probeX probeU probeOmega Real.pi 3 i j = 1
```

**Says:** The delay-two uniform probe has the four listed input values at times zero through three.
**Does NOT say / red-team:** This private helper does not establish an arbitrary trajectory; its uniform node data can leave the stated values unchanged after an index swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_coherence_values` — line 326 @ `2c4a460`

```lean
theorem probe_coherence_values (i j : Fin 2) :
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 i j = 0 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2 i j = -Complex.I/2 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 3 i j = 1/2-Complex.I/4 ∧
    coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 4 i j = 3/4-Complex.I/8
```

**Says:** For the specified uniform start and alpha one-half, the coherence trace has the four listed complex values.
**Does NOT say / red-team:** This fixed probe does not establish closed-loop engine agreement; uniform node inputs can make a row/column swap invisible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_input_offset_value` — line 337 @ `2c4a460`

```lean
theorem probe_input_offset_value :
    coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1 = -1
```

**Says:** The stated uniform input probe equals minus one at time zero.
**Does NOT say / red-team:** This pins the chosen nonzero offset in this example but does not establish all phase wiring; swapping the uniform node indices can leave this value unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_coherence_input_asym_omega` — line 344 @ `2c4a460`

```lean
theorem probe_coherence_input_asym_omega :
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 0 1 = -Complex.I ∧
    coherenceInput 1 (fun _ : Fin 2 => (0 : ℝ)) (fun _ _ => (0 : ℝ))
      (fun i : Fin 2 => if i = 0 then (1 : ℝ) else 0) Real.pi 0 1 0 = -Complex.I
```

**Says:** Both directed off-diagonal inputs in the stated unequal-frequency, zero-phase probe equal minus i.
**Does NOT say / red-team:** The example does not distinguish swapping its two directed outputs, which have equal values; its nonzero offset example is not a general trajectory proof.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_late_start` — line 352 @ `2c4a460`

```lean
theorem probe_late_start : lateSource 2 probeU 1 (0 : Fin 2) = 0
```

**Says:** For delay two, the selected delayed-source increment is zero at time one.
**Does NOT say / red-team:** This probes one startup value, not the current/column phase wiring; changing the frequency offset elsewhere leaves the assertion unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_reported_second` — line 355 @ `2c4a460`

```lean
theorem probe_reported_second :
    reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2) 1 =
      1/2
```

**Says:** The specified uniform probe has reported coherence one-half at time two.
**Does NOT say / red-team:** This one reported value does not verify the input wiring; swapping uniform node indices can leave it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_drive_second` — line 361 @ `2c4a460`

```lean
theorem probe_drive_second :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) (0 : Fin 2)
      1 = 1/2
```

**Says:** The stated eta-two, mu-one uniform probe has source drive one-half at time two.
**Does NOT say / red-team:** This value does not establish the engine drive on other states; uniform node inputs can make a row/column swap invisible.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_three_value` — line 370 @ `2c4a460`

```lean
theorem inputPhasor_delay_three_value :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 = Complex.I
```

**Says:** The indicated uniform probe with delay three has input value i at time three.
**Does NOT say / red-team:** This equality is about that selected delay and state, not a proof the engine selects it; swapping the uniform node indices can preserve it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_one_value` — line 383 @ `2c4a460`

```lean
theorem inputPhasor_delay_one_value :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 = -Complex.I
```

**Says:** The indicated uniform probe with delay one has input value minus i at time two.
**Does NOT say / red-team:** This equality does not verify the engine delay configuration; swapping the uniform probe nodes can preserve it.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_zero_value` — line 393 @ `2c4a460`

```lean
theorem inputPhasor_delay_zero_value :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 = -1
```

**Says:** The indicated uniform probe with zero delay has input value minus one at time one.
**Does NOT say / red-team:** This equality does not by itself establish the correct delay on engine runs; node-index swaps can preserve this uniform example.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_no_offset_value` — line 398 @ `2c4a460`

```lean
theorem inputPhasor_no_offset_value :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 = 1
```

**Says:** The indicated uniform probe with tau set to zero has initial input value one.
**Does NOT say / red-team:** This is a value at a different parameter, not evidence that the engine offset is zero; the uniform example cannot distinguish swapping its nodes.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `early_start_nonzero` — line 402 @ `2c4a460`

```lean
theorem early_start_nonzero : probeU 0 (0 : Fin 2) ≠ 0
```

**Says:** The specified uniform probe has a nonzero initial increment.
**Does NOT say / red-team:** This checks one probe input, not the phase-input wiring or the engine coupling; offset or history-slot changes elsewhere leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_main_preM` — line 416 @ `2c4a460`

```lean
theorem probe_main_preM :
    AIEFGate.MatrixForm.preM probeParams
      (sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2))
      (fun _ _ => 0) (0 : Fin 2) 1 = Real.pi / 4
```

**Says:** The specified parameter and coherence probe gives a pre-proposal value of pi over four.
**Does NOT say / red-team:** This one exact-real calculation does not show a full engine step matches; its uniform node data can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_three_differs` — line 423 @ `2c4a460`

```lean
theorem inputPhasor_delay_three_differs :
    inputPhasor 3 probeX probeU probeOmega Real.pi 3 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 3 0 1
```

**Says:** For the specified input, the delay-three phasor differs from the delay-two coherence input.
**Does NOT say / red-team:** This compares two values in the original definitions; it is not itself evidence that a mutated definition was elaborated or rejected, and uniform node swapping can leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_one_differs` — line 431 @ `2c4a460`

```lean
theorem inputPhasor_delay_one_differs :
    inputPhasor 1 probeX probeU probeOmega Real.pi 2 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 2 0 1
```

**Says:** For the specified input, the delay-one phasor differs from the delay-two coherence input.
**Does NOT say / red-team:** This is a comparison of parameter choices, not a run of a wrong-slot mutation; the uniform node data can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_delay_zero_differs` — line 439 @ `2c4a460`

```lean
theorem inputPhasor_delay_zero_differs :
    inputPhasor 0 probeX probeU probeOmega Real.pi 1 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 1 0 1
```

**Says:** For the specified input, the delay-zero phasor differs from the delay-two coherence input.
**Does NOT say / red-team:** This compares original-definition values rather than proving a changed implementation fails; swapping the uniform nodes can leave the comparison unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `inputPhasor_no_offset_differs` — line 447 @ `2c4a460`

```lean
theorem inputPhasor_no_offset_differs :
    inputPhasor 2 probeX probeU probeOmega 0 0 (0 : Fin 2) 1 ≠
      coherenceInput 2 probeX probeU probeOmega Real.pi 0 0 1
```

**Says:** For the specified probe, the zero-tau phasor differs from the coherence input at tau pi.
**Does NOT say / red-team:** It compares different original inputs rather than executing an offset-removal mutation; its uniform nodes can hide a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `constant_input_differs` — line 453 @ `2c4a460`

```lean
theorem constant_input_differs :
    (1 / 2 : ℂ) * probeC0 0 1 + ((1 - 1/2 : ℝ) : ℂ) * Complex.exp 0 ≠
      coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 1 0 1
```

**Says:** For the stated half-alpha probe, the expression using constant input one differs from the actual model coherence at the first step.
**Does NOT say / red-team:** This isolated numerical inequality does not prove Python execution order or all possible input wiring; uniform nodes do not distinguish a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `drive_without_eta_differs` — line 459 @ `2c4a460`

```lean
theorem drive_without_eta_differs :
    (1 : ℝ) * reported (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2)
        (0 : Fin 2) 1 - 1 ≠
      sourceDrive 2 1 (coherenceTrace (1/2) probeC0 2 probeX probeU probeOmega Real.pi 2) 0 1
```

**Says:** In the specified second-step probe, the displayed drive expression with coefficient one differs from the source drive with eta two.
**Does NOT say / red-team:** This tests one coefficient omission, not every phase-input mutation; the uniform probe can leave a row/column swap undetected.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `asym_input_zero` — line 475 @ `2c4a460` — private

```lean
private theorem asym_input_zero (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 0 i j = 1
```

**Says:** The initial input phasor is one for every pair in the stated asymmetric-increment probe.
**Does NOT say / red-team:** This private initial-time helper does not test later direction-dependent wiring; its zero phases and zero offset mean an index swap can preserve this value.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `asym_input_one` — line 479 @ `2c4a460` — private

```lean
private theorem asym_input_one (i j : Fin 2) :
    inputPhasor 1 probeX probeU2 probeOmega0 0 1 i j = if i = 0 then Complex.I else 1
```

**Says:** At time one, the stated asymmetric-increment input equals i for row zero and one for the other row.
**Does NOT say / red-team:** This private helper is a value for one fixed time and delay, not a proof of arbitrary engine evolution; the given row asymmetry can expose a row/column swap.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_coherence_values` — line 484 @ `2c4a460`

```lean
theorem probe_asym_coherence_values (j : Fin 2) :
    (∀ i, coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 1/2) ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 j = 1/4 + Complex.I/2 ∧
    coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 j = 3/4
```

**Says:** The asymmetric zero-start probe has the stated first- and second-step directed coherence values.
**Does NOT say / red-team:** These are selected exact-real values, not a proof of the closed-loop engine; the differing row values can expose some row/column swaps but do not test all wrong-history variants.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_directed_magnitudes` — line 494 @ `2c4a460`

```lean
theorem probe_asym_directed_magnitudes :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ = Real.sqrt 5 / 4 ∧
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖ = 3 / 4
```

**Says:** The two directed coherence magnitudes in the specified asymmetric probe equal square-root-five over four and three-quarters.
**Does NOT say / red-team:** This is a specific example, not a general dynamical result; a mutation that swaps the directed values would generally contradict their ordered unequal values.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_directed_ne` — line 510 @ `2c4a460`

```lean
theorem probe_asym_directed_ne :
    ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 0 1‖ ≠
      ‖coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2 1 0‖
```

**Says:** The two directed coherence magnitudes in the specified asymmetric probe are unequal.
**Does NOT say / red-team:** Inequality alone does not identify which direction has which value: exchanging the two directed magnitudes can preserve the inequality.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_reported` — line 525 @ `2c4a460`

```lean
theorem probe_asym_reported :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 1 =
      (3 + Real.sqrt 5) / 8
```

**Says:** The specified off-diagonal reported value is the average represented by `(3 + sqrt 5) / 8`.
**Does NOT say / red-team:** The symmetric average does not identify which directed magnitude came from which orientation; swapping the two can leave this value unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_reported_swapped` — line 532 @ `2c4a460`

```lean
theorem probe_asym_reported_swapped :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (1 : Fin 2) 0 =
      (3 + Real.sqrt 5) / 8
```

**Says:** For the swapped pair, the same specified reported value is obtained.
**Does NOT say / red-team:** This symmetric reported value does not by itself establish the orientation of the directed input; exchanging directed magnitudes can leave it unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_drive` — line 539 @ `2c4a460`

```lean
theorem probe_asym_drive :
    sourceDrive 2 1 (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2)
      1 = 3 * ((3 + Real.sqrt 5) / 8) - 1
```

**Says:** The stated eta-two, mu-one asymmetric probe has the displayed affine source-drive value.
**Does NOT say / red-team:** This value does not establish the whole engine trajectory; exchanging the two directed magnitudes leaves their reported average and this drive unchanged.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_asym_reported_diag` — line 546 @ `2c4a460`

```lean
theorem probe_asym_reported_diag :
    reported (coherenceTrace (1/2) probeC00 1 probeX probeU2 probeOmega0 0 2) (0 : Fin 2) 0 =
      0
```

**Says:** The reported coherence at the specified diagonal is zero.
**Does NOT say / red-team:** The reporting definition forces this value for any accumulator, so swapped indices, a wrong slot or dropped offset upstream can all leave it true.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## `probe_alpha_quarter` — line 554 @ `2c4a460`

```lean
theorem probe_alpha_quarter (i j : Fin 2) :
    coherenceTrace (1/4) probeC00 1 probeX probeU2 probeOmega0 0 1 i j = 3/4
```

**Says:** The specified zero-start alpha-one-quarter probe has first-step coherence three-quarters at each pair.
**Does NOT say / red-team:** This tests the EMA coefficient on this input, not full phase wiring; zero initial phase and offset can hide a row/column swap, while swapping alpha with one minus alpha changes the value.
**Ledger:** NONE by file-level search (scope above, `2c4a460`). **Proposal:** NOTE ONLY.

## Updated remaining work

At `2c4a460`, all 50 PhaseCoherence theorem explanations are now in the two add-only segments. All 43 CoherenceMotion theorem explanations remain UNREVIEWED; FrequencyLock’s 21 existing explanations still need individual mutation-survival checks. Prose-level ledger adjudication remains UNREVIEWED. The original status and module files are unchanged; this section supersedes their completion counts. Engine execution, Lean builds, axiom checks, tests, and mutation harness: **NOT RUN**.
