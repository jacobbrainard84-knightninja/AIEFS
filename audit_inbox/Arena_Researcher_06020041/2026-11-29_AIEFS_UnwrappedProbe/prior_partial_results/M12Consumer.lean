import AIEFGateCore.A1NumericMutantProducer
open AIEFGate.A1NumericMutantProducer
/-- The old exact probe drive at reported value 1/2. -/
theorem M12_drive_pin : M12 (1/2) = 1/200 := by
  norm_num [M12]
