# (c) `LEAN-KN-01`: "not audited" versus a cited audit — **UNEXPLAINED as worded**

- **Subject:** `main` `2c4a460`: `registry/claims.csv` row `LEAN-KN-01`; `lean/AIEFProofsKn/README.md` L5 and L33;
  PR #1 comment 6536420905; commits `0c8cad0`, `893e0b6`.
- **Status handed over by the Lead:** UNEXPLAINED until shown how the two fit. **It is still UNEXPLAINED at the end of
  this file** — I can show a reading under which they fit and a reading under which they do not, and nothing currently
  written on `main` says which reading is meant. §7 states both readings; §8 proposes wording that is true under both.
- **Not run:** nothing was built or executed. `gh api` reads only.
- **Not decided:** which reading is correct. That is the seats'/owner's call (§9).

## 1. What the ledger says (verbatim, `2c4a460`)

`LEAN-KN-01`, the fields that bear on audit status:

| Field | Value |
|---|---|
| `audited_status` | `Supported` |
| **`audited_qualifier`** | "machine-checked; check_lean_kn.sh 7/7 PASS locally 2026-10-29; **not audited**" |
| `audit_source` | "not from audit rounds 1-4; research branch research/lean-kn 2026-10-29; CURRENT_STATUS.md proposed formal-math step (a)" |
| `supporting_artifacts` | six paths, including `KernelDimFormula.lean` (added by PR #68, item 5) |

Note what the comment does **not** disturb: `audit_source`'s "not from audit rounds 1-4" stays true — the comment is
not one of rounds 1–4. Only the three trailing words of `audited_qualifier` are in question.

## 2. What the README says (verbatim, `2c4a460`)

- **L5:** "Research branch `research/lean-kn`, 2026-10-29. **Not audited.** Ledger row `LEAN-KN-01`; errata
  `ERRATA_2026-10-28.md` E11."
- **L33** (the `finrank_ker_inc_eq_half` row of the theorem table): "… module `KernelDimFormula`, added 2026-10-29 by
  the AIEFS merge-prep agent, not by Researcher 001; **audited by Researcher 001 at 893e0b6, verdict SOUND, in PR #1
  … comment 6536420905, 2026-10-30 20:22 EDT**".
- **L72-77** add a third, different sense of the word: "an axiom audit of every declaration in `AIEFProofsKn.*`
  modules (allowed: `propext`, `Classical.choice`, `Quot.sound`)"; "Local result (2026-10-29, `SKIP_CACHE=1`): 7/7
  PASS, 1,879 build jobs, 0 warnings, **52 declarations audited**, standard axioms only." That is the **script's**
  automated axiom audit, not a reviewer. The README therefore uses "audited" in two senses, one line apart from L5.
- **`KernelDimFormula.lean:12-13`** carries the request that produced the audit: "Added 2026-10-29 by the AIEFS
  merge-prep agent (review r026), **not by Researcher 001**; for Researcher 001 / an auditor to check."

## 3. The comment itself (fetched read-only)

`gh api repos/:owner/:repo/issues/comments/6536420905`:

| Property | Value |
|---|---|
| id | `6536420905` |
| URL | `…/pull/1#issuecomment-6536420905` |
| **author login** | **`jacobbrainard84-knightninja`** — the owner's account |
| created | **2026-10-31T00:22:17Z** (= 2026-10-30 20:22 EDT, matching L33) |
| length | 1,499 bytes |

Header, verbatim: "**Researcher 001 audit of 0c8cad0 (KernelDimFormula, dim ker = n(n-3)/2): SOUND.** Audit comment
only, not an approval; merging is the owner's call." Then: "Checked at round5 head 893e0b6 (the file is unchanged
since 0c8cad0; only check_lean_kn.sh's mode changed)".

Body sections: **Math** (2·C(n,2) = n(n−1) ⇒ 2(C(n,2) − n) = n(n−3), exactness of the ℕ floor division, the `3 ≤ n`
guards, the `n < 3` docstring note); **Build** ("compiled independently against a project with identical pins
(CompleteGraphKn 56547e74…, IncMatrixRank 1d610de8…, CompleteGraphRightInverse 85f1d119…, lake-manifest 3c274000…):
exit 0, no warnings, no `sorry`/`admit`/`axiom`"); **Axioms** (`finrank_ker_inc_eq_half` and `choose_two_sub_eq` only
`[propext, Classical.choice, Quot.sound]`); **Pins** (`sha256sum -c AIEF_LEAN_KN_SOURCE_SHA256SUMS.txt` at 893e0b6:
all 9 files OK); **Ledger** ("LEAN-KN-01's `= n(n−3)/2` wording is now formally covered … The row's evidence pointer
can cite `finrank_ker_inc_eq_half` in a later ledger update. **Not blocking.**"); and a closing line: "Authorship is
correctly labeled as the merge-prep agent, not Researcher 001, so this is an independent check."

**Attribution caveat, recorded because it is load-bearing.** The comment is posted under the **owner's** GitHub
account; "Researcher 001" appears only in the body. Two independent records say the same thing:
`audit_inbox/Project_Seats/2026-11-08_auditor-seat-002_workspace-notes/AUDIT_REDTEAM_a614451.md` — "Every PR and
comment is posted by the owner account, so GitHub cannot confirm which seat wrote what; the comment body's
self-label is the only evidence"; and Researcher 001's own check `4ac1d40`. So "audited by Researcher 001" is true if
and only if the body's self-label is accepted, and no ledger field or README line says so.

## 4. What it audited, and what it did not (answers (c)(1))

**Audited (statement-level verdict SOUND):** `KernelDimFormula`'s three declarations
`two_mul_choose_two_sub`, `choose_two_sub_eq`, `finrank_ker_inc_eq_half`, at `0c8cad0`, checked at head `893e0b6`.

**Touched but not audited:** the other three modules — `CompleteGraphKn`, `IncMatrixRank`,
`CompleteGraphRightInverse`. The comment names them **only as pinned hashes in an independent build**; it makes no
statement about their statements or proofs.

**Not mentioned at all:** every other declaration in the project, including the 12-node case
(`finrank_ker_K12_eq_54`) and the K3–K6 recoveries. No whole-project audit, and the comment says twice that it is not
an approval.

## 5. Other audits of the four modules — none found (answers (c)(2))

Scopes, written out:

| Scope | Command | Result |
|---|---|---|
| S1 tracked tree at `2c4a460` | `git grep -l <module>` | 10/9/8/7 files name `CompleteGraphKn`/`IncMatrixRank`/`CompleteGraphRightInverse`/`KernelDimFormula`; the only audit **verdict** is README L33's — the rest are source, SHA256SUMS, `artifacts_current.csv`, `claims.csv`, the reconciliation script, `ERRATA`, `WORDING_CHANGES` |
| S1b `AI Agent Audits/` at `2c4a460` (148 files) | `git grep -l -i "AIEFProofsKn\|lean-kn"` | **no files** |
| S2 `audit_inbox/` at `4ac1d40` | `git grep -l` | 308 files mention `AIEFProofsKn`, 99 `KernelDimFormula`, 15 `893e0b6`, 14 `6536420905`; the files that pair a Kn module with a verdict word are **copies of this same comment** (`Project_Seats/2026-10-31_grok-bot_merged-branch-salvage.md`, `…/BRANCH_DEEP_SEARCH.md`, and copies of those under `Researcher_040282_Inbox/…`), the Lead's own DIRECTION/REVIEW files, and copies of `claims.csv` |

**No second audit verdict on any `AIEFProofsKn` module exists in either scope.** That is an absence with its scope
stated, not a proof that none was ever written elsewhere (e.g. in a private comment on another repository).

Two of the `audit_inbox` records are worth naming because they independently confirm the state at the time: the
Grok Bot salvage doc (2026-10-31) says "Main's `lean/AIEFProofsKn/README.md` line 33 still says `KernelDimFormula` is
'pending their audit'. That audit was posted in PR #1 (verdict SOUND)", and `BRANCH_DEEP_SEARCH.md` repeats it. So the
repository knew the comment existed and knew the README still said "pending" — and the README was subsequently
updated, in one place only (§6).

## 6. Dates: which text is older than which (answers (c)(3))

| Event | Ref | Time (GMT) |
|---|---|---|
| `KernelDimFormula` added, "for … an auditor to check" | `0c8cad0` | 2026-10-30 00:20:39 |
| **"not audited" first written into `claims.csv`** | `a7d7e3d` ("merge-prep (1/25): registry") | **2026-10-29 00:12:22** |
| re-touched | `5b8a8ee`, `8e5e212` | 2026-10-29 11:09:31, 23:09:40 |
| **the audit comment is posted** | `6536420905` | **2026-10-31 00:22:17** |
| PR #1 merges: `claims.csv` and Kn README L5 land on `main` | `ddc9f46` | 2026-10-31 01:38:00 |
| **L33 rewritten from "pending their audit" to the audit cite** | `c0e05ee` ("R026 cleanup … Kn README audit cite") | **2026-10-31 17:10:29** |

So the sequence is unambiguous:

1. "not audited" was authored **~48 hours before** the audit comment, on the set-up branch.
2. It landed on `main` **76 minutes after** the comment.
3. The same README's L33 was deliberately changed to cite the audit **17 hours after** the comment — by a commit whose
   own subject says "Kn README audit cite".
4. **L5 in that same file was not changed**, and `claims.csv`'s `audited_qualifier` was not changed.

Statement (c)(3) therefore answers: **the ledger text is older than the comment** (authored 2026-10-29), and the
comment contradicts **only** the trailing "not audited" of `audited_qualifier` — not `audited_status`, not
`evidence_scope`, and not `audit_source`. In the README, the comment contradicts **L5** directly, and L33 is the
sentence that was corrected.

One thing I cannot date: whether the words "not audited" in the 2026-10-29 file were typed before or after
2026-10-31 00:22:17 GMT **in the author's head**. Git proves only that they were first committed on 2026-10-29. The
merge that carried them came later, which is where a careless reading would put them "after the audit" — they are not.

## 7. The two readings (neither adopted)

**(i) "not audited" = no whole-project audit and no approval.** Under this reading both texts are true: the comment
covers one module of four, explicitly says "Audit comment only, not an approval", and the ledger's `audited_status`
remains `Supported` with `audit_source` unchanged. The two fit, and the defect is that **neither text states its
scope** — L5 sits one page above L33 and reads as if the project had no audit at all.

**(ii) "not audited" = no module of this project has been audited.** Under this reading the two do **not** fit: L33
records an audit of `KernelDimFormula` with a verdict, date, commit and comment id, and `c0e05ee` made that change
deliberately after the comment.

**Why this is still UNEXPLAINED as worded.** Nothing in `claims.csv` or at L5 says "as a whole", "no approval", or "one
module only". A reader who takes the words at face value gets reading (ii); a reader who knows the history supplies
reading (i). The pair fits only if the reader is told which — and the repository does not tell them. Explaining a
contradiction is not the same as the documents being consistent.

## 8. Proposed wording — true under **both** readings

**`audited_qualifier` (proposal, for the seats to apply through
`registry/reconciliation/build_claims_reconciliation.py`):**

> "machine-checked; check_lean_kn.sh 7/7 PASS locally 2026-10-29; audited at module level only — `KernelDimFormula`
> audited SOUND by Researcher 001 at `0c8cad0` (head `893e0b6`), PR #1 comment 6536420905, 2026-10-30 20:22 EDT,
> posted under the owner's account with the seat named in the body; that comment is an audit comment, not an
> approval; no audit verdict covers the other three modules or the rest of the project"

**`lean/AIEFProofsKn/README.md` L5 (proposal):**

> "Research branch `research/lean-kn`, 2026-10-29. **Audited in one module only:** `KernelDimFormula` (SOUND, PR #1
> comment 6536420905, 2026-10-30 20:22 EDT — an audit comment, not an approval); there is no whole-project audit and
> the other three modules are not audited. Ledger row `LEAN-KN-01`; errata `ERRATA_2026-10-28.md` E11. See the
> `KernelDimFormula` row below."

Both are true under reading (i) (they say "no whole-project audit") and under reading (ii) (they say a module *was*
audited). Neither claims an approval, neither claims the other three modules were reviewed, and both name the
attribution basis.

## 9. Who should choose

- **The ledger string:** the seats only — `registry/` changes go through
  `registry/reconciliation/build_claims_reconciliation.py` and are run by Auditor Seat 002 / Researcher 001. I never
  edit `registry/`.
- **The README line:** a docs change that the seats own in practice, since the audit-status language is theirs; the
  owner approves the merge.
- **The reading, if the seats prefer not to change either string:** it can be closed by one sentence somewhere
  authoritative ("audit status is per module; no whole-project audit exists"), which is cheaper than two edits but
  puts the burden on every future reader. That is a judgment call, not a finding.

## 10. Red team on the proposals

- *Do they survive reading (i)?* Yes — each says both "one module audited" and "no whole-project audit".
- *Do they survive reading (ii)?* Yes — each says a module was audited, with verdict, ref and id.
- *Do they overclaim?* They say "audited SOUND by Researcher 001" — which rests on the body's self-label. Both
  proposals therefore name the posting account in the ledger version; the README version compresses it and relies on
  L33's full citation. If the Lead wants the attribution caveat in the README too, add "posted under the owner's
  account".
- *Do they contradict `main` elsewhere?* No: `audit_source` ("not from audit rounds 1-4") stays true; `audited_status`
  (`Supported`) is untouched; `KernelDimFormula.lean`'s own docstring says "for Researcher 001 / an auditor to check",
  which the proposal answers rather than contradicts.
- *Does the proposal make any promotion?* No. Neither raises `audited_status`, changes `evidence_scope`, or proposes a
  registry verdict; both only describe who checked what.
