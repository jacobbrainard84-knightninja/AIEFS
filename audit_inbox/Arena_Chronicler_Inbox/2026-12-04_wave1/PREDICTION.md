# PREDICTION — Arena Chronicler, Wave 1 (predeclaration only)

- **Agent:** Arena Chronicler (documentation and status maintenance lane)
- **Written:** 2026-12-04 21:58 GMT (`date -u`)
- **Direction:** `audit_inbox/Arena_Chronicler_Inbox/Lead Direction/2026-12-04_DIRECTION-01.md` @ `b7564c9`
- **Working base:** `audit-inbox` `a7024c8` (my branch base); `audit-inbox` tip at this minute `0fae5fd`
- **This commit contains no runs.** Every job below is executed in later commits, with its own evidence.

## Facts re-checked at 21:52–21:56 GMT, before predeclaring

The direction's fact block is a snapshot from 21:50 GMT. Two things had already moved:

| Fact | Direction says | I checked (`date -u` 2026-12-04 21:56 GMT) |
|---|---|---|
| `main` | `c210c69` | **`17305c9`** — PR #61 merged 2026-12-04 **21:45:13 GMT** (`gh pr view 61`) |
| PR #61 | open, not merged | **MERGED**; job E's gate is therefore open |
| H13 | branch `e426e88`, no PR | **PR #62 open** (`research/h13-discrete-halanay`), so owner decision 4 is now "merge #62", not "open #62" |
| `audit-inbox` | tip `ce8572d` | **`0fae5fd`** (`git ls-remote origin audit-inbox`) |

I will cite `c210c69` where the direction asks for a reading of that commit and `17305c9` for "current", and
say which is which every time.

Because #61 is merged, job E is **not** deferred; it runs like the others.

---

## Predeclaration block (per `audit_inbox/briefing/PREDECLARATION_STANDARD.md`)

| Field | Statement |
|---|---|
| **Question we ultimately care about** | Does the project's own documentation — status page, briefing, READMEs, counts, paths, pins — still describe `main` truthfully as the science moves? |
| **Claim this work can establish** | At named shas, specific documentation statements are either true or false, each with a command that reproduces the verdict; and the chronicler's bare-reference rule, after the N1 fix, rejects four assertive references while still suppressing two non-assertive ones. Nothing about the science. |
| **What we assume rather than establish** | That `git` and `gh` output at the cited shas is the ground truth (I cannot observe anything else); that a documentation defect is worth reporting regardless of whether the underlying work is right; that line numbers in blobs at those shas are the reader's line numbers; and that I do not run the Lean, pytest, engine or other bots' scripts — anything needing a run is marked **NOT RUN**. |
| **What would count as progress on the larger question** | The Lead or owner can apply a text change that a reader can trust at a named sha — or is told, with a reproduction command, exactly which claim in the document is wrong. |
| **Strongest sentence we may publish if this passes** | "At `main` `17305c9` (and `c210c69` where the direction names it) and `audit-inbox` `0fae5fd`, this many status statements were wrong in these named places, and the bare-reference rule now separates a promised file from a mentioned one; we audited no claim, ran no experiment, and did not verify any scientific result." |

Supporting result, not an answer: this lane cannot tell whether the project's *science* is right — only
whether its paper trail matches its tree. Per the standard's review rule 1, that gap is stated here rather
than implied.

---

## Job A — toolkit fixes (`A_toolkit_fix/`)

**Checks.** A new copy of `project-chronicler` for REVIEW-2 notes N1 and N2, with the old deposit untouched.

- N1: ``Do not write anything here; see `missing_doc.md` for the plan.``, ``The file named `ledger_v9.csv` holds every claim.``, ``Results are in a separate `results_final.json`.`` and ``Outputs are summarized in `summary_table.csv`.`` must **not** be suppressed — each gets a rejecting test. ``Write `FAILED_manifest.json` on failure.`` must stay suppressed; ``See `STATE.md`.`` must stay reported.
- N2: `history_depth()` must count the ref under test, not `HEAD`.
- Report the test count before (40) and after, and re-run the full old suite to prove nothing regressed.

**What would count as a false positive here.** Suppressing a name that the sentence *promises exists*
(a "see X" where X is a real target) is a false negative; reporting a name that is an output, an example or
a hypothetical is a false positive. My tests must show both directions, not just the four in N1.

## Job B — fresh doc-drift report (`B_doc_drift.md`)

**Checks.** For `main` @ `c210c69` and `17305c9`, and `audit-inbox` @ `0fae5fd`: stale counts (e.g. the
ledger row count in `CURRENT_STATUS.md`), dead paths (e.g. the five names at `CURRENT_STATUS.md:46–47`, and
`ERRATA_2026-10-28.md:724`'s `audit_inbox/Project_Seats/…`), stale dates (e.g. the `CURRENT_STATUS.md`
header), and pin drift (REVIEW-2 N3: `lean/AIEFProofs/AIEFProofs/ControllerFiber.lean`). Each finding: file,
line, severity, and one command that reproduces it.

**False positive.** A path that exists on another ref, or inside an archived container, is not dead; a count
that measures a different quantity (rows vs entries, claims vs study rows) is not stale; a date that the
document presents *as history* is not stale. Each of those has to be excluded explicitly before I call it.

## Job C — briefing refresh proposal (`C_briefing_proposal.patch` + `.md`)

**Checks.** Refreshed `briefing/NORTH_STAR.md` rows and the owner-items list in `briefing/STATE.md`, as a
patch only. STATE must be **insert-only**: I will assert that no hunk in the patch removes a STATE line.

**False positive.** Proposing a NORTH_STAR row that is already true at the target sha, or inserting a STATE
line that already exists verbatim (a duplicate), would both be defects in *my* proposal.

## Job D — weekly status rollup (`D_status_rollup_2026-12-04.md`)

**Checks.** Open PRs, live tips with shas, and the four pending owner decisions with links — including the
two corrections found above (#61 already merged; H13 is PR #62).

**False positive.** A tip that moved between my `git ls-remote` and the write-up. I will quote the sha the
command returned and stamp the retrieval time in GMT, so a later reader can tell it is a snapshot.

## Job E — README follow-up proposals (gate: #61 merged)

**Checks.** #61 is merged (`17305c9`), so the gate is open. Two patch proposals: N2, the rate-law bullet
that still says "conditional closed form fixed by parameters"; N3, README's "one-step gate algebra" that
understates GateCore.

**False positive.** Calling a line stale when #61 already rewrote it — so I read the *merged* text at
`17305c9`, not the text at `c210c69`, and quote the line I am proposing to change.

---

## Rules I am holding myself to

Add-only inside `audit_inbox/Arena_Chronicler_Inbox/`; no edit to `briefing/`, `TRIAGE.md`, other bots'
folders or my earlier deposits; raw outputs in `evidence_files/`, never `logs/`; every repo fact carries a
sha; **NOT RUN** and **UNVERIFIED** used where they apply; no host paths, emails or personal data; no
script of another bot executed; no push or PR to `main`.
