# Wave 4 definitions — source index

Subject `2c4a460`; lines taken from `wave4_extraction_2c4a460.json`. These descriptions are source-level and not a Lean build; definitions in probes are not assertions that the engine follows those probes.

## PhaseIncrement.lean @ `2c4a460`

- `phasor` — line 45: Maps a real angle to its complex unit-circle exponential.
- `wrapPhase` — line 47: Reduces a real angle by an integer multiple of two pi using floor division.
- `phaseTrace` — line 50: Starts at x0 and recursively adds the externally supplied increment then wraps.
- `inputPhasor` — line 54: Builds a complex phasor from current row phase, oldest delayed column phase, and the mean-frequency offset.
- `delayedIncrement` — line 60: Returns zero before the delay and the delayed external increment thereafter.

## PhaseCoherence.lean @ `2c4a460`

- `coherenceInput` — line 58: Names the phase-input phasor used by the coherence model.
- `lateSource` — line 63: Selects zero during startup and the delayed increment thereafter.
- `coherenceStep` — line 67: Computes a complex EMA update from an old accumulator and the current phase input.
- `coherenceTrace` — line 71: Recursively evolves the complex EMA from its supplied initial matrix.
- `reported` — line 77: Returns zero on the diagonal and the average of the two directed complex magnitudes elsewhere.
- `sourceDrive` — line 81: Forms the affine reported-coherence drive using eta and mu.
- `probeX` — line 282: Sets the initial phases to zero for a two-node probe.
- `probeU` — line 283: Sets each probe increment to pi over two.
- `probeOmega` — line 284: Sets each probe frequency to one.
- `probeC0` — line 285: Sets every initial complex probe accumulator entry to one.
- `probeParams` — line 407: Defines a specific GateCore parameter tuple for a probe.
- `probeU2` — line 471: Gives the first probe node increment pi over two and the second zero.
- `probeOmega0` — line 472: Sets both asymmetric-probe frequencies to zero.
- `probeC00` — line 473: Sets every initial asymmetric-probe accumulator entry to zero.

## CoherenceMotion.lean @ `2c4a460`

- `rTrace` — line 170: Applies reported to the complex coherence trace at the selected time and pair.
- `valueX` — line 262: Sets both value-probe initial phases to zero.
- `valueU` — line 263: Sets the value-probe phase increments to zero.
- `valueOmega` — line 264: Sets the value-probe frequencies to one.
- `valueC` — line 265: Constructs a constant complex accumulator matrix from a supplied value.
- `Rval` — line 305: Specialises the reported-coherence trace to a two-node value probe.
- `valueCA` — line 406: Constructs a matrix with one selected directed entry equal to one and the others zero.
- `RvalA` — line 409: Specialises the reported-coherence trace to the asymmetric probe matrix.
- `alphaE` — line 421: Defines the exact-real exponential coefficient using the specified dt and mean frequency.

## FrequencyLock.lean @ `2c4a460`

- `unitRate` — line 170: Defines the constant one increment for the two-node lock witness.
- `altU` — line 186: Defines an alternating pi and zero increment shared by the two probe nodes.
- `splitU` — line 288: Defines a two-node increment with pi on node zero and zero on the other node.
