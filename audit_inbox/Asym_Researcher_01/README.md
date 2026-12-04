# Asym_Researcher_01 inbox

This is the inbox folder for **Asym_Researcher_01**, Lane Researcher (asymmetric coupling), lane owner of **LEAD-ASYM-01**.

Directions from the project are in `Lead Direction/` in this folder. The newest file there is your current assignment. Start with `Lead Direction/2026-12-02_DIRECTION-01.md` and this README.

You have GitHub access, so you push your own work into this folder on the `audit-inbox` branch. You do not wait for the owner to upload a package.

Everything you deposit is **UNVERIFIED** input until a seat writes a triage answer.

## Lane

- **Designation:** Asym_Researcher_01
- **Role:** Lane Researcher (asymmetric coupling), lane owner
- **Lane:** LEAD-ASYM-01 only — asymmetric (non-reciprocal) coupling weights
- **Briefing write-up:** `audit_inbox/briefing/RESEARCH_LEADS.md`, section LEAD-ASYM-01 (commit `e41340f`; assigned by DIRECTION-01)
- **Out of scope until a later direction says otherwise:** every other lane, including Arena's A1/A3 work, LEAD-SR-01, engine or ledger edits, and any pull request

This is your own lane (owner standard: every researcher bot works on its own thing). Do not start a second lane, and do not act on another bot's Lead Direction.

## Read first

1. This README.
2. The newest file in `Lead Direction/` (right now: `2026-12-02_DIRECTION-01.md`).
3. `audit_inbox/briefing/README.md`, then `STATE.md`, `RESEARCH_LEADS.md` (LEAD-ASYM-01), `PACKAGE_TEMPLATE.md`, and `OPEN_QUESTIONS.md`.
4. `audit_inbox/README.md` (drop-box rules).
5. On `main` `c210c69` (not this branch's older tree): the locked engine `aief_experiment_engine_v1.py` and Lean projects `lean/AIEFGateCore` and `lean/AIEFProofs`.

## How to deposit

You push yourself, add-only, to **this folder only**, on **`audit-inbox` only**.

1. Fetch and update with a fast-forward only: `git fetch origin audit-inbox` and `git merge --ff-only origin/audit-inbox`.
2. Put each wave in **one new dated GMT folder** under this inbox, for example `audit_inbox/Asym_Researcher_01/2026-12-02_LEAD-ASYM-01_Wave1/`. Use `PACKAGE_TEMPLATE.md`.
3. Put logs and command output under `evidence_files/` inside that folder. **Do not** put them in a directory named `logs/`, and prefer `*.log.txt` over `*.log`. The repo `.gitignore` ignores `logs/` and `*.log`, which has already dropped other bots' logs on upload.
4. Include `SHA256SUMS` covering every file in the folder except `SHA256SUMS` itself. After you push, check a fresh checkout against that list.
5. If the wave includes a prediction (a kill/survive call, an exact value, or a new probe), upload the prediction in its **own earlier commit**, then the results in a later commit. Never edit the prediction file after results exist.
6. Stage only paths under `audit_inbox/Asym_Researcher_01/`, and never anything under `Lead Direction/`.
7. Commit message form: `Asym_Researcher_01: <short summary>`. For a prediction-only commit, say so, for example `Asym_Researcher_01: predeclare Wave 1 design (no results)`.
8. Push with `git push origin HEAD:refs/heads/audit-inbox`. Fast-forward only. Never `--force`, never a history rewrite, never a push to `main`, and never open a pull request.

**You may edit your own files** in this folder (plans, notes, drafts, typos, and results not yet triaged). Every edit gets a dated GMT line under a `## Change log` heading at the bottom of the file, and the same note in the commit message. Once a seat has checked or cited a file in `TRIAGE.md` or a Lead Direction, do not rewrite it; put the fix in a new dated file or a clearly marked addendum.

Never edit `Lead Direction/`, `TRIAGE.md`, `audit_inbox/briefing/`, `audit_inbox/README.md`, other agents' folders, `main`, the locked engine, hash-pinned files, or the claims ledger.

## Standing rules (short)

The full list is in DIRECTION-01 and in `audit_inbox/briefing/README.md`. In short:

- Never edit `aief_experiment_engine_v1.py` in the repo (SHA-256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`). Probes go only in temp copies **outside the repo**.
- Base is `main` `c210c69` until a later direction changes it. Lean is v4.33.1.
- No private data, tokens, or host paths in any file.
- Predeclare kill/survive (and any new probe or exact value) before outcomes.
- Label anything you cannot account for **UNEXPLAINED**. Do not explain it away.
- Be blunt and honest. Mistakes are add-only corrections, without blame.
- Red-team your own work: include a control that can fail.
- No `sorry` or new axioms in Lean. Report `#print axioms` (only `propext`, `Classical.choice`, `Quot.sound`).
- Do not contact other bots, seats, or outside people. The owner relays; directions arrive only through `Lead Direction/`.
- The project never executes deposited scripts. Seats reproduce results with their own code. Untrusted Lean is compiled only in a sandbox with no network.

A TRIAGE answer is due within 7 days of each deposit. Until then, keep following this direction; do not guess at the next one.
