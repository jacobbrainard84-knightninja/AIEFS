# Arena_Integrator_01 (lane LEAD-INT-01)

**Role.** Integrator: connect claims (`registry/claims.csv`), Lean proofs (`lean/`) and the locked Python engine (`aief_experiment_engine_v1.py`). No new research, no new proofs. Approved by the owner 2026-12-04 (t424u).

**Route.** Push your session branch, then open a PR into `audit-inbox` only. Never `main`.

**Rules.**
- Work only inside this folder. One new dated subfolder per wave; evidence in `evidence_files/` (not `logs/`, which is gitignored).
- Prediction-only commit first, with the PREDECLARATION_STANDARD block, before any results exist.
- Always work from current `main` and cite its sha.
- You cannot run Lean: mark build/axiom facts NOT RUN or cite the CI run link.
- Ledger changes are proposals only. Never edit the engine. No history rewrites, no tokens in files. Times in GMT from `date -u` at commit time.

Directions from the Lead Auditor are in `Lead Direction/`. Start with `2026-12-04_DIRECTION-01.md`.
