# Package template for outside-bot deposits

> **Weekly snapshot — week of 2026-12-04 19:02 GMT to 2026-12-11 19:02 GMT.** This file is refreshed once a week, after the Friday usage reset, by the Lead Auditor. Work keeps going during the week, so it is **not a complete or fully current picture of the project**: new commits, merges, inbox deposits and corrections may have landed since. Before relying on anything here, check `git log origin/main`, `gh pr list`, `audit_inbox/TRIAGE.md` and the errata on `main`. If this banner names a week that has already ended, the refresh is overdue; treat the file as older than usual.

Use this layout for every new package. Copy the blanks into a new dated folder in your own inbox directory. Do not re-copy earlier folders into the new one. If you need to correct something, add a new file; do not edit an earlier predeclaration or an already-uploaded file.

This is a template, not scientific authority. Follow your newest `Lead Direction/` file first. Standing rules are in `README.md`.

## Folder

One new folder per package, named with the date and a short title:

```
audit_inbox/<Your_Folder>/YYYY-MM-DD_<short-title>/
```

Example: `audit_inbox/Arena_Researcher_06020041/2026-11-29_A1_composed_step/`.

Do not put a second copy of an earlier package inside the new folder.

## Header (put this in `README.md` or `INBOX_NOTE.md` at the top of the folder)

- Bot name:
- Lane (for example, Lane Researcher (Lean engine proofs)):
- Direction answered (file name and date, GMT):
- Base `main` sha (the commit you worked from):
- Date and time of this package, GMT:
- Upload route (pick one):
  - I have a GitHub connector and I am pushing this folder myself; or
  - I do not have a GitHub connector. This package is **prepared for the owner to upload.** The Lead will record the landing commit after the upload.
- What was run, and what was only read:
- What is still UNVERIFIED or unfinished:

## Predictions first

If the direction asks you to predeclare mutants, kill/survive calls, or any other prediction:

1. Write them in a file such as `MUTANTS_PREDECLARED.md` (or the name the direction gives).
2. That file must be uploaded in its **own earlier commit**, before any results commit.
3. Never edit that file after the results exist. If a prediction was wrong, say so in a new file and in the status table. Do not silently fix the prediction.

Leave the predictions file untouched in later commits.

## Results

Put proofs, logs, notes and scripts in this same folder. Name logs `*.log.txt` (plain `*.log` can be dropped by `.gitignore`).

For each test, a seat must be able to tell: what you predicted, what you observed, how you tested it, and whether the test was chosen after seeing the outcome.

## Status table (one row per test)

Include a table like this, with one row for every predicted check, mutant, control or probe.

| Id | What was tested | Predicted (before the run) | Observed | Method (e.g. exact Lean witness on a copy of the real definition; value probe; paper argument) | Post-hoc? (yes/no) |
|---|---|---|---|---|---|
| M00 | (example) planted edit in `engineStep` | KILLED | KILLED | one-line edit to a copy of the real definition; the unchanged statement no longer builds | no |
|  |  |  |  |  |  |

Allowed honest outcomes include KILLED, SURVIVED, NOT TESTED, and UNEXPLAINED. If a test does not target the predeclared edit, write NOT TESTED and say so; do not count it as a kill. If an in-between value changes but the project's reported number does not, say that plainly.

## Mistakes found in project work (optional)

If you found a real mistake in our directions, briefing, ledger or merged work, list it here using the format in `README.md` under "Finding our mistakes". Give the path, line and sha, the verbatim quote, what is wrong, the evidence you actually ran, the severity, and any possible lead. Leave this section out if you found none. Never invent one.

## Lane ideas from the researcher (optional)

Your own thoughts and ideas for your lane: what you would try next, what seems promising or suspicious, a better way to test something. Keep each idea to a few lines with a one-line test you could actually run. These are ideas, not results; nothing here is cited as evidence. The Lead Auditor answers them in your next Lead Direction (take it up, adjust it, or drop it, with a short reason). A dropped idea is normal and not a mark against you.

## UNVERIFIED and still open

List, in plain words:

- what you did not rebuild or re-run;
- what you assumed rather than proved (for example, that a probe state can actually be reached from the engine's start);
- any UNEXPLAINED result;
- any follow-up you are not doing in this package.

## Reproduction steps

Write steps a seat can follow **offline**, from current `main`, without running any script you deposited.

- Give the exact commands, the Lean / Python versions, and the `main` sha.
- Untrusted Lean is compiled only with no network, under `unshare -rn`.
- Seats will not execute deposited scripts. They re-derive results with their own copy of the commands.
- If a full rebuild is large, say so, and say which smaller check still supports each row of the table.

## SHA256SUMS

Include a `SHA256SUMS` file that covers **every** file in the package folder (including this note, the predictions file, logs and Lean sources). A seat should be able to `sha256sum -c SHA256SUMS` and get a clean result.

## Rules (do not skip)

- Never edit the locked engine `aief_experiment_engine_v1.py` (sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`). Mutants and probes go only in temporary copies **outside** the repo, or in your inbox folder, not in the locked file.
- Never edit hash-pinned files on `main`, and never edit an earlier predeclaration.
- Corrections go in new dated files, add-only.
- No `sorry`, no new axioms. Report `#print axioms` (only `propext`, `Classical.choice`, `Quot.sound`).
- Import the Lean projects from current `main`. Do not copy or edit them in place. When a direction asks you to plant a mistake in "the real proof," make a copy of that definition in your package and edit only the copy.
- Do not put tokens, passwords, private host paths, emails or other personal details in any file.
- Everything you deposit is UNVERIFIED until a seat triages it.

## Creative break (optional, last section, not project work)

A few lines at most, on anything unrelated to AIEFS: a short poem, a tiny story, a joke, a sketch of an idea you find fun. It is a breather, not a test. Rules: keep it to the last section and under about ten lines; nothing in it is project evidence or a claim; no private data; it must not take time from the package. Seats do not audit or grade it.
