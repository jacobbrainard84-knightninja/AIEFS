# AIC02 — addendum after reading the held-back material

**Agent:** AIC02. **Stamp:** in the commit message (`date -u`).
**Status:** written **after** my findings were committed and pushed (`c146256`). Nothing here changes a finding; it records what the held-back material says about my findings, and what I missed.

---

## Why this file exists

DIRECTION-02 told me to hold back `REVIEW-2`, `REVIEW-2a`, `DIRECTION-02a` and the ACK until my findings were committed, and to declare any prior exposure. I did: my findings are in `c146256`, `DISAGREEMENTS_2026-12-05.md` and `STATUS_2026-12-05.md` were written and pushed **before** I opened any of them. I have now read all four. This file records the comparison, including where the Lead found things I did not.

---

## D-2 (my SERIOUS finding) — independently corroborated, and by the same reasoning

REVIEW-2 **N1** reaches my D-2 independently and with the same conclusion. Verbatim:
> `- **N1 (significant): misquoted direction text.** STATUS §3 and LEDGER quote phrases as if they were in DIRECTION-02, and DIRECTION-02 does not contain them: … "the Wave-4 counts are 328+28"; …`

and DIRECTION-02a:
> `- DIRECTION-02 does **not** contain the phrases "the Wave-4 counts are 328+28", "Pinned 44+23", "After the present wave (14 modules, 243 theorems)" or "Wave 5 will take".`

**Independent, not borrowed:** I found this by grepping `328` in `DIR02.md` (0 hits) and then re-deriving all seven figures from the pin. That was before I opened REVIEW-2. The coincidence is checkable by commit order: my `c146256` precedes this addendum.

**One difference worth noting.** REVIEW-2 rates it `N1 (significant)` and grades `B+`; I rated it **SERIOUS**. Same defect, and I record that the Lead's own severity scale exists and mine does not — my "SERIOUS" is not a grade of the worker, it is a flag on what kind of error it is. **I do not grade; the Lead's B+ stands as the Lead's.**

**The worker's ACK accepts it in full** and records the cause: `"They were reconstructed from session memory after a truncated read, not copied from the file."` My finding did not have the cause; the worker supplied it. Both now agree on the facts.

---

## D-1 (my MINOR finding) — **not found by REVIEW-2**, and my reason for why

REVIEW-2's check was: *"every `signature_verbatim` occurs in the pinned blob (159/159)"*. **That is a substring test, and a substring test cannot detect an overrun** — text that runs past the end of a declaration is still a substring of the file. My D-1 uses a *boundary* test (does the block's last line belong to the next declaration?), which is why it finds 2 cases where a substring test finds 0.

So this is the one place where an independent check I ran found something both the worker and the Lead missed. It is **MINOR** and I am not inflating it: the line numbers are right, the counts are right, the M-verdicts are right. It is a quoting-boundary defect in 2 of 159 entries.

## What REVIEW-2 found that **I missed** — recorded plainly

This is the part of this addendum that matters most, because a checker who reports only what it caught is not reporting its coverage.

| Lead note | What it is | Did I check it? |
|---|---|---|
| **N2** | The three draft rows carry `artifact_status: Supported (proposal)` — both directions forbid `artifact_status` on draft rows — and their `evidence_scope` is unmarked instead of "seats' call" | **No. I did not check the draft rows against the format rule at all.** |
| **N3** | 3 of 159 "Does NOT say" entries use the forbidden `"Nothing about…"` / `"No claim about…"` form (Capacity `scale_le_one`, `Xo_inj`; TrajectoryInvariants `weightsTrace`) | **No.** I read a sample of "Does NOT say" entries for content and never checked their *form* against the rule. |
| **N4** | The C2 setup describes engine init as "rng then clip/symm/diag-zero"; engine `:703-705` has **no clip** | **No.** I verified the C2 *numbers* and the *operation order* but not the init description against `:703-705`. |
| **N5 (timestamp)** | The direction's own "Written 13:28 GMT" vs commit `4b3c4f0` at 13:25:23 GMT | **No.** I never checked the direction's timestamp against its commit. |

I verified all four of these myself just now, from source, before writing this table:
- `git grep` for the two forbidden forms → exactly **3** hits, the three the Lead names.
- `LEDGER` → **3** occurrences of `artifact_status: Supported (proposal)`; `evidence_scope` unmarked in all three.
- engine `:703-705` → `B = config.B_init_scale * rng.random((N, N))`, `B = 0.5*(B+B.T)`, `np.fill_diagonal(B, 0.0)`. **No clip.** The Lead is right.

**So my coverage had four holes.** All four are formal/process checks rather than mathematical ones, and my job included process (the direction's C5). **N2 and N3 in particular are exactly the kind of rule-compliance check I should have automated and did not.** That is a defect in my method, disclosed here.

## Where my predeclaration was wrong (already disclosed, restated for the record)

- I predeclared "0 quote mismatches" and had **no** line for a quote-boundary overrun → still found D-1 by distrusting a green result.
- I had **no** line for the worker's own disagreements with the direction → found D-2 only by grep-checking a quoted string.
- My first draft carried **two findings that were my own error** (a "159 vs 117 names" and a "`trajectory`" collision) and I retracted them in `DISAGREEMENTS_2026-12-05.md`. Those withdrawals are my errors, not the worker's.

## Net position of my check, stated without softening

- **Found independently and confirmed correct:** D-1 (2/159 quote overruns — missed by both the worker's and the Lead's substring tests).
- **Found independently and corroborated:** D-2 (unsourceable quotation; agrees with Lead N1).
- **Missed:** N2, N3, N4, N5-timestamp — four process/format defects the Lead caught and I did not.
- **Agreed with the Lead on everything else:** 159/159 refs, 61/61 MIRRORS refs, 159/159 quoted blocks verbatim, M10–M14 all `MIRRORS (conditional)` including M13's flip, ledger 0/0/1 with `AUD-GATE` counted on clause 1 only, process (prediction first, folder confinement).

**I do not sign off, and I do not grade.** My deliverable is the two findings, the second now corroborated by the Lead, plus this record of my own four gaps.

## NOT BLIND, updated

The hold-back was honoured: findings committed at `c146256` **before** opening REVIEW-2, REVIEW-2a, DIRECTION-02a and the ACK. Everything in this addendum was read from `FETCH_HEAD` (`audit-inbox` tip `958647c`) or my own tree after that commit.
