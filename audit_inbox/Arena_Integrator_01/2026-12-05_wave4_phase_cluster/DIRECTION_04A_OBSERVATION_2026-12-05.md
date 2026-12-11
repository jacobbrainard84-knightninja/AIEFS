# DIRECTION-04a correction: source observation

Written 2026-12-05T17:13:13Z GMT (`date -u`). DIRECTION-04a (`audit-inbox` `a19a1c6`) corrects DIRECTION-04: at `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`, FrequencyLock contains **20**, not five, trailing `#print axioms` lines. The Lead attributes the earlier count to truncating grep output. The prediction was already committed as `ce14cd4` and has not been rewritten. This observation was already noted in `STATUS_2026-12-05.md` and the cross-review; this addendum records the correction and the complete list.

The line numbers and names below come from `wave4_extraction_2c4a460.json` and were checked against the pinned source. The namespace prefix for each name is `AIEFGate.FrequencyLock.`.

| Line | Declaration |
|---:|---|
| 335 | `AIEFGate.FrequencyLock.input_step_of_common_increment` |
| 336 | `AIEFGate.FrequencyLock.coherenceInput_constant_of_periodicPairRate` |
| 337 | `AIEFGate.FrequencyLock.coherenceInput_constant_of_pairLock` |
| 338 | `AIEFGate.FrequencyLock.coherenceTrace_error_of_pairLock` |
| 339 | `AIEFGate.FrequencyLock.coherenceTrace_norm_of_pairLock` |
| 340 | `AIEFGate.FrequencyLock.reported_of_pairLock` |
| 341 | `AIEFGate.FrequencyLock.pairLock_nonzero_rate` |
| 342 | `AIEFGate.FrequencyLock.probe_unitRate_nonzero` |
| 343 | `AIEFGate.FrequencyLock.common_rate_input_not_constant` |
| 344 | `AIEFGate.FrequencyLock.periodic_rate_input_constant` |
| 345 | `AIEFGate.FrequencyLock.probe_altU_not_constant` |
| 346 | `AIEFGate.FrequencyLock.probe_altU_period_two` |
| 347 | `AIEFGate.FrequencyLock.probe_unitRate_constant` |
| 348 | `AIEFGate.FrequencyLock.probe_altU_values` |
| 349 | `AIEFGate.FrequencyLock.probe_pairLock_one_step` |
| 350 | `AIEFGate.FrequencyLock.pairLock_factor_two_refuted` |
| 351 | `AIEFGate.FrequencyLock.pairLock_norm_factor_two_refuted` |
| 352 | `AIEFGate.FrequencyLock.half_lock_refuted` |
| 353 | `AIEFGate.FrequencyLock.delay_start_refuted` |
| 354 | `AIEFGate.FrequencyLock.nonperiodic_rate_refuted` |

These are source commands, **not a finding** about their output or axioms. Lean build and axiom checks: **NOT RUN**. No other task changes.
