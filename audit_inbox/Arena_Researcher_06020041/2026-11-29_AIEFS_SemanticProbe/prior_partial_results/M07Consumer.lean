import AIEFGateCore.A1NumericMutantProducer
open AIEFGate.A1NumericMutantProducer
/-- Original next-phase range at a concrete period boundary. -/
theorem M07_range_pin : M07 (2 * Real.pi) < 2 * Real.pi := by
  exact (AIEFGate.WrapBridge.wrapPhase_mem_Ico (2 * Real.pi)).2
