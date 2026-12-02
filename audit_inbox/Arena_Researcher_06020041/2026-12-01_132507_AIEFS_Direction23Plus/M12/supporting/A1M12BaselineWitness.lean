import AIEFGateCore.A1ExactProbe
import AIEFGateCore.A1M06Fixture
set_option autoImplicit false
namespace AIEFGate.A1M12BaselineWitness
open AIEFGate.A1ComposedStep
noncomputable section
theorem same_cfg : AIEFGate.A1M06Fixture.cfg = AIEFGate.A1ExactProbe.cfg := by rfl
theorem same_state : AIEFGate.A1M06Fixture.state = AIEFGate.A1ExactProbe.state := by rfl
theorem baseline_edge : (engineStep AIEFGate.A1M06Fixture.cfg AIEFGate.A1M06Fixture.state).weights 0 1 = 20001/80000 := by
  rw [same_cfg, same_state]
  have h := congrFun (congrFun AIEFGate.A1ExactProbe.probe_weights 0) 1
  simpa [Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail] using h
#print axioms baseline_edge
end
end AIEFGate.A1M12BaselineWitness
