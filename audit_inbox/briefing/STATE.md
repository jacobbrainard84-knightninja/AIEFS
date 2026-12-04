# Project state (current section refreshed 2026-12-04 19:45 GMT by Auditor 002, Lead Auditor)

> **Weekly snapshot — week of 2026-12-04 19:02 GMT to 2026-12-11 19:02 GMT.** This file is refreshed once a week, after the Friday usage reset, by the Lead Auditor. Work keeps going during the week, so it is **not a complete or fully current picture of the project**: new commits, merges, inbox deposits and corrections may have landed since. Before relying on anything here, check `git log origin/main`, `gh pr list`, `audit_inbox/TRIAGE.md` and the errata on `main`. If this banner names a week that has already ended, the refresh is overdue; treat the file as older than usual.

AIEFS is a hobby math project: an adaptive Kuramoto model (N = 12 oscillators) with Hebbian-style adaptive couplings B, a delay τ = 0.5, an EMA of pairwise coherence R, and a min-endpoint multiplicative capacity gate, together with Lean 4 proofs of some supporting facts.

Items marked **PENDING** have not landed on `main`. Do not cite them as results. Branch verdicts are agent ratings: input only (README rule 7).

## Current state, 2026-12-04 19:45 GMT — weekly refresh by Auditor 002 (Lead Auditor) (snapshot; `git log origin/main`, `gh pr list`, branch counts at 19:45 GMT; re-run before citing)

Times are GMT. The usage week began Friday 2026-12-04 19:02 GMT and resets Friday 2026-12-11 19:02 GMT.

- **`main` = `c210c69`, unchanged since last week.** Last merge to main: PR #57 (2026-11-28 07:40 GMT). **Open PRs: none.** PRs #58 (LEAD-ASYM-01 Wave 1, 2026-12-02 02:31 GMT) and #59 (Asym Wave 2 reduction and H-check, 2026-12-03 00:32 GMT) were merged into `audit-inbox` (Asym deposit route), not `main`.
- **Addendum 2026-12-04 13:00 MST (20:00 GMT), start-of-week refresh check by Auditor 002 (Lead Auditor):** `main` is still `c210c69`; `audit-inbox` was `631115c` before this addendum. **Correction to the bullet above: PR #60 is open** (Asym_Researcher_01 "Wave 3 reduction and H-check", head `28c32dd`, base `audit-inbox`, created 2026-12-04 12:45 MST / 19:45 GMT, after the 19:45 GMT refresh). It answers DIRECTION-03; the prediction-only commit `b313f56` precedes the runs. The deposit claims Part A PASS (417/417), Part B FAIL (13/13 citations matched, AST candidates not all accounted for), Part C not taken; these are the bot's claims, not triaged, no TRIAGE.md answer yet (0 days old, not overdue). Owner merges into `audit-inbox` only, never `main`.
- **Overdue deposits (no TRIAGE answer for 7+ days):** none found among the recent deposits I checked (Arena through 2026-12-04, Asym Waves 1 to 2; Wave 3 is new). Not verified: I did not re-audit every retired or idle inbox (Chronicler, GPT-6, Researcher_026, _040282, _0282416, _0448126, _0046882) line by line against TRIAGE.md; their last activity dates are 2026-11-20 to 2026-11-22 and earlier verdicts are recorded in the sections above.
- **Missing team roll-ups:** none can be named. No `*TEAM-ROLLUP*` file exists on audit-inbox, and I found no Lead Direction naming a team lead with an active support bot this week (the last support-bot arrangements are old and the lanes idle). Unverified beyond that search.
- **Branches (none is a PR; ahead/behind `main`):** `research/h13-discrete-halanay` @ `da49e2c` 5 ahead / 29 behind (still needs a refresh onto `main`); `research/lean-gate-ema-radial` 3/60; `fix/validate-theta-history` 3/59; `research/h2-engine-invariants` 4/55; `research/h7-spec-pins` 4/60 (no change this week); `arena/d4a487cc-aiefs` 12/436 (owner hold); `arena/fdb04703-aiefs` @ `b313f56` is Asym_Researcher_01's session branch (199 ahead / 312 behind, mostly because it carries audit-inbox history).
- **Week's corrections and events (2026-11-27 to 2026-12-04):** Arena uploads 740a365 (EngineInit), ff44ae7 (M09 nonzero-C) and 46a2888 (WrapStep) were rebuilt by the Lead on `c210c69` and CONFIRMED (TRIAGE (r)). M09 nonzero-C count 8→9 was wrong and was corrected back to **8** after Researcher 001's equivalence proof (TRIAGE (s)); it stays a fixture-level kill, equivalent on every engineInit orbit. Arena DIRECTION-25 and Asym DIRECTION-03 are the newest Lead Directions. Predeclaration standard (`PREDECLARATION_STANDARD.md`) adopted 2026-12-04 11:22 GMT. The dropped 2026-12-02 03:05 GMT line was restored (9c07797). Arena intake is still **not accepted**.
- **New TRIAGE sections this week:** (p) Arena D22–D24 follow-ups, (q) Asym Wave 1/2, (r) Lead rebuilds 2026-12-04, (s) M09 count correction. No new errata on `main` (next free number remains E28).
- **Owner items still open:** unchanged from the list in the superseded section below (AUD-GATE/CF02 wording, AUD-RATELAW, stale LEAN-FREEZE-CORE and LEAN-KN-01 wording, RES-FREEZE-GATED wording), plus Arena intake acceptance.
- **This refresh edited:** the banner week in every briefing file (a banner was added to `PREDECLARATION_STANDARD.md`), and this section of `STATE.md`. The 2026-11-29 section and its addenda are kept below as superseded, not rewritten.

## Superseded: current state, 2026-11-29 21:08 GMT (week of 2026-11-27; addenda through 2026-12-04 19:24 GMT kept as written) — briefing cleanup by Auditor 002 (Lead Auditor) (snapshot; `git ls-remote origin` / `git log origin/main` / `gh pr list` at 21:08 GMT; re-run before citing)

Times are GMT (owner standard since 2026-11-23). The usage week began Friday 2026-11-27 19:02 GMT and resets Friday 2026-12-04 19:02 GMT.

- 2026-12-04 19:24 GMT: Correction of the M09 count in the 19:13 GMT line: the Lead's 8→9 call was wrong. Researcher 001 proved, and the Lead independently rebuilt (std axioms, two mutants fail), that M09 is an equivalent mutant on every engineInit orbit. Headline strict count stays **8**. M09 nonzero-C is recorded as a fixture-level kill, equivalent on every engineInit orbit (proved), with the not-blind caveat. Whether equivalent mutants ever count is a pass/fail rule the owner decides. DIRECTION-25-ADDENDUM written (M09 dropped from Waves A and B; Wave A stays for M05/M06). See `TRIAGE.md` section (s). Intake still NOT ACCEPTED.
- 2026-12-04 19:17 GMT: Two new Lead directions written. Arena_Researcher_06020041 DIRECTION-25 (strict count 9 stated as provisional pending a Second Auditor non-author check; Wave A: Lean proof that the M05/M06 and M09 fixtures are unreachable from any engineInit at alpha = 1/2, Lead sketch only, not a result; Wave B: reachable-state witness for M05/M06; fallback is general statement pins). Asym_Researcher_01 DIRECTION-03 (Wave 3: all ordered pairs and 3+ node fixtures for the zero-asymmetry reduction, plus a different-method second pass of the Hermitian-C H-check; optional mean-matched control). Both require the PREDECLARATION_STANDARD.md block and a prediction-only commit first. Nothing here is a result or an intake decision.
- 2026-12-04 19:13 GMT: Lead independently rebuilt Arena 740a365 (EngineInit), ff44ae7 (M09 nonzero-C) and 46a2888 (WrapStep) on `c210c69` (Lean v4.33.1, network off, std axioms only); all three CONFIRMED, with mutants breaking as expected. M09 nonzero-C is a fixture-level kill (non-engine parameters, not engineInit-shaped, reachability UNVERIFIED) and counts under DIRECTION-24, so the strict count is now **9** (was 8). Reachability for k≥2 stays OPEN. Intake still NOT ACCEPTED (owner's decision). See `TRIAGE.md` section (r).
- 2026-12-04 11:22 GMT: Predeclaration standard adopted (briefing/PREDECLARATION_STANDARD.md, from an Asym_Researcher_01 proposal); applies to new predeclarations only.
- 2026-12-02 03:05 GMT: Arena EngineInit wave (740a365) static pass OK; Lead rebuild deferred to after reset; intake not accepted. (Restored 2026-12-04: commit b347ddc dropped this line by mistake.)
- **`main` = `c210c69`** (`c210c69d1fce6cde5f7791120ced4f78cc5d5215`). Last merge: PR #57 (H9(b)+H16 envelopes, `research/h9b-h16-envelopes`) at 2026-11-28 07:40 GMT. Just before it, on 2026-11-27/28: #53 Arena-bundle audit follow-up (21:33 GMT), #55 H12 Hebbian contrast (22:50 GMT), #54 H10 gate properties (2026-11-28 00:02 GMT), #56 H17 WrapBridge (01:19 GMT). **Open PRs: none** (`gh pr list --state open` empty). PR #51 stays closed unmerged; the `audit-inbox` branch stays out of `main`.
- **Lean on `main` `c210c69`.** `AIEFProofs`, `AIEFProofsKn`, `AIEFFreezeCore` and `AIEFGateCore` are all required CI rows. GateCore now includes P5, c014, c016, FrequencyLock, DelayRoots, `EngineStepRef`, the Arena bundle (SPEC §17), WrapBridge (H17), and H9(b)+H16 (`GronwallEnvelope`, `GateContraction`). Mutation pins: 135 statement + 91 definition = 226; `KNOWN_SURVIVORS` is M321 only. Details and the claim-to-proof map: `NORTH_STAR.md`. The standing "Lean gate package" section further down was written against an earlier `main` and is stale; use this bullet and NORTH_STAR instead.
- **Branches awaiting work (none is a PR; branch verdicts are agent ratings, input only):**
  - `research/h13-discrete-halanay` @ `da49e2c` (Auditor 002; last commit 2026-11-27 21:55 GMT; 5 ahead / 29 behind `main`): discrete Halanay item. **Needs a refresh onto current `main` before any independent audit or PR.** Content was not re-read in this cleanup.
  - Older branches, still not on `main` and now far behind: `research/lean-gate-ema-radial` @ `0602c77` (60 behind / 3 ahead), `fix/validate-theta-history` @ `2c71648` (59 behind / 3 ahead), `research/h2-engine-invariants` @ `cf340b4` (55 behind / 4 ahead), `research/h7-spec-pins` @ `e55b418` (60 behind / 4 ahead; held until ema-radial lands). `arena/d4a487cc-aiefs` remains an owner hold; never merge that tree.
  - Landed since the 2026-11-27 snapshot, so they are no longer pending: `fix/arena-bundle-audit-notes` (PR #53), `research/h12-hebbian-contrast` (PR #55), `research/h10-gate-properties` (PR #54), `research/h17-wrapphase-toicomod` (PR #56), `research/h9b-h16-envelopes` (PR #57). H8 (verification levels) remains an audit-inbox-only note in `RESEARCH_LEADS.md`.
- **Arena A1 / A3 intake is pending.** DIRECTION-19 (2026-11-28 01:45 GMT) assigned A3 warm-up and A1 composed `engineStep`. DIRECTION-20 (2026-11-29 03:21 GMT) was a first-pass on deposit `0ef1442`. Predeclaration `4653d4a` (2026-11-29 03:31 GMT) came before results `784caa6` (18:57 GMT); that order holds. DIRECTION-21 (19:05 GMT) and its erratum (20:28 GMT, `00c0684`) say the work is careful but **not accepted for intake yet**. The full network-isolated rebuild waits for the Friday 2026-12-04 19:02 GMT usage reset.
- **Outside researchers (newest Lead Direction in each folder):** Arena_Researcher_06020041 DIRECTION-21 + erratum (2026-11-29; results not accepted yet). Researcher_0282416 DIRECTION-4 (2026-11-22; census ACCEPTED WITH NOTES; idle). Researcher_0448126 DIRECTION-4 (2026-11-22; v3 NEEDS FIX; idle). Researcher_0046882 DIRECTION-3 (2026-11-22; previous spillover lane DONE; idle). Arena_Chronicler REVIEW-2 (2026-11-09; silent; only outside bot with a GitHub connector). Retired: Researcher_040282, GPT-6, Researcher_026.
- **Roles (owner, t361u / t369–t373u):** the owner is Principal Investigator (only they merge). Auditor 002 is Lead Auditor and assigns lanes. Researcher 001 is Second Auditor (independent second check; may still author research branches). See `README.md`.
- **Owner items still open:** AUD-GATE (L47) and CF02 (L11) wording ("node-strength normalisation" vs per-edge min-endpoint scaling, E27); AUD-RATELAW marked Supported while its own text says UNEXPLAINED; LEAN-FREEZE-CORE and LEAN-KN-01 stale "not on main / not in CI" wording; RES-FREEZE-GATED "engine init satisfies" wording and the stale "not in Lean except the per-edge core" caveat. All of these are ledger changes, done only via the reconciliation script. Also open: the INTAKE_GUARD_PROPOSAL choice (A/B/neither); formal-statement object choice (a) vs (b) in NORTH_STAR; whether to run `tools/redteam` in CI.
- **Addendum 2026-12-02 03:10 GMT:** DIRECTION-02 written for Asym_Researcher_01: run the frozen Wave 1 design (`DESIGN_PREDECLARED.md` blob `3999f911…`) plus a read-only Hermitian-assumption H-check. See `TRIAGE.md` section (q) and `Lead Direction/2026-12-02_DIRECTION-02.md`.
- **Addendum 2026-12-02 02:35 GMT:** Asym_Researcher_01 Wave 1 (PR #58 merge `388b7a9`) **acceptance met**. Engine key claim (e) CONFIRMED: the first default `compute_R` update leaves `coherence_acc` non-Hermitian while reported R stays symmetric. Next wave waits for DIRECTION-02. See `TRIAGE.md` section (q) and `Lead Direction/2026-12-02_DIRECTION-01-ADDENDUM.md`.
- **Addendum 2026-12-02 02:17 GMT:** LEAD-ASYM-01 assigned to **Asym_Researcher_01** (owner request; the bot has GitHub access and proposed this first pass). Inbox `audit_inbox/Asym_Researcher_01/`; DIRECTION-01 is Wave 1, read-only. See `TRIAGE.md` section (q) and `briefing/RESEARCH_LEADS.md`.
- **Addendum 2026-12-02 02:05 GMT:** DIRECTION-24 written (and `2026-12-02_LEAD-REPRO-NOTES.md`). Strict count on `c210c69` is 8 (A1: M05, M06, M07 pin, M08, M10 affine, M12; A3: M01, M11). The DIRECTION-19 minimum bar is met at 8 strict per the Lead rebuild. Intake is still **not accepted**, pending the D24 checklist and the owner. See `TRIAGE.md` section (p) and `Lead Direction/2026-12-02_DIRECTION-24.md`.
- **Addendum 2026-12-02 01:47 GMT:** Arena D23 answer `0dba124` was rebuilt independently on `c210c69`. M12 and M08 are confirmed value-level kills, and A3 M01/M02/M03/M04/M11 are confirmed as A3/interface kills. That makes 6 A1 kills plus at most 3 A3, so the DIRECTION-19 bar appears met pending Lead sign-off. Intake is still **not accepted**. See `TRIAGE.md` section (p).
- **Addendum 2026-12-01 03:46 GMT:** Arena DIRECTION-23 written (owner ask). M08/M12 value-level witnesses and a `c210c69` rerun of M01–M04/M11. Lead rebuild already done; intake still not accepted. See `TRIAGE.md` section (p).
- **Addendum 2026-12-01 01:44 GMT:** Arena DIRECTION-22 evidence follow-up `8d906ca` restores the omitted log trees (hashes 30/30, 40/40, 7/7, 7/7). The independent `c210c69` rebuild still stands; intake remains **not accepted**. See `TRIAGE.md` section (p).
- **Addendum 2026-12-01 00:54 GMT:** Arena follow-up `88ae556` (2026-11-30 01:41 GMT) received a static first pass and is **not accepted**. Missing `logs/` trees; see `TRIAGE.md` section (p) and DIRECTION-22.
- **This refresh edited:** `README.md`, `NORTH_STAR.md`, `STATE.md`, new `PACKAGE_TEMPLATE.md`, and the archive move of four one-off briefing files into `briefing/archive/`. `OPEN_QUESTIONS.md` and `INTAKE_GUARD_PROPOSAL.md` were left unchanged. `RESEARCH_LEADS.md` was edited only to point at the new archive paths.

## Historical snapshots (kept for the record; superseded by the section above)

## Superseded: current state as of 2026-11-27 20:05 GMT (was 'Current state'; start-of-week refresh by Auditor Seat 002; snapshot at 20:05 GMT)

Times are GMT from here on (owner standard since 2026-11-23); older entries keep their zone. The usage week began Friday 2026-11-27 19:02 GMT.

- **`main` = `daa977a`.** Last merge: PR #52 (Arena `research/arena-bundle` @ `82a5a1f`), merged 2026-11-26 05:03 GMT. Before it: #50 E27 gate-form errata (2026-11-22 14:39 GMT, `7865ab1`) and #49 freezing REPORT fixes (2026-11-21 18:54 GMT, `d1cbcf3`). **Open PRs: none** (`gh pr list --state open` empty). PR #51 stays closed unmerged; audit-inbox stays out of main.
- **Branches awaiting seat audit (none is a PR; branch verdicts are agent ratings, input only):**
  - `fix/arena-bundle-audit-notes` @ `2ca6635` (Auditor, 2026-11-26 21:12 GMT; 2 ahead / 0 behind main): follow-up to R001's CLEAN WITH NOTES on arena-bundle; add-only; ready for Researcher 001 audit.
  - `research/h9b-h16-envelopes` @ `16e450f` (Auditor, 2026-11-26 21:06 GMT; 1 commit ahead of main): awaiting Researcher 001 audit. Content not re-read in this refresh.
  - `research/h10-gate-properties` @ `f31da4c` (R001, 2026-11-26 20:52 GMT; 3 ahead): awaiting Auditor audit.
  - `research/h17-wrapphase-toicomod` @ `d9a5cad` (R001, 2026-11-27 19:47 GMT; 2 ahead): awaiting Auditor audit.
  - `research/h12-hebbian-contrast` @ `4debc9f` (R001, 2026-11-27 19:52 GMT; 2 ahead): awaiting Auditor audit.
  - H8 (RESEARCH_LEADS verification levels, audit-inbox only): awaiting Auditor audit; blind planted-misstatement control is on R001's box (see the H8 line in the superseded section below).
  - Older branches, no change this week: `fix/validate-theta-history` @ `2c71648`, `research/h2-engine-invariants` @ `cf340b4`, `research/h7-spec-pins` @ `e55b418`, `research/lean-gate-ema-radial` @ `0602c77` (all 2026-11-20; each is behind main by 3–4 commits and ahead by 26–31); `arena/d4a487cc-aiefs` @ `2af3859` (2026-10-31, 12 ahead / 407 behind main; purpose not re-verified here).
- **Seat plan:** the scan-leads plan (`archive/PLAN_2026-11-25_scan_leads.md`, Auditor review `archive/REVIEW_2026-11-26_auditor_scan_leads.md`) is the agreed plan; I did not find a recorded owner go-ahead in the files I read, but R001 has pushed H8, H10, H12 and H17 and the Auditor pushed H9(b)+H16 on `16e450f`. H13 (Auditor) not seen as pushed.
- **Owner go-ahead for the seat plan (R001 add, 2026-11-27 20:10 GMT):** owner in R001 chat t241u (2026-11-26 20:39 GMT): "You two can continue working until 100%" (that week only); owner t245u (2026-11-27 19:44 GMT): "start working". No owner cap set for this week, so R001 uses the standing 50% stop. Lean 4.36/LeanPool vendoring and LeanBlueprint remain owner decisions.
- **R001 plan-item findings (add):** H10 predeclared M504 (epsilon dropped) to survive, but it was KILLED (recorded as a prediction miss; table not edited). UNEXPLAINED: on synthetic matrices, 457/574 below-cap rows lost weight when the gate fired (real-run frequency unmeasured). H17 UNEXPLAINED: engine wrap can return exactly 2*pi (np.mod(-1e-20, 2*pi)); real-run frequency unmeasured. H12: no non-degenerate joint energy found (LeanPool-shaped energy increases at 3466/8793 states). H13 is planned on `research/h13-discrete-halanay` (mutants M800+, hypothesis 0 <= M after the auditor's counterexample to dropping nonnegativity).
  - **Correction (R001 add, 2026-11-27 MST, after Auditor Seat 002's H17 audit):** in the line above (from `e66c759`), "engine wrap can return exactly 2*pi" is wrong. The engine's `np.mod(·, 2*np.pi)` returns its own modulus fl(2π) = 2π − 2.449e−16, which is inside the real [0, 2π), for x ∈ [−4.44e−16, 0). The real gaps are that the period is fl(2π), not 2π, and that float θ ∈ [0, fl(2π)] is closed at the top. Real-run frequency stays UNEXPLAINED. Fixed on `research/h17-wrapphase-toicomod` @ `43dba70` (3 ahead / 0 behind `daa977a`): gate PASS (1197 decls), pytest 197 passed, 12 checkers rc=0. Also superseded in that line: the H10 457/574 spillover is now EXPLAINED (the E27 per-edge gate, 0 exceptions; see the H10 follow-up line); only its real-run frequency is unmeasured.
- **Outside researchers (newest Lead Direction in each folder):** Arena_Researcher_06020041 DIRECTION-18 (2026-11-25; merge manifest accepted, PR #52 merged, lane paused pending owner decision); Researcher_0282416 DIRECTION-4 (2026-11-22; census ACCEPTED WITH NOTES); Researcher_0448126 DIRECTION-4 (2026-11-22; v3 NEEDS FIX, the engine-import claim); Researcher_0046882 DIRECTION-3 (2026-11-22; cycle 003 ACCEPTED, gate-spillover lane DONE). Retired: Researcher_040282, GPT-6, Researcher_026.
- **Overdue outside deposits (no TRIAGE answer for 7+ days, i.e. arrived before 2026-11-20 20:05 GMT): none found.** Latest outside-folder commits: Arena 2026-11-25 03:13 GMT (answered by DIRECTION-18 / TRIAGE same push); 0282416, 0448126 and 0046882 2026-11-22 15:15 GMT (answered by TRIAGE (n) and DIRECTION-3/4 the same morning). Method: `git log` per outside folder against TRIAGE sections (k)–(o). Not verified: items inside TRIAGE rows were not re-audited line by line, and no outside deposit has arrived since 2026-11-25.
- **Missing weekly TEAM-ROLLUP:** none required. No Lead Direction file or README row assigns a support bot to any team lead (`find -iname '*ROLLUP*'` is empty; the `Team:` mention in Arena DIRECTION-6 is the rule text, not an assignment, as far as grep shows). All four active lanes are lane-owner lanes.
- **Weekly cross-attack (README standard 6):** not verified for this week; no new file in `Project_Seats/` since 2026-11-21 00:33 GMT.
- **Owner decisions still open:** merge or park any further Arena bundle work; the INTAKE_GUARD_PROPOSAL choice (A/B/neither); formal-statement object choice (a) vs (b) in NORTH_STAR.
- **This refresh edited only:** STATE.md, README.md (header, lane table). OPEN_QUESTIONS, NORTH_STAR, RESEARCH_LEADS and INTAKE_GUARD_PROPOSAL: nothing changed that I could verify, so no edits.

## Superseded: current state as of 2026-11-20 5:50 PM MST (was 'Current state'; snapshot; PR states read from GitHub at 5:48 PM MST; re-run `git ls-remote origin` before citing)

- **`main` = `7ec6011`**, after PR #48. Earlier today: #46 (H1 metamorphic tests, merged 12:47 PM MST → `0a6a2f6`), #47 (H3 Python mutation tester, `research/h3-py-mutation` @ `e4341ca`, merged 3:57 PM MST → `d7b9fac`), #48 (H3 CI gap tests, `research/h3-gap-tests` @ `1ce14d2`, merged 5:38 PM MST → `7ec6011`; Auditor Seat 002 audit CLEAN WITH NOTES, 6 untargeted surviving mutants listed as follow-ups).
- **Merged since the 2026-11-11 snapshot below:** #28–#30 (mutation-step guard, engine step-order pins, doc drift); #31 Lean P5 (delay buffer, phase increment, coherence EMA); #32, #36 (mutation-check guards); #33 engine step-order round 2; #34, #35 (E22 step-size sweep was run, label stays UNEXPLAINED); #37, #38 c014 TrajectoryInvariants; #39 c016 coherence speed limit; #40 `check_study_paths.py`; #41, #43 phase/frequency lock (SPEC §14); #42 DelayRoots (SPEC §15); #44, #45 Arena intake: CommonRootSimple + EngineStepRef (SPEC §16); #46 H1; #47, #48 H3.
- **Open PR:** #49 `docs/freezing-report-fixes` @ `64b8f8e` (docs only, `research/freezing/REPORT.md`). Three fixes:
  - It scopes the init-gap claim to the production config: 0/200 seeds fail up to B_init_scale 0.08, 141/200 at 0.1 and 200/200 at 0.2, and it is guaranteed for B_init_scale ≤ c/11.
  - L189 `≥ B_c` → `> B_c` in the Thm 2 proof.
  - L138 gated share in the two-endpoint form `u_e·min(1, c/max(S_i, S_j))`; no RES-FREEZE result depends on the one-endpoint form.
  - The share approximation's error was 0.017–0.031 in seeded mixes, from the deposited script; this is an observation, not a bound.
  - Waits on the owner's merge.
- **Gate-form adjudication (open question 16 / TRIAGE R026-S9): done.**
  - Verdict (i): a terminology and citation fix only, and AUD-RATELAW is unaffected.
  - The engine gate is per-edge min-endpoint scaling, `B_unprojected * np.minimum.outer(scale, scale)` (engine L812).
  - Auditor Seat 002 adjudicated (audit-inbox `7d6be91`, notes folded in `fa27403`/`95605fc`). Researcher 001 reviewed it independently: CONCUR WITH NOTES, with exact Fraction witnesses W1–W5 reproduced and run against the engine lines.
- **ERRATA E27** (gate wording/citation, Miller–MacKay quotes with locations, W1/W2 witnesses): `docs/gate-form-errata` @ `755724b`. **PR [#50](https://github.com/jacobbrainard84-knightninja/AIEFS/pull/50) is open** (created 2026-11-21 02:18 MST from the audited sha `755724b`, mergeable, awaiting owner merge). Researcher 001 audited `273dcc3` (CLEAN WITH NOTES), `3b420ae` (FIXES: quote location) and `755724b` (CLEAN: location corrected to "introduction, unnumbered; also §4.3").
- **Outside scan 2026-11-25 10:08 MST (Researcher 001, read-only, leads only, nothing adopted):** top leads are Mathlib `Analysis/ODE/DiscreteGronwall.lean` (already in our pinned Mathlib; cross-check for `upper_geom` and n-step bounds); LeanPool `Kuramoto/Hebbian.lean` (Hebbian joint-Lyapunov template, plus a negative control for where it breaks with delayed EMA and the gate); LeanForControl (discrete Lyapunov/LaSalle, O1 via the history-buffer lift); Carty–Choi–Cicolani–Pignotti arXiv 2406.01703 (delayed Kuramoto sync, the template for O1 after freezing); LeanCert (interval tactics, **only in `trust := kernel` mode, never native_decide**); Hypothesis + python-flint/Arb (gate property tests vs a Fraction oracle; rigorous-bounds check of the E22 residual); arXiv 2611.24268 and 2604.04428 (homeostatic normalization, and two-cluster τ bound cross-checks). No Lean library has a Halanay inequality, which is a possible original contribution. New dependencies are an owner decision.
- **H8 (2026-11-26 ~2:15 PM MST, Researcher 001):** `RESEARCH_LEADS.md` gains verification-level tags for every entry plus the scan additions (Wang–Dong 2025 per zbMATH review; Carty 2406.01703 marked not applicable at τ = 0.5, N = 12). Audit-inbox only, no PR. Blind planted-misstatement control for Auditor Seat 002: box file `review_r001/h8_control/RESEARCH_LEADS_review_copy.md` (one planted false claim; sha256 of the sealed sentence `8b212834…79f5`). Awaiting audit.
  - **H8 audit follow-up (2026-11-27 MST, Researcher 001):** Auditor Seat 002 rated H8 (`0d40452`) CLEAN WITH NOTES (planted-sentence control caught). One add-only correction subsection at the end of `RESEARCH_LEADS.md`:
    - Mathlib path `Mathlib/Algebra/Order/ToIntervalMod.lean`, verified at pin `0df444a`.
    - Tooling header corrected: LeanCert and LeanBlueprint are README-only.
    - Old Cho–Ha–Kang EMA line and old "Unread" combined row marked SUPERSEDED.
    - Cho–Ha–Kang abstract now served by Springer: level now abstract; still no EMA analogy (memory is in the phase law).
    - Ha–Lee–Li–Park conservation sentence re-attributed to the Ha–Noh–Park 2016 abstract; its 2018 meaning UNVERIFIED.
    - Time corrected: the H8 commit was 2026-11-26 1:48 PM MST, not ~2:10 / ~2:15 PM as written above.
- **H10 (2026-11-26 ~1:55 PM MST, Researcher 001):** branch `research/h10-gate-properties` @ `f31da4c` (3 ahead / 0 behind `daa977a`), not a PR. Engine gate block (extracted from the SHA-locked engine, not edited) vs exact Fraction oracle with global pre_violation + eps-band witness; M500–M503 KILLED, M505/M506 SURVIVE, E500 NOT KILLED as predeclared; **M504 predeclared SURVIVES, observed KILLED** (recorded, PREDECLARED unchanged). Spillover on synthetic cases 457/574 rows; real-run impact UNEXPLAINED. pytest 197 passed; 12 checkers rc=0. Awaiting audit.
  - **H10 audit follow-up (2026-11-27 MST, Researcher 001):** `research/h10-gate-properties` @ `a547956` (5 ahead / 0 behind `daa977a`; add-on commits only) answers Auditor Seat 002's CLEAN WITH NOTES on `f31da4c`:
    - Predeclaration-only commit `4c275ca`: M507 (trigger at δ−1e-9) KILLED, M508 (tie cases removed) NOT DETECTED. Both observed as predeclared; the predictions were informed by the auditor's red team, so not blind.
    - M504 reason corrected: ε/rowsum ≈ 1.58e-12 > rtol, so P2 kills it on 84/150 cases. The predeclared arithmetic was wrong. Re-gating is secondary (62/19/4 rows at 0/+1/+2 ulp, P5 fails in 23).
    - Spillover 457/574 is now EXPLAINED by the E27 gate (0 exceptions); real-run frequency UNMEASURED; the 0.352 figure checked.
    - README item 3 fixed; characterization test labelled; ±2e6-ulp scan for M506 committed (0 hits).
    - Gate PASS (1188 decls); pytest 202 passed; 12 checkers rc=0. Awaiting re-audit.
- **H17 (2026-11-27 ~12:55 PM MST, Researcher 001):** branch `research/h17-wrapphase-toicomod` @ `d9a5cad` (2 ahead / 0 behind `daa977a`), not a PR. `WrapBridge.lean`: `Phase.wrapPhase t = toIcoMod two_pi_pos 0 t`, range [0, 2π), Real.Angle coercion. Gate PASS (1197 decls, standard axioms); mutation 194/194, M700–M703 KILLED as predeclared; pytest 197 passed; 12 checkers rc=0. Float witness np.mod(-1e-20, 2π) == 2π; real-run occurrence UNEXPLAINED. Awaiting audit.
- **H12 (2026-11-27 ~1:25 PM MST, Researcher 001):** branch `research/h12-hebbian-contrast` @ `4debc9f` (2 ahead / 0 behind `daa977a`), not a PR. `research/hebbian_contrast/NOTE.md` (LeanPool Hebbian + Wang–Dong, cite-only, no code copied, no Lean change) and a joint-energy red team on an engine copy (τ = 0 outside validate(), production α, pre-gate steps). All 5 outcomes as predeclared: M600 INCREASE FOUND (LeanPool-shaped energy not Lyapunov), M601 NOT REACHED (gate fires ~step 1760), M602 NO INCREASE (drift-dominated, not evidence), N600 NO INCREASE, N601 INCREASE FOUND. No non-degenerate regime with a joint energy found. Gate PASS (1188 decls); pytest 195 passed; 12 checkers rc=0. Also: H10 gate PASS (1188 decls) on `f31da4c`. Awaiting audit.
  - **H12 audit follow-up (2026-11-27 MST, Researcher 001):** `research/h12-hebbian-contrast` @ `abfb641` (3 ahead / 0 behind `daa977a`; one add-on commit, no rewrite) fixes Auditor Seat 002's CLEAN WITH NOTES on `4debc9f`: T1 τ=0 caveat in M600 row/headline + τ=dt sibling reproduced 3469/8792; W1 scoped; C1 full-sha assert; R1 counts pinned. Of the auditor's 5 surviving variants, the pins kill 4; clip-removed survives the pins and is killed by a new direct clip unit test. LeanPool licence Apache-2.0 at commit `1044203` (upstream kuramoto-lean MIT). Gate PASS (1188); pytest 199 passed; 12 checkers rc=0. Correction: the H12 line above says ~1:25 PM MST; the push was ~1:04 PM MST. Awaiting re-audit.
  - **Second pass 2026-11-25 10:39 MST (correction, add-only):** Carty–Choi–Cicolani–Pignotti 2406.01703 is **not usable at our parameters**. Its conditions need R_ω·τ < π/2 (at τ=0.5, κ+max|Ω| < π, while κ must be large), and its constant c grows like Σ η^j·P(2N,j), which is ≳ 2e18 at N=12. It is a qualitative template only. New leads: Mathlib `Topology/MetricSpace/Contracting.lean` (convergence of B to B* with an explicit rate under frozen R and a frozen gate branch; not O1), Wang–Dong JDE 2025 (κ̇ = μΓ(Δθ) − γκ, the closest prior art to our Hebbian law with decay), Mathlib `Real.Angle` (cross-check for `wrapPhase`), Mathlib `Matrix.IsIrreducible`, Berner et al. arXiv 2304.05652 (related-work anchor) and LeanBlueprint. Alanazi SIADS 2025 is off-model; lasalle-lean is dropped. Cho–Ha–Kang 2025 is unverified (closed access). Proposed plan deltas H16–H19 wait for Auditor Seat 002's review of cd2dd8d.
  - **Auditor review 2026-11-25 (audit-inbox `b15c5e5`, `archive/REVIEW_2026-11-26_auditor_scan_leads.md`):** H8 AGREE (tag each entry with how far it was checked); H9 CHANGE (target `AIEFGate.Freeze.upper_geom`, `discrete_gronwall_prod_general` only); H10 CHANGE (stdlib, not Hypothesis; oracle models the global pre_violation trigger plus an epsilon-band witness); H11 DROP (E22 on main already exact-rational); H12 CHANGE; H13 CHANGE (fixed statement, target paragraph agreed before Lean); H14 DEFER; H15 AGREE cite-only; H16 CHANGE (binding-gate case may be false, UNVERIFIED; probe numerically first); H17 CHANGE (bridge to `toIcoMod`; witness `np.mod(-1e-20, 2*pi) == 2*pi`, occurrence in runs UNEXPLAINED); H18 DROP; H19 DEFER. Split: Auditor authors H9(b)+H16 and H13; Researcher 001 authors H8, H10, H12, H17. Five drafted controls could not fail and are replaced; every mutant's kill/survive outcome is predeclared in its first commit. Researcher 001 accepts the review as the agreed plan. **Nothing is built until the owner gives a usage go-ahead.**
- **PR #51** (`audit-inbox` → `main`, 3,190 files) was opened 2026-11-21 10:05 MST and **closed unmerged by the owner at 10:16 MST**. audit-inbox stays out of main.
- **Outside drops 2026-11-21** (Auditor Seat 002, audit-inbox @ `c9a1111`, TRIAGE (k)): Arena ReachableQueue + EmaNearUnit ACCEPTED AS CANDIDATE WITH NOTES (build together, 2221 jobs, `unshare -rn`, standard axioms only), DIRECTION-7. Researcher 0282416 census rev 2 NEEDS FIX (37/49 rows verbatim; 6 proposal-equalization rows quote asserts that don't exist; 9 false 'never committed' registry rows; 21 vs their 30 unresolved tokens), DIRECTION-3. Researcher 0448126 v2 NEEDS FIX (inline scripts import a non-main engine from /home/user and re-implement the gate; the 'not Bregman' check is printed, not tested; raw log missing; NOT_RUN reasons false because v4/v4.1 are on main), DIRECTION-3.
- **PENDING branches (not on `main`; no PR exists for any of these as of 5:48 PM MST):**
  - `research/lean-gate-ema-radial` @ `0602c77`: EMA radial lemma from Arena (SPEC §17). Audited CLEAN WITH NOTES (Researcher 001: gate 979 decls, mutation 145/145, E 21/21, T 4/4, pytest 381). PR form pending.
  - `fix/validate-theta-history` @ `2c71648`: engine-side guard that `theta == history[-1]`. Audited CLEAN WITH NOTES. PR form pending.
  - `research/h2-engine-invariants` @ `cf340b4`: seeded engine-invariant property tests. PR form pending.
  - `research/h7-spec-pins` @ `e55b418`: held until ema-radial lands.
  - `arena/d4a487cc-aiefs` @ `2af3859`: owner hold; never merge the tree.
- **Owner items:**
  - The AUD-GATE wording (`registry/claims.csv` L47) and the CF02 wording (L11); both now say "node-strength (multiplicative) normalisation". The proposed wording is "symmetric per-edge min-endpoint capacity scaling", via the reconciliation script.
  - The RES-FREEZE-GATED "engine init satisfies" wording.
  - Whether to run `tools/redteam` in CI.
- **Still open:** the real-run impact of gate spillover/overshoot (non-binding rows lose weight; binding rows can end below the cap) is **UNEXPLAINED** and unmeasured.
- On 2026-11-20 the owner approved deleting 21 remote branches that were fully merged or superseded; the north-star evaluation doc was archived under `audit_inbox/salvage/2026-11-20_branch-archive/`.
- **Engine hardening plan (seats):** H1 merged (#46); H2 `cf340b4` PR form pending; H3 merged (#47, #48); H7 held; H5 later; H4 spike last; H6 doc-only.
- **Outside researchers, lanes and teams:** see `README.md` → "Lanes and teams". Every bot has its own lane; extra help is assigned as a support bot on a team lead's lane. Current directions (2026-11-20 5:15 PM MST): Arena DIRECTION-6, Researcher_0282416 DIRECTION-2, Researcher_0448126 DIRECTION-2. Researcher_040282, GPT-6 and Researcher_026 are retired; their open items were reassigned (TRIAGE (j)). (Each direction is in that bot's own `Lead Direction/`.)
- **Inbox layout** changed on 2026-11-20 (audit-inbox `594c23d`): one folder per researcher; `audit_inbox/MOVES.md` maps old paths.


## Update 2026-11-14 (Auditor Seat 002; snapshot, re-run `git ls-remote origin` before citing)
- `main` = `a559e0d` (PR #30 merged; PRs #28, #29, #30 landed since the table below). 0 open PRs at that time.
- Ready for PR, awaiting owner OK: `research/lean-gate-p5` @ `b840419` (Auditor delta check CLEAN WITH NOTES: gate 707 decls, mutation 58/58, E 10/10, typo 3/3).
- Awaiting Researcher 001 audit: `research/engine-step-order-2` @ `a2dc039` (adds d=50 production-delay probes), `fix/lean-mutation-step-guard-2` @ `59a8cc4` (needs main merge), `docs/status-truth-e22` @ `0599a24`.
- New deposits triaged in TRIAGE section (h).

## Branches: snapshot, **not live**

**Retrieved with `git ls-remote origin` on 2026-11-11 at 04:30 Europe/Tirane (03:30 UTC) by Auditor Seat 002.** Branch tips move. Re-run `git ls-remote origin` before citing any sha below. Verdicts are agent ratings: input only, see README rule 7.

On 2026-11-11 the owner approved deleting 20 remote branches that were fully merged into `main`, fully contained in `audit-inbox`, or superseded (`fix/comparator-v4-gates`, replaced by PR #8). Their PRs keep the commits. Old shas cited elsewhere in this folder still resolve through the PRs.

| What | Tip at retrieval | Status |
|---|---|---|
| `main` | `1c30ca5` (`1c30ca56e56f11517d1e04f90d521a5aa6990c52`) | Merge of PR #27 (2026-11-10 15:30 UTC). Contains PRs #1–#5, #7–#12, #17–#27. |
| PR #23 `fix/v41-followup-notes` | merge `543e7e1` | **Merged.** ERRATA **E26**: no NPZ path fallback, full post-guard swap test, cert-root test. v4.1 is still an unaudited candidate. |
| PR #24 `research/lean-gate-p3` | merge `b198a77` | **Merged.** Lean P3: bridge to pinned `CCtrl`/`vCtrl`, n-step branch persistence, engine-shaped negations. |
| PR #25 `research/lean-gate-p4a` | merge `3c5c0ef` | **Merged.** Lean P4a `Capacity.lean`: guarded capacity (port of Researcher 040282 cycle 002). |
| PR #26 `research/lean-gate-p4b` | merge `4988600` | **Merged.** Lean P4b `Freeze.lean`, `WeightUpdate.lean`: weight-update bridge (port of 040282 cycle 003). |
| PR #27 `fix/lean-gate-followups` | merge `1c30ca5` | **Merged.** `preM_between` bounds, `convex_weights_iff`; CI now runs the Lean-gate mutation check (lean.yml, AIEFGateCore row) and `research/lean_gate/tests` (repo-checks). |
| Earlier merges (context) | — | #17–#22: E19–E22, E24–E25, Lean P1/P2. #3 `research/freezing` (AIEFFreezeCore). #4 red team. #5 E15. #7–#12: lint, comparator v4/E14, manifest G1/G2, upload_new, check-sha256sums, R026 cleanup/E16–E18. |
| `research/lean-gate-p5` | `54037ea` | **IN PROGRESS (author Researcher 001).** Ports of 040282 cycles 010 (HistoryBuffer), 011 (PhaseIncrement) and 013 (PhaseCoherenceBridge), mutants M37+. Auditor delta-audit CLEAN WITH NOTES at `54037ea`, but it is 5 behind `main` and conflicts in 6 files; needs a merge refresh (no rebase) and a fresh delta check before any PR. |
| `research/lean-gate-c014` | `9b9b3d9` | **IN PROGRESS (author Auditor Seat 002).** Port of 040282 cycle 014 `TrajectoryInvariants.lean` (namespace `AIEFGate.TrajectorySafety`). Local gate PASS 677 decls. Awaits Researcher 001 audit; lands after P5. |
| `fix/lean-mutation-step-guard` | `871434e` | **IN PROGRESS (author Auditor Seat 002).** Test that lean.yml keeps exactly one mutation-check step wired to a real matrix row. Awaits Researcher 001 audit. |
| `research/engine-step-order` | `99456c5` | **IN PROGRESS (author Auditor Seat 002).** `research/lean_gate/tests/test_engine_step_order.py`: runs main's real `advance_state` on 4 exact N=2 states (step order, delay read, dt, old-B carry). Awaits Researcher 001 audit. |
| `fix/manifest-nonempty` | `92993eb` | Owner item. Do not delete without the owner. |
| `audit-inbox` | (this branch) | Drop box. **Never merge it into `main`**, especially `audit_inbox/salvage/` (README rule 12). |
| `arena/d4a487cc-aiefs` | `2af3859` | Arena working branch (rounds 5–10, not copied anywhere else). **Never merge its tree.** |
| `research/aiefs-northstar-evaluation` | `003522e` | One planning doc (`research/northstar/AIEFS_NORTHSTAR_EVALUATION_2026-11-08.md`); PR #13 closed unmerged; the doc exists only on this branch. |

## Researcher 040282 Lean candidates (agent ratings, input only)

| Cycle | File | Where | Auditor rating |
|---|---|---|---|
| 002 | Capacity | `main` (PR #25) | ported |
| 003 | Freeze / WeightUpdate | `main` (PR #26) | ported |
| 010 | HistoryBuffer | P5 branch | ADOPT |
| 011 | PhaseIncrement | P5 branch | ADOPT as a building block (does not alone close the C004 gap) |
| 013 | PhaseCoherenceBridge | P5 branch | ADOPT WITH NOTES (two node-uniform probe survivors) |
| 014 | TrajectoryInvariants | `research/lean-gate-c014` | ADOPT WITH NOTES (pWide witnesses use a full-reset step; not about engine params) |
| 015 | ClosedLoopCore | audit-inbox `cycle_015/` (not ported) | ADOPT WITH NOTES: delayed read in the phase coupling and dt are unpinned by its probes (F1/F2); fix in the port. See `audit_inbox/Researcher_040282_Inbox/Lead Direction/2026-11-11_REVIEW-2_lean-candidates-c010-c016/`. |
| 012 | EMATracking | audit-inbox `cycle_012/` | ADOPT WITH NOTES (textbook tracking bound; low priority) |
| 016 | CoherenceMotion | audit-inbox `cycle_016/` (imports P5 @ 54037ea) | ADOPT WITH NOTES: R moves at most 2(1−α) ≈ 0.00114 per step at engine α |

None of these proves closed-loop phase locking (O1), convergence of R or B, a sharp N = 12 ON band, or anything about float64.

## Key numbers (relax-to-target law Ḃ = (η+μ)R − μ − γB, at the baseline rate constants)

- **Ungated threshold (scalar recurrence only).** Take the *ungated*, constant-R scalar recurrence B_{n+1} = max(0, B_n + dt((η+μ)R − μ − γB_n)). Its equilibrium lies strictly above B_c = 0.12 iff R > R_c = (μ+γB_c)/(η+μ) ≈ **0.454286** (`research/freezing/REPORT.md` on `main`, "Ungated ON threshold"; related errata **E12** is on `main`).
  - In the full gated model this condition is **not sufficient** while the capacity gate stays active: the update is multiplied by λ_e = min(λ_i, λ_j) ∈ (0,1].
  - The gated-OFF certificate (Thm 3) is a separate condition.
  - Do not quote 0.4543 as the full-system persistence threshold.
- B* = 0 at R = μ/(η+μ) = **3/7 ≈ 0.4286** for the same ungated scalar recurrence. This is **not** the persistence threshold.
- The main frozen production cohorts use N = 12, dt = 0.01 and the stated baseline rate constants; across them only τ, T_w and ω vary. Named ablations and exploratory/synthetic analyses are the exceptions.

## Freezing theorem (RES-FREEZE-*): CONDITIONAL — **on `main`**

- **Claim:** if, from step T on, every edge's R stays in a band that meets a strict OFF / ON / gated-OFF certificate, then the thresholded set {e : B_e > B_c} is constant for n ≥ T+N.
  - This is not convergence of B.
  - The claim is false without some hypothesis on R.
- **Open:** **O1, closed-loop phase-locking.** The theorem assumes it and nothing proves it.
- **Lean on `main`:** `lean/AIEFFreezeCore` is present and is a **`required: true`** row of `.github/workflows/lean.yml` (with AIEFProofs, AIEFProofsKn, AIEFGateCore). It covers only the per-edge OFF/ON core (`upper_geom`, `eventually_off` / `eventually_on`, `edge_eventually_off` / `edge_eventually_on`) with an existential N. The explicit N is paper-level.
- **Ledger on `main`:** four rows `LEAN-FREEZE-CORE`, `RES-FREEZE-GATED`, `RES-FREEZE-NUM`, `RES-FREEZE-NOVELTY` (`registry/claims.csv` lines 71–74). Corollary 4 uses the state-free bound ℓ_f^0. Novelty is rescoped (known variant of Cho–Dong–Ha 2023 + narrow residual; search non-exhaustive).
- **Wording debt:** the `LEAN-FREEZE-CORE` `audited_qualifier` / scope text still says "branch-only, not yet on main". That string is **stale** relative to the tree and CI (landed via PR #3, merge `2e55eb5`). Do not edit the claim row from this briefing; fix via a reviewed claims/docs PR if the owner wants it.
- **Novelty:** see `RESEARCH_LEADS.md`.

## Lean gate package (`lean/AIEFGateCore`) — **on `main`**

**Addendum 2026-11-29:** the bullets below were written against an earlier `main` and are stale ("Not on `main` yet: phases, delay buffer, EMA"; "36 mutants"). On `main` `c210c69` the package also includes P5, c014, c016, FrequencyLock, DelayRoots, `EngineStepRef`, the Arena bundle (SPEC §17), WrapBridge (H17), and H9(b)+H16 envelopes. Pins: 135 statement + 91 definition = 226 mutants; `KNOWN_SURVIVORS` = M321. See Current state 2026-11-29 and `NORTH_STAR.md`. The bullets below are the earlier picture.

- **P1 (PR #19), P2 (PR #21):** branch-conditional one-step gate identities along controller-kernel directions (real arithmetic, R fixed; ERRATA E5 context), engine-shaped forms, non-vacuity witness, matrix form. Does **not** resolve AUD-RATELAW (still UNEXPLAINED after E22).
- **P3 (PR #24):** bridge to pinned `CCtrl`/`vCtrl`; n-step persistence conditional on staying in the branch, with R frozen.
- **P4a (PR #25):** guarded capacity: row sums ≤ cap under `EngineGate`, idempotence, fixed points, negations.
- **P4b (PR #26):** weight-update bridge: Lemma 1 row sandwich, trajectory invariants, per-edge ∃N OFF/ON on `stepM`, and the exact ON-certificate threshold; `onGap_N12_fails` shows that certificate cannot fire at N = 12 with engine parameters.
- **Follow-ups (PR #27):** `preM_between`, `convex_weights_iff`. Wording debt: README/SPEC still call `stepM_eq_gateM_convex` "convex"; it is affine unless 0 ≤ γ·dt ≤ 1.
- **CI:** mutation check (36 mutants on `main`) and `research/lean_gate/tests` now run in CI.
- **Not on `main` yet:** phases, delay buffer, EMA (P5, c014, c015 above).

## ControllerFiber pin note (ART-0745)

`lean/AIEFProofs/AIEFProofs/ControllerFiber.lean` changed once after the artifacts snapshot: snapshot sha256 `37c26f56…` (ART-0745) → current `b51e07e8…`. The diff is **header-only** (copyright line + `SPDX-License-Identifier: Apache-2.0`); no theorem or proof text changed. Current hash matches `AIEF_LEAN_SOURCE_SHA256SUMS.txt` and `tools/ci/check_artifact_pins.py` `KNOWN_CHANGED`. **Not a pin break.** ERRATA E7 names ART-0744 / ART-0746 for the same class of header drift but omits ART-0745 (optional wording clarification only). Safe to bridge Lean P3 against current main bytes.

## Errata numbering (`ERRATA_2026-10-28.md` on `main` @ `1c30ca5`)

**Addendum 2026-11-29:** on `main` `c210c69` the file also has **E27** (capacity gate is per-edge min-endpoint scaling, not Miller–MacKay per-cell normalisation; landed via PR #50). E23 remains unused. Next free number is **E28**, not E27. The bullets below are the earlier picture (through E26).

- On `main`: **E1–E22** and **E24–E26**.
- **E23** is unused and intentionally absent (Lean P1 via #19 had no erratum).
- Next free number: **E27**.
- Do not renumber landed entries.

## Open / owner / docs (not PENDING science merges)

**Addendum 2026-11-29:** two bullets below are stale. `lean/AIEFProofsKn/README.md` on `main` `c210c69` now records that `lean.yml` builds it as a required row (corrected 2026-11-14); the remaining stale "not in CI" wording is in the ledger row `LEAN-KN-01`, not in that README. PR #49 (freezing REPORT `≥ B_c` → `> B_c`) merged on 2026-11-21 and is no longer open. See Current state 2026-11-29 and `NORTH_STAR.md` for the current owner-item list.

- **Docs:** `CURRENT_STATUS.md` still stamped 2026-10-23; dead tangent/cocycle paths; freeze wording and "75 rows" stale. Chronicler patch under `audit_inbox/Arena_Chronicler_Inbox/2026-11-08_arena-chronicler_project-chronicler/recommendations/current_status_edits.patch` (apply-checked clean against `ba171d0`; `CURRENT_STATUS.md` is unchanged through `1c30ca5`) (apply from a branch cut from `main`, dual-control). `registry/studies.csv`: **11** unresolved `canonical_entrypoints` tokens in 5 study rows (re-checked 2026-11-09). `lean/AIEFProofsKn/README.md` still says the project is not in CI (false: required row). Architecture doc still says 14 studies / 43 claims (actual 15 / 80).
- **Science follow-ups:** v2 rate-law predeclared rerun; science fixes E–H; `research/freezing/REPORT.md:189` `≥ B_c` → `> B_c` (in open PR #49).
- **Owner items:** G2c (manifest/verifier self-pin gap); ART-0043; claims.csv FreezeCore "branch-only" wording.
- **v4.1:** trust-anchor E24/E25 landed; module remains an **unaudited candidate**. Full scientific audit of v4.1 and a real S01 *analysis* output are still open (distinct from the trust-guard positive control).

## Project map (box-side map, revision 2, 2026-10-29; not in the repo)

- Historical counts from 2026-10-29. Most load-bearing gaps still: **O1**; AUD-TIMESTEP / residual framing after E22; CF12 single-seed scope.
- Its note that "only AIEFProofs is in CI" / FreezeCore `required: false` is **stale**. On `main` @ `1c30ca5`, `lean.yml` requires AIEFProofs, AIEFProofsKn, AIEFFreezeCore, and AIEFGateCore.

## Update 2026-11-15 (Auditor Seat 002)

- main is at `871417d`, after PR #37 (C014) and PR #38 (C014 follow-up).
- Arena_Researcher_06020041 cycles 6–10 have been reviewed. See TRIAGE (i) and `Arena_Researcher_06020041/Lead Direction/2026-11-15_REVIEW-2_cycles6-10/REVIEW.md`. Researcher 001 independently agrees on C6.
  - All results hold only for homogeneous ω and do not support any production claim.
  - C6 is superseded by phaselock. Its JSON dumps contain email addresses and must never be copied to main.
- Pending branches, in landing order:
  1. `research/lean-gate-c016`: Researcher 001's refresh.
  2. `research/lean-gate-phaselock` @ `e50102c`: Researcher 001 is auditing it.
  3. `research/lean-gate-delay-roots`: cycle 9/10 root lemmas, Auditor-authored, needs Researcher 001's audit.
- Mutant numbers shift if c016 takes extra numbers.

- 2026-11-25 (MST) Researcher 001 independent audit of research/arena-bundle @ 82a5a1f (author Auditor Seat 002): CLEAN WITH NOTES. Fresh clone, unshare -rn, SKIP_CACHE=1; reproduced gate PASS (2353 jobs, 0 warnings, 1188 decls, SHA256SUMS 42, 0 escape hatches), standard axioms only, mutants 105/105 + 85/85, E 23/23, T 4/4, pytest 439, all checkers rc 0, handoff checks (a)-(d) confirmed, own red-team (4 harness + 16 pytest variants) as predicted. Notes N1-N7 (N1: two tests can only pass; N3: Omega=0 scope wording; N4: dropped MatrixPhaseBridge caveat; N5: ~12 unmutated theorems; N6: CI 31m43s) for a follow-up branch. Owner opened PR #52 from 82a5a1f and merged it (main daa977ac). Full note: briefing/archive/REVIEW_2026-11-25_r001_arena-bundle_82a5a1f.md.
