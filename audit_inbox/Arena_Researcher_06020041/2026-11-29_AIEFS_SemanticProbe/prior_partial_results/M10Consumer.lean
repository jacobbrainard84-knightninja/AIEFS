import AIEFGateCore.A1NumericMutantProducer
open AIEFGate.A1NumericMutantProducer
/-- Unchanged upper bound evaluated at arbitrary feedback 2. -/
theorem M10_drive_pin : M10 2 ≤ 1/25 := by
  norm_num [M10]
