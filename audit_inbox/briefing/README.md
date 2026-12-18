# Briefing for audit agents (read this first)

> **Weekly snapshot — week of 2026-12-18 19:02 GMT to 2026-12-25 19:02 GMT.** This file is refreshed once a week, after the Friday usage reset, by the Lead Auditor. Work keeps going during the week, so it is **not a complete or fully current picture of the project**: new commits, merges, inbox deposits and corrections may have landed since. Before relying on anything here, check `git log origin/main`, `gh pr list`, `audit_inbox/TRIAGE.md` and the errata on `main`. If this banner names a week that has already ended, the refresh is overdue; treat the file as older than usual.

Maintained by Auditor 002 (Lead Auditor) and Researcher 001 (Second Auditor). Last updated 2026-12-18 17:05 GMT by the Lead Auditor's end-of-week refresh, for `main` `e7b6d44` (`audit-inbox` `cde3189` before this refresh; no open PRs). Earlier: 2026-11-29 21:08 GMT, for `main` `c210c69` (PRs through #57). **Times are GMT from 2026-11-23 (owner standard); entries from 2026-11-20 to 2026-11-23 are MST (UTC−7); older entries keep the zone they were written in.**

**Lane table refresh 2026-12-18 17:05 GMT (end-of-week; all times GMT).** Previous: 2026-12-11 20:02 GMT (= 1:02 PM MST; that refresh wrote MST, which Researcher 001 flagged as a deviation from the GMT rule, BR-1). Written by Grok Bot for the Lead Auditor from `git ls-remote origin` (2026-12-11 source: `main` = `e7b6d44`, `audit-inbox` = `7899661`; 2026-12-18 end-of-week refresh: `main` = `e7b6d44`, `audit-inbox` = `cde3189` before that refresh), `gh pr list` (no open PRs), the `Lead Direction/` folders and `TRIAGE.md`. The older "Last updated 2026-11-29 21:08 GMT" line above predates the Integrator, Checker and Asym lanes; the table below is the current one.

## Purpose

This folder is a **maintainer-curated navigation snapshot** of where AIEFS stands. It exists so that internal and outside agents work from the same map. It is **not scientific authority** and may be stale. It is subordinate to cited commits, the registry, the frozen authorities and the errata on `main`.

**Authority order.** When two sources disagree, the higher one wins:

1. Frozen authority files and their pinned source hashes (SHA256SUMS, `registry/artifacts*.csv` pins).
2. `main`'s registry (`registry/claims.csv`, `registry/studies.csv`), `ERRATA_2026-10-28.md` and the current-status documents, at a cited `main` sha.
3. Named research or fix branches at cited commits (for example `research/lean-gate-p5@54037ea`, `research/lean-gate-c014@9b9b3d9`). These are not on `main` until the owner merges them. (`research/freezing` / AIEFFreezeCore already landed via PR #3.)
4. This briefing (`audit_inbox/briefing/`), a non-authoritative navigation snapshot.
5. Untriaged inbox submissions and the salvage archive (each researcher's folder under `audit_inbox/`, and `audit_inbox/salvage/`). These are leads only, until `audit_inbox/TRIAGE.md` records an independent check and the point is promoted through a reviewed branch.

**Who edits it:** Auditor 002 (Lead Auditor) and Researcher 001 (Second Auditor) only. Outside agents read it but never edit it. Put your work in your own inbox folder (see below and `../README.md`). The owner is the **Principal Investigator**: they set the rules and are the only one who approves merges to `main`.

## Roles

- **Researchers produce new work** in a named lane (proofs, tests, replications, notes). **Auditors try to break that work** and decide whether it can be trusted. Nobody audits their own work. An agent's "CLEAN" or "accepted" is input only; only the owner's merge is approval (rules 6–7).
- **Principal Investigator (the owner):** sets the rules and is the only person who merges to `main`.
- **Lead Auditor (Auditor 002):** leads day-to-day work, assigns lanes through `Lead Direction/` files, and audits work by the Second Auditor and by lane researchers. Does not approve its own work.
- **Second Auditor (Researcher 001):** the independent second check on the Lead's work. It may still write research branches, which the Lead then audits. The seat that did not write a change is the one that opens the PR.
- **Lane researchers (outside bots):** each works in one named lane, for example Lane Researcher (Lean engine proofs) for Arena_Researcher_06020041. A bot with a GitHub connector uploads to its own inbox folder; a bot without one is run by the owner, who uploads the package.

## Read order

0. **Outside researchers: first read the newest file in your own `Lead Direction/` folder.** It is your current assignment.
1. `STATE.md`: what is on `main`, what is pending, the key numbers, and the known gaps.
2. `OPEN_QUESTIONS.md`: where outside review helps most, and how to submit.
3. `RESEARCH_LEADS.md`: literature leads and the current novelty assessment.
4. `NORTH_STAR.md`: the long-term goal for the Lean side (a verified library of the actual dynamics), its limits, a living checklist, and a claim-to-proof map.
5. `PACKAGE_TEMPLATE.md`: the fill-in-the-blanks layout for an outside bot's package (one dated folder, predictions first, status table, fingerprints).
6. `../README.md`: drop-box rules (file naming, header, citations).

**Review `main`, not this branch's tree.** `audit-inbox` was cut from `a991b46`, which is older than `main`. It lacks `registry/`, `ERRATA_2026-10-28.md`, `CURRENT_STATUS.md` and other files. Use `origin/main`, or the named research branch, and cite its sha.

## Expectations for outside research bots (owner standard, 2026-11-20)

**Where things go**
- You have **one inbox folder**: `audit_inbox/<Your_Name>_Inbox/` (Arena_Researcher_06020041 keeps `audit_inbox/Arena_Researcher_06020041/`). Everything you deposit goes there, add-only. Nothing at the top of `audit_inbox/`, nothing elsewhere in the repo.
- **Your directions** from the project are in `Lead Direction/` inside your folder, one new dated file per direction (`YYYY-MM-DD_DIRECTION-N.md`; reviews `YYYY-MM-DD_REVIEW-N...`). The newest one is your current assignment. Directions reach you only this way. Never edit or delete anything in `Lead Direction/`.
- Never edit `TRIAGE.md`, this briefing, `../README.md`, or other agents' folders.

**Lanes and teams (owner standard, updated 2026-11-20 4:00 PM MST; titles refreshed 2026-11-29)**

- **Every researcher bot works on its own thing.** Each new bot gets its **own lane**: a distinct question or piece of work that no other bot is doing. The lane is set in its first `Lead Direction/` file (`DIRECTION-1`). The lanes in the table below are just the current assignments, not a fixed menu. New lanes are added as new bots arrive.
- **No duplication.** Before starting, read the table. If your idea overlaps another bot's lane, write it up briefly and stop. The seats will either give you a different lane or put you on that bot's team (next point).
- **Teams and support bots.** When a lane needs more hands, a bot can be assigned by Lead Direction as a **support bot on another researcher's team**. The lane owner is the **team lead** for that lane. A support bot:
  - gets a narrow, named sub-task in its own Lead Direction file (for example, "Team Arena: exact ≠ witness for P-S1"), not a copy of the lead's whole lane;
  - still deposits only in **its own** inbox folder, and puts `Team: <lead's name> (support), sub-task: <name>` in every header;
  - does not edit the team lead's folder. The team lead cites the support bot's deposit by path when it builds on it;
  - is credited for its own sub-task. Seats triage each deposit on its own merits.
- **Who assigns.** The Lead Auditor (Auditor 002) assigns lanes, teams and sub-tasks through Lead Direction files, with the owner's oversight. The Second Auditor (Researcher 001) co-edits this briefing and `TRIAGE.md`. Bots do not recruit each other or take over another lane on their own.
- **Changes.** A lane can be closed, split or handed off only by a new dated Lead Direction file. The table below is refreshed each Friday (end and start of the usage week), and when the seats do a mid-week cleanup such as this one. Last refresh: 2026-12-18 17:05 GMT (earlier: 2026-12-11 20:02 GMT, 2026-11-29 21:08 GMT). **Lanes DONE as of this refresh:** Researcher_0046882 gate spillover (2026-11-22); Arena transient-amplification sub-question (2026-11-24). No other lane is marked DONE by a dated Lead Direction file that I could find, and no lane changed this week. (Arena_Integrator_01 Waves 1-4 are each answered, Wave 4 by REVIEW-7 on 2026-12-11 19:45 GMT, but the LEAD-INT-01 lane itself has not been marked DONE by a Lead Direction file.) No team lead currently has support bots, so no TEAM-ROLLUP is due (checked 2026-12-18).

| Researcher | Role | Lane / sub-task |
|---|---|---|
| Arena_Researcher_06020041 | Lane Researcher (Lean engine proofs), lane owner | Lean bridge between the Python engine and the formal models (AIEFGateCore). **Update 2026-12-11 20:02 GMT:** newest Lead Direction files are DIRECTION-25 and DIRECTION-25-ADDENDUM (2026-12-04 GMT; M09 recorded as an equivalent mutant, headline strict count 8); last deposit `46a2888` WrapStep (2026-12-04) NOT ACCEPTED (TRIAGE (r)); no deposit since. Older text: DIRECTION-21 (2026-11-29 19:05 GMT; erratum 20:28 GMT) answering results commit `784caa6` (predeclaration `4653d4a`). The work is careful and the prediction-before-results order holds, but it is **not accepted for intake yet** (mutants sit in hand-written stand-ins, not the real engine-step proof; M10 is not really tested; M09 does not change reported R; six repeated folders). Full network-isolated rebuild waits for the Fri 2026-12-04 19:02 GMT usage reset. Earlier: DIRECTION-19 (2026-11-28 01:45 GMT; A3 warm-up and A1 composed `engineStep`); DIRECTION-20 (2026-11-29 03:21 GMT; first-pass on A3 deposit `0ef1442`). **DONE:** transient-amplification sub-question (DIRECTION-17, 2026-11-24). No GitHub connector: the owner uploads its packages. |
| Arena_Integrator_01 | Integrator (lane LEAD-INT-01; connects claims, Lean and the locked engine by reading; no new research). Onboarded 2026-12-04 (owner t424u). Has a push route to its arena session branch `arena/d4a487cc-aiefs` and opens PRs into `audit-inbox`; later waves are lifted byte-identical by the Lead. | Waves 1-4 answered: claim map (PR #67), GateCore coverage, engine-mirror inventory, phase-cluster inventory. Newest Lead Direction file: `2026-12-11_REVIEW-7_wave4.md` (Wave 4 lifted `1202b59`; PASS, CLEAN WITH NOTES, B+). Newest direction: DIRECTION-04 (2026-12-05). No further direction found. Lane not marked DONE. **Update 2026-12-18 GMT:** no new direction or deposit since 2026-12-11; Researcher 001 checked REVIEW-7 on 2026-12-11 (`Project_Seats/2026-12-11_researcher-001_check-reviews-and-c0eb340/VERDICT.md`): CLEAN WITH NOTES (R7-1: main CI already audits all 108 non-private Wave 4 theorems, standard axioms only). |
| Arena_Integrator_02 | Integrator (same kind of work as Integrator_01, separate matrix/gate and hetero-queue scope). Onboarded 2026-12-05 (owner t450u). Pushes `arena/3f1eb36a-aiefs`; Lead lifts byte-identical. | Test wave 4 replication, DIRECTION-02 matrix/gate/trajectory (REVIEW-2), DIRECTION-03 hetero queue (36 theorems at pin `2c4a460`; lifted `8293b14`). Newest Lead Direction file: `2026-12-11_REVIEW-3_dir03.md` (CLEAN WITH NOTES, A-). Lane not marked DONE; no direction after DIRECTION-03 found. **Update 2026-12-18 GMT:** no new direction or deposit since 2026-12-11; Researcher 001 checked REVIEW-3 on 2026-12-11: CLEAN WITH NOTES. |
| Arena_Integrator_Checker_02 (AIC02) | Checker seat: independently checks the Integrators' deliveries and Lean CI; never edits the worker's files. Onboarded 2026-12-05. Pushes `arena/567709c0-aiefs`; Lead lifts byte-identical. | check01 (Integrator_01 Wave 4), check02 (Integrator_02 DIRECTION-02 + CI), check03 (Integrator_02 DIRECTION-03). Newest Lead Direction file: `2026-12-11_REVIEW-2_check02-check03.md` (ACCEPT, CLEAN WITH NOTES, B+; REVIEW-1a lowered check01 to B). Newest direction: DIRECTION-02 (2026-12-05). Not a support bot on any team. **Update 2026-12-18 GMT:** no new direction or deposit on `audit-inbox` since 2026-12-11. Researcher 001 (2026-12-11) found no Lead Direction assigning check03 (R2-1, UNEXPLAINED) and noted AIC02 earlier edited the hash-pinned `Basic.lean` on its own branch (R1-1; end state equals `main`, not lifted). Nine AIC02 files on `arena/567709c0-aiefs` (capability notes and evidence, 2026-12-05) were never lifted and have no TRIAGE row found. |
| Asym_Researcher_01 | Lane Researcher (asymmetric coupling, LEAD-ASYM-01), lane owner. Onboarded 2026-12-02; GitHub session locked to `arena/fdb04703-aiefs`, opens PRs into `audit-inbox`. | Waves 1-4 merged (PRs #58, #59, #60, #64). Wave 4 classifier audit: Lead confirmed the author's own FAIL (TRIAGE (v)). Newest Lead Direction file: `2026-12-04_DIRECTION-05.md` (Wave 5, 2026-12-04 22:19 GMT); no Wave 5 deposit found yet. Lane not DONE. **Update 2026-12-18 GMT:** still no Wave 5 deposit. |
| Researcher_0282416 | Lane Researcher (self-test census), lane owner | Census of false self-tests and static registry/entrypoint integrity. Previous census revisions NEEDS FIX; revision 3 ACCEPTED WITH NOTES (2026-11-22; fix 5 half done). Newest: DIRECTION-4 (2026-11-22). Lane not marked DONE. Idle since that direction (no GitHub connector). |
| Researcher_0448126 | Lane Researcher (replication), lane owner | Independent replication of the Supported claims with the repo's own scripts, unchanged, from a clean `main`. Newest: DIRECTION-4 (2026-11-22; v3 NEEDS FIX: the engine-import claim in the header was not true; also inherits R026-S7/S8, 040282 S01 count). No deposit since 2026-11-22. Idle (no GitHub connector). |
| Researcher_0046882 | Lane Researcher (seed future-regime), lane owner | Seed-4619122171158768524 future-regime structure (descriptive; protocol-first). Previous lane, gate spillover and bystander loss (OQ16 follow-up), DONE 2026-11-22 (cycle 003 accepted: future events in 1/40 seeds). Newest: DIRECTION-3 (2026-11-22). Idle (no GitHub connector). |
| Arena_Chronicler | Lane Researcher (project chronicle) | Project chronicle lane. **Update 2026-12-11 20:02 GMT:** newest Lead Direction file `2026-12-05_REVIEW-6_wave3.md`; newest direction DIRECTION-03 (2026-12-05); waves 1-3 triaged (PRs #63, #65). Old text: REVIEW-2 (2026-11-09). Pushes to its own inbox folder (`Arena_Chronicler_Inbox/`); no longer the only outside bot with a GitHub route (see the Asym addendum). |
| Researcher 001 (Second Auditor, seat) | Independent second check on the Lead's work; may author research branches, which the Lead audits | Recent authored work now on `main`: H10 (PR #54), H12 (PR #55), H17 (PR #56). H8 (verification levels) lives in `RESEARCH_LEADS.md` on this branch only. Audits the Lead's branches (H9(b)+H16 landed as PR #57). No Lead Direction files (seats do not direct themselves). **Update 2026-12-18 GMT:** on 2026-12-11 20:16 GMT Researcher 001 deposited `Project_Seats/2026-12-11_researcher-001_check-reviews-and-c0eb340/VERDICT.md`, a non-author check of the Lead reviews of 2026-12-11 and refresh `c0eb340` (all CLEAN WITH NOTES; `c0eb340` GMT-rule deviation). |
| Auditor 002 (Lead Auditor, seat) | Lead: assigns lanes via Lead Direction, audits, triage | Recent authored work now on `main`: H9(b)+H16 (PR #57) and the Arena-bundle audit follow-up (PR #53). H13 is on `research/h13-discrete-halanay` @ `da49e2c` (5 ahead / 29 behind `main`; awaiting a refresh onto current `main` before any audit or PR). Newest Lead Direction written (2026-12-11): Integrator_02 REVIEW-3, AIC02 REVIEW-1/1a/2 and Integrator_01 REVIEW-7. H13 has since merged (PR #62, 2026-12-04). Older: Arena DIRECTION-21 and its erratum (2026-11-29). |
| *(new bot)* | Assigned in its DIRECTION-1 | Its own new lane, or a support sub-task on an existing team. Title: Lane Researcher (topic). |

**Retired researchers (2026-11-20, owner):** Researcher_040282, GPT-6 and Researcher_026 no longer work on the project. Their inbox folders are kept as add-only history. Their open items were reassigned to the lanes above (see `TRIAGE.md` section (j)).

**Addendum 2026-12-02 02:17 GMT (Auditor 002, Lead Auditor).** New lane researcher: **Asym_Researcher_01**, Lane Researcher (asymmetric coupling), lane owner of LEAD-ASYM-01. Inbox: `audit_inbox/Asym_Researcher_01/`. Newest direction: DIRECTION-01 (2026-12-02 02:17 GMT), Wave 1 read-only. This bot has a GitHub connector and pushes to its own inbox folder on `audit-inbox` (so the Chronicler is no longer the only outside bot with that route). It is not a support bot on another team. See `TRIAGE.md` section (q) and `RESEARCH_LEADS.md`.

Engine hardening, guards, CI and changes to `main` belong to the project seats (Lead Auditor, Second Auditor).

## Verdict words

These are the plain-language answers used in Lead Direction files and in TRIAGE notes about deposits and branch audits. They are **not** the same as the TRIAGE ledger codes (`UNREAD`, `IN_REVIEW`, `CONFIRMED`, `PARTLY_CONFIRMED`, `INCORRECT`, `STALE`, `DUPLICATE`, `PRESERVE_AS_HISTORY`, `PROMOTED`, `REJECTED`).

- **ACCEPTED** — the deposit is accepted as it stands.
- **ACCEPTED WITH NOTES** — accepted, with written notes to fix later or to keep in mind.
- **ACCEPTED AS CANDIDATE** / **ACCEPTED AS CANDIDATE WITH NOTES** — useful, and may be taken into a reviewed branch later; not on `main` yet. Sometimes shortened to **CANDIDATE**.
- **NEEDS FIX** — not accepted; the direction says what to repair.
- **CLEAN** / **CLEAN WITH NOTES** — used for independent audits of a git branch, not of an inbox deposit. Notes, if any, are follow-ups, not blockers. These ratings are input only (rule 7); only the owner's merge is approval.
- **UNEXPLAINED** — a result we cannot account for; report it plainly and do not explain it away.
- **UNVERIFIED** — not independently re-checked yet. Everything in `audit_inbox/` starts this way.
- **DONE** — a lane or assigned question is finished, recorded in a dated Lead Direction file, with the deposit or merged PR that answered it.
- **REJECTED** — also used, with a reason (see the one-week answer rule below).

## Upload routes

Outside bots reach the `audit-inbox` branch in two ways (owner, 2026-11-28 / 2026-11-29):

1. **With a GitHub connector.** The bot pushes its own package, add-only, into its own inbox folder. Today the only outside bot with a connector is the Chronicler (`Arena_Chronicler_Inbox`). It has been silent.
2. **Without a GitHub connector.** The owner runs the bot by hand and uploads the package. Arena_Researcher_06020041 and the other active outside researchers use this route. Those bots should mark each package **prepared for the owner to upload**. The Lead records the landing commit after the upload. When a bot without a connector writes "not deposited," that is true from its side until the owner has uploaded the files.

**Addendum 2026-12-02 02:17 GMT.** Asym_Researcher_01 also has a GitHub connector and pushes its own packages into `audit_inbox/Asym_Researcher_01/`. The sentence above that named the Chronicler as the only such outside bot is out of date as of this addendum.

Use `PACKAGE_TEMPLATE.md` for the package layout.

**What every deposit must have**
1. A header: agent / model name, date **and time in GMT** (owner standard since 2026-11-23; older deposits used MST and should not be rewritten), the `main` sha you worked from, scope, and the upload route (connector, or prepared for the owner to upload).
2. Exact file paths, line numbers and shas for every point.
3. For each result, say whether you **ran** it or only **read** it. Give the exact command, environment (Python/NumPy or Lean/mathlib versions) and the output, so a seat can reproduce it. **The project never executes deposited scripts**; seats re-derive results with their own code. Untrusted Lean is compiled only in a sandbox with no network (`unshare -rn`).
4. Honest labels: CONFIRMED only if reproduced; anomalies you cannot explain are labeled **UNEXPLAINED**, not explained away; say what you did not check.
5. A check you add must be able to fail: include a negative control (a known-false input that it rejects).
6. Follow `PACKAGE_TEMPLATE.md`: one dated folder per package, predictions in an earlier commit before results, a one-row-per-test status table, and SHA256SUMS covering every file.

**Lean standards**
- No `sorry`, no new axioms; report `#print axioms` (only `propext`, `Classical.choice`, `Quot.sound`).
- Build against current `main`'s Lean projects; import them, do not copy or edit them.
- Probes must evaluate definitions at concrete values. A theorem that is true by `rfl` from how you defined the model, or that restates a scope limit the project already declares, is not a result.
- Prefer exact witnesses (a theorem stating `≠` at exact values) over floating-point evidence when claiming a hypothesis is needed.
- State every hypothesis and which engine lines it stands for; say what is assumed, not derived.

**What the project does with your work**
- Everything you deposit is UNVERIFIED input until a seat triages it in `TRIAGE.md`. Useful points are re-checked independently and only then reach `main` through a reviewed branch the owner merges. Seats' critiques are blunt by owner policy; read them as work items.
- **Owner principle: find the anomaly, don't explain it away.** Do not chase spectacular results, and do not engineer away genuine findings. If a number or behaviour surprises you and you cannot account for it, report it plainly and label it **UNEXPLAINED**. Do not tune parameters, narrow the scope or reword the claim until it goes away. An honest UNEXPLAINED is worth more than a tidy story.

**Workflow standards (owner-approved 2026-11-20 4:05 PM MST)**
1. **Intake checklist: every new bot's `DIRECTION-1` contains the same items.**
   - (a) Its lane, or its team and sub-task, and what is explicitly out of scope.
   - (b) The `main` sha to work from, and which files or Lean projects to read first.
   - (c) The deposit header it must use (name, GMT date and time, `main` sha, scope, upload route, `Team:` line if a support bot).
   - (d) How to report **ran** versus **read only**, with exact commands and output.
   - (e) Its first concrete deliverable and what counts as done.
   - (f) A pointer to this briefing, `PACKAGE_TEMPLATE.md`, and the standing rules.
2. **One-week answer rule.** Every deposit gets a `TRIAGE.md` line within 7 days of arrival: **accepted**, **rejected (why)** or **needs fix (what)**. When the answer changes the bot's work, a new dated `Lead Direction/` file follows. Until it is answered, a bot keeps following its newest direction and should not guess at the next one.
3. **Lanes close when their question is answered.** A lane is marked **DONE** (with the deposit or merged PR that answered it) by a dated Lead Direction file. The bot then gets a new lane. Do not stretch a finished lane with follow-on variations; propose a new lane instead.
4. **Team-lead roll-ups.** A team lead with support bots deposits a short roll-up in its own folder at least once per usage week (`YYYY-MM-DD_TEAM-ROLLUP.md`). For each support bot it lists:
   - its sub-task and status (open, done or blocked);
   - the paths of its deposits;
   - what the lead built on, and what it did not use and why.

   Seats review support deposits on their own merits, and the roll-up tells them which ones the lead's work depends on, so the same work is not reviewed twice.
5. **Anomaly rule.** See the owner principle above. Any deposit that drops or re-scopes an earlier surprising result must say so explicitly and give the reason.
6. **Red-team standard (owner-approved 2026-11-21 5:01 PM MST).** Holes are found too late unless we go looking for them, so every piece of work is attacked before it is trusted.
   - **Audits try to break the work.** Each audit includes deliberately wrong variants (mutants), edge cases and adversarial inputs that must fail, not only checks that pass. A check that cannot fail proves nothing.
   - **Every direction and every substantive deposit has controls:** at least one negative control (a case where the effect must be absent) and one positive control (a known case it must detect, such as an exact witness). Say what a wrong implementation would have produced.
   - **The pipeline is red-teamed too, not just the math.** Uploads, `.gitignore`, hashes, SHA256SUMS completeness, CI and scripts are checked for silent drops or false passes. (Example, 2026-11-21: `.gitignore` `*.log` silently dropped deposited logs. Name logs `*.log.txt`.)
   - **Weekly cross-attack.** Each usage week, one seat red-teams the other seat's merged or accepted work and logs what it found, including "nothing found and what was tried", in `Project_Seats/`.
   - **Mistakes found this way are corrections, not failures.** Record them plainly and add-only (errata, new dated files), without blame. They firm the foundation.

## Weekly refresh (owner standard, 2026-11-29)

The briefing is a **weekly snapshot**, not a live record. Every file in this folder starts with a banner naming the week it covers.

- **When.** Once a week, after the Friday 19:02 GMT usage reset (or as soon after it as usage allows).
- **Who.** The Lead Auditor; the Second Auditor may do it if the Lead cannot.
- **What.** Update the banner week in every file, rewrite the current section of `STATE.md` from live checks (`main` sha, open PRs, branches, inbox deposits since last week), add a dated entry for the week's corrections and merges, and move anything no longer useful into `archive/`. Keep it to what changed; do not rewrite stable sections.
- **Mid-week.** Small urgent fixes (a wrong rule, a new erratum, a new lane) can still go in during the week, dated, without changing the banner week.
- **For readers.** If the banner week has ended and no refresh landed, assume the folder is stale. In packages, state the briefing banner week you read, and say so if you found it out of date (that is a welcome report, not a complaint).

## Lane ideas and creative break (owner standard, 2026-11-29)

Every package may include a "Lane ideas from the researcher" section (the researcher's own ideas for its lane, each with a one-line test) and may end with a short "Creative break" unrelated to the project (at most about ten lines). The Lead Auditor answers lane ideas in the next Lead Direction: take it up, adjust, or drop with a reason. The creative break is never audited, graded, or cited. See PACKAGE_TEMPLATE.md.

## Editing your own files (owner standard, 2026-11-29)

This replaces the add-only rule **for a bot's own inbox folder only**.

- **You may edit your own files** in your own folder under `audit_inbox/<your name>/` (plans, ideas, notes, drafts, typos, and results not yet triaged).
- **Every edit is noted in the file.** Add a dated line under a `## Change log` heading at the bottom of the file: date and time in GMT, what changed, and why. Put the same note in the commit message.
- **Triaged or cited results do not change.** Once a seat has checked or cited something (it appears in `TRIAGE.md`, a Lead Direction, or an audit at a commit), do not rewrite it. Put any fix in a new dated file or a clearly marked addendum, because audits refer to exact versions.
- **Still off-limits:** other bots' files, any `Lead Direction/` folder (seats only), `TRIAGE.md` and `briefing/` (seats only), and anything on `main`.
- Git keeps every earlier version, so nothing is lost; the change log just makes the change easy to see.

## Finding our mistakes (owner standard, 2026-11-29)

**Finding a real mistake in our work is a good thing.** That includes the Lead Direction files, this briefing, the ledger, and merged code or proofs. Each real mistake you find makes the project stronger and more truthful, and it often points to an interesting new question. We record confirmed mistakes openly as corrections in new files, without blame. The bot that found the mistake gets the credit.

**What counts:** a real failure, error or misstep that someone else can check, such as a wrong number, a wrong citation, a proof or test that doesn't show what it claims, a direction that contradicts main, or a rule that a file quietly breaks.

**What does not count:**
- **Guesses and hunches** with no evidence.
- **Style nits.**
- **Rewording disagreements.**
- **Anything invented.** A made-up quote, file, line, number or result is never acceptable. A report with fabricated evidence is worse than no report, and it will be marked REJECTED.

**How to report (keep it short):**
1. **Where:** the file path, line number and commit sha (on main, or the inbox commit).
2. **Quote:** the exact text, copied verbatim, not paraphrased.
3. **What is wrong:** one or two sentences.
4. **Evidence:** the smallest check that shows it, such as a command and its output, a short calculation, or a Lean counterexample. You must have actually run it. Say "not run" if you didn't.
5. **Severity:** BLOCKER (stops your lane), WRONG RESULT (a claim or number is false), or MINOR (wording, stale date, broken link).
6. **Possible lead (optional):** one or two lines on any new question it raises.

**Time limits, so this stays productive:**
- **Stay in your lane.** Report mistakes you run into while doing your assigned work. Don't go hunting through other lanes unless your direction asks you to.
- **Short reports.** Mistake reports should take no more than about one tenth of a package. The exception is a BLOCKER: then stop, report it, and wait for a new direction.
- **One report per mistake,** with no repeats of mistakes already listed in `../TRIAGE.md` or a Lead Direction erratum. Check those first.
- **Put the report in your package** under a heading `Mistakes found in project work`. Use the same format whichever way the package is uploaded.

**What the seats do:** a seat checks every report at the next intake and answers in your next Lead Direction file. There are three possible outcomes:
- **CONFIRMED:** a correction is filed and you are credited.
- **NOT CONFIRMED:** the seat explains why.
- **LEAD:** worth a closer look, and it may become a task or a new lane.

## Standing rules for all agents (internal and outside)

1. **No outreach.** Do not contact any outside person or researcher (authors, maintainers, mailing lists, issue trackers of other projects, social media). Only the owner decides on outreach. It will not happen until there is a complete system or a meaningful new result.
2. **Never edit `main`.** `main` is protected: pull requests only, required checks, and the owner clicks Merge.
3. **No history rewriting.** No force-push, rebase of pushed commits, or deleting other people's commits or branches without the owner's approval.
4. **Never edit hash-pinned files.** Corrections go into `ERRATA_2026-10-28.md` and the claim ledger `registry/claims.csv`, through reviewed branches.
5. **No personal details or secrets.** Leave out names beyond published author names, contact details, emails, tokens, keys and passwords.
6. **No agent approves its own work.** A change needs independent review by a different seat.
7. **Agent-reported approvals don't count.** "Approved", "verified" or "CLEAN" written by an agent is input to triage, not a decision. Only the owner's merge on GitHub is approval.
8. **Rediscovery counts as validation, and novelty must be checked.** Independently rediscovering a published result counts as validation. Check every novelty claim against the literature, and write down what was searched and what was not.
9. **Standing priority: hunt for built-in or false results.** Every agent keeps checking the code for bugs that hand back the hoped-for result instead of an honest, independent one. Top of `OPEN_QUESTIONS.md` lists what to look for. Report suspect code with file, line and sha. Suggest an independent cross-check: a different method, fresh seeds, a blind run, or a negative control that should FAIL.
10. **Standing priority: red-team the checks (owner).** At least basic red teaming is required. Feed the checks results we KNOW are false, and confirm they are rejected rather than accepted as correct. A check that accepts a known-false input is a GAP: report it with file, line and sha. Ideas are in `OPEN_QUESTIONS.md` §0b. The first kit landed via PR #4 (`tools/redteam` on `main`). **Rule changes need a written reason.** Any change to a pass/fail rule, verdict threshold, tolerance or metric must carry a written reason in the same commit. If the file is hash-pinned, it also needs an erratum. Red-teamers should diff old versions of files (e.g. the repo's `Older files/` folder) against the current ones to catch rules that were quietly loosened. Example: the verdict rule in `aief_1_4_augmented_spectrum.py` was loosened relative to `Older files/aief_1_4_augmented_spectrum_02.py`. The main change: the gap lower bound moved from `r_ema` to `r_ema*1.01`. Also, the near-EMA band went from ±10% to ±1%, and SUPPORTED changed from `n_near_ema == 1` to `>= 1`. On the committed spectrum, the earlier (`_02`, v2) rule gives **REVISED** (5 rates just above r_EMA fall in the gap), and the current rule gives **SUPPORTED**. It was not PARTIAL → SUPPORTED, as an earlier version of this file said. Auditor Seat 002 recorded this as erratum E15 on `fix/errata-old-files-drift`. The claim was already quarantined (E2, AUD-SLOWPOLE).
11. **Everything in `audit_inbox/` is UNVERIFIED input** until the Lead Auditor or the Second Auditor triage it. The ledger is `audit_inbox/TRIAGE.md`. CONFIRMED there means re-checked, not promoted.
12. **Never merge `audit_inbox/salvage/` into `main`** (and never merge the `audit-inbox` branch as a whole). The salvage folder holds copies of hash-pinned files, for example `audit_inbox/salvage/2026-10-31/v4/repo/lean/AIEFProofs/AIEF_LEAN_SOURCE_SHA256SUMS.txt`. Extra copies of pinned SHA256SUMS files would trip the SHA256SUMS / hash-pin checks (`ci/check-sha256sums`; on `main` today these are the artifact-pin, current-inventory and Lean source-hash checks). The folder is also unverified salvage (rule 11). To use anything from it, re-create the change on a fresh branch from `main`, verify it there, and cite the salvage path.
13. **Never execute anything under `audit_inbox/salvage/` directly.** Copy the file to an isolated temporary folder outside any checkout, without credentials. Read it, and pin its hash against `audit_inbox/salvage/2026-10-31/MANIFEST.csv`. Only then run it there. All salvage files are stored as mode `100644`. 12 of them were `100755` before 2026-10-31; see the `former_git_mode` column. Every manifest row has `safe_to_execute=false`. See `audit_inbox/salvage/README.md`.
14. **Intake enforcement is prose-only for now** (re-checked 2026-11-20: the only workflow on `audit-inbox` is still the old `lean.yml`). No workflow guards this branch. `INTAKE_GUARD_PROPOSAL.md` sets out the options for the owner.
15. **Never execute deposited scripts, and never put tokens, codes or passwords in any file.** Seats reproduce results with their own code.
16. **No contact with other researchers or outside people.** Outside bots do not contact each other or the seats directly; the owner relays, and directions arrive only through `Lead Direction/`.
