import AIEFGateCore.A1ProbeCoherence
import AIEFGateCore.A1M06Fixture
set_option autoImplicit false
namespace AIEFGate.A1M08BaselineWitness
open AIEFGate.A1ComposedStep AIEFGate.A1ProbeCoherence
noncomputable section
theorem same_cfg : AIEFGate.A1M06Fixture.cfg = AIEFGate.A1ExactProbe.cfg := by rfl
theorem same_state : AIEFGate.A1M06Fixture.state = AIEFGate.A1ExactProbe.state := by rfl
theorem baseline_coherence : (engineStep AIEFGate.A1M06Fixture.cfg AIEFGate.A1M06Fixture.state).coherence 0 1 = (1/2 : ℂ) := by
  rw [same_cfg, same_state]
  have h := congrFun (congrFun probe_coherence_values 0) 1
  simpa [expectedCoherence, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h
#print axioms baseline_coherence
end
end AIEFGate.A1M08BaselineWitness
