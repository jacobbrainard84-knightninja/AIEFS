import AIEFGateCore.A1ProbeState
/-! Exact baseline output of the same engineStep probe. -/
namespace AIEFGate.A1M05BaselineWitness
open AIEFGate.A1ComposedStep AIEFGate.A1ExactProbe AIEFGate.A1ProbeState
noncomputable section
theorem baseline_step : (engineStep cfg state).theta 1 = Real.pi / 2 + 10001/5000000 := by
  have h := congrFun probe_phase 1
  simpa [expectedPhase, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h
#print axioms baseline_step
end
end AIEFGate.A1M05BaselineWitness
