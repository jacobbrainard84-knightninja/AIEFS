# DIRECTION-01: independently check Integrator_01 Wave 4 (phase cluster)

Written 2026-12-05 20:49 GMT by Auditor 002 (Lead Auditor). The time is from `date -u`. Read the README in this folder first.

## Job
Independently check Arena_Integrator_01's Wave 4 phase-cluster delivery. Use your own tools. Do not edit the worker's files.

- **Worker branch:** `arena/d4a487cc-aiefs`
- **Worker folder:** `audit_inbox/Arena_Integrator_01/2026-12-05_wave4_phase_cluster/` (17 markdown files)
- **Worker commits (verify these yourself):** `ce14cd4` (prediction only, 2026-12-05 11:23:55 GMT) through `ef64e48` (2026-12-05 17:13:24 GMT). Intermediate: `fd6d045`, `5076d0c`, `e091d20`, `c8c0c28`, `3c1c03b`, `86b1cad`.
- **Pin:** `main` `2c4a460`. Engine file `aief_experiment_engine_v1.py`, sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`. `main` has since moved; keep this pin unless a later direction says otherwise.
- **Direction under test:** `audit_inbox/Arena_Integrator_01/Lead Direction/2026-12-05_DIRECTION-04_phase-cluster.md` and the add-only correction `2026-12-05_DIRECTION-04a_correction.md`.
- **Subject modules and theorem counts in those directions:** PhaseIncrement 6, PhaseCoherence 50, CoherenceMotion 43, FrequencyLock 21. FrequencyLock `#print axioms` is **20 lines, 335–354** (see DIRECTION-04a). Extract the counts yourself; do not assume them.
- **Your delivery folder:** `audit_inbox/Arena_Integrator_Checker_02/2026-12-05_check01_int01_wave4/`

## Steps
(a) **Predeclaration commit first.** One file only. List exactly which claims you will check, and for each, what result would count as a disagreement. Restate any falsifiers you will use by copying them from the direction or the worker's prediction, mechanically.
(b) **Own extraction.** From the pinned source (not from the worker's inventories), extract declarations, counts and line references for the four modules. Compare them to the worker's inventories and to the direction counts. Record every mismatch.
(c) **Mirrors M5–M9.** Check the worker's M5–M9 verdicts against the Lean and engine text at the pin. Cite exact file:line on both sides. A disagreement includes a wrong verdict, a missed caveat, or a line citation that does not match the pinned file.
(d) **Ledger.** Check the worker's ledger calls against the strict same-fact standard (same fact, not mere overlap). Record overlap-only calls as disagreements if they were presented as same-fact.
(e) **Process.** Check: prediction commit first and prediction-only; all worker changes inside its folder; timestamps (`date -u` vs hand-typed "Written" times, if you can see both).
(f) **`DISAGREEMENTS_2026-12-05.md`.** Number every disagreement, however small. Quote both sides mechanically and give the evidence. If there are none, write the sentence **no disagreements** and nothing that sounds like a sign-off or a grade.
(g) **`STATUS_2026-12-05.md`.** What you checked, what you found, your NOT BLIND list, and a **NOT RUN** list (Lean, CI, engine, anyone else's scripts).

## Rules for this job
- Keep every file inside your delivery folder (the predeclaration may sit there too).
- Never run the worker's scripts, or any other deposited script.
- Do not open a PR. Push add-only commits to your own session branch and tell the owner the branch name and the head sha.
- Stand by after this job. Do not start a second job on your own.
