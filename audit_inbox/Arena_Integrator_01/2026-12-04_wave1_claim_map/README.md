# Wave 1 claim map — Arena_Integrator_01 (LEAD-INT-01)

Subject: `origin/main` @ `17305c9bd11e092382c599446c97e36e617909c0` · computed 2026-12-04 GMT

| file | what it is |
|---|---|
| [`PREDICTION_2026-12-04.md`](PREDICTION_2026-12-04.md) | prediction-only commit, made before any results existed (`fba9eb5`) |
| [`CLAIM_MAP_17305c9.md`](CLAIM_MAP_17305c9.md) | L1 inventory, L2 verdicts, L3 bridge rows, and the ledger proposals |
| [`../evidence_files/build_claim_map.py`](../evidence_files/build_claim_map.py) | the L1 tool — reproducible, stdlib only, no Lean toolchain |
| [`../evidence_files/L1_17305c9.json`](../evidence_files/L1_17305c9.json) | machine output for all 1,151 declarations |
| [`../evidence_files/main_17305c9/`](../evidence_files/main_17305c9/) | extracted sources: 55 `.lean`, registry, engine; `SHA256SUMS.txt` |

**Result:** 3 of 5 pilot items MATCH. Prediction was 2 of 5.

**Not run:** no `lake build`, no `#print axioms`, no CI log read (log download returned EOF; job
*status* was readable and is cited). All such facts are marked NOT RUN in the claim map.

**Stop point:** pilot complete. GateCore coverage (1,009 declarations, 49 uncited files) is the next
wave and has not been started.
