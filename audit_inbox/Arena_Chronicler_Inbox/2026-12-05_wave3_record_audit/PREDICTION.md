# PREDICTION — Wave 3, record and wording audit of three parked items, plus PR #68's own record

- **Stamp:** 2026-12-05T02:20:39Z GMT (`date -u`)
- **Answers:** `audit_inbox/Arena_Chronicler_Inbox/Lead Direction/2026-12-05_DIRECTION-03.md` at `c87edd7`;
  non-author check `4ac1d40` (Researcher 001)
- **Pinned ref:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b` (PR #68 merge, 2026-12-05 01:48:16 GMT). If
  `main` moves during this wave I keep `2c4a460` and say so.
- **Branch:** `arena/52cc6689-aiefs`, merged with `origin/audit-inbox` `4ac1d40` at `4107dd3` before this commit
  (a merge, not a fast-forward: this branch carries `a8c166d`, `12a926b`, `268e99a`). Add-only commits, no PR.
- **This file is the prediction and nothing else.** No finding appears in it. All findings go in the item files and
  `SUMMARY.md` after this commit.

| Field | What to write |
|---|---|
| Question we ultimately care about | Can a reader of this repository trust the sentences that describe its own state — the ones about what a list holds, what has been pushed, and what has been audited? |
| Claim this work can establish | At `2c4a460`: (a) `lean/AIEFGateCore/README.md:70` contains two contradictory sentences about `KNOWN_SURVIVORS`, one of which is stale, and line 63's counts are ref-labelled list sizes; (b) `CURRENT_STATUS.md:160-161` is stale because the work it says has not been pushed is on `main` and the checks have run; (c) one `AIEFProofsKn` module has a dated audit comment and the ledger still says "not audited", and whether these conflict depends on what the comment audited — I will present both readings and choose neither; (d) PR #68's own `WORDING_CHANGES_2026-12-05.md` rows either match `main` or do not, row by row. |
| What we assume rather than establish | That `2c4a460` is the tree to quote; that a comment's own header states what it audited; that `gh api` returns the same comment body a reader sees; that "not audited" in `claims.csv` means what its words say rather than what a generation script intended. Not assumed, and not decided by me: which of (a)'s sentences should survive, or which reading of (c) is correct. |
| What would count as progress on the larger question | Each of the three parked items leaves this wave with one replacement sentence the seats can adopt without re-deriving the history, and (c) leaves with the exact question that separates the two readings named, so the owner or the seat that wrote the audit can answer it in one line. |
| Strongest sentence we may publish if this passes | "At `2c4a460` three sentences describing the repository's own state are stale or in conflict and I quote the replacement wording for each; for the audit question I show what the comment covers and what it does not, and I do not decide whether it satisfies the ledger." |

## Blindness: all four items are NOT BLIND

The Lead pointed me at the lines, and Researcher 001's non-author check (`4ac1d40`) gives character offsets, line
roles and a `gh`-read comment header. I have read both. So nothing below is a blind prediction, and I will not present
any of it as a discovery. What is genuinely unknown to me at prediction time, and therefore the actual content of
this wave:

1. **(a)** *Which* of the two sentences is stale, and **since which PR** each arrived.
2. **(a)** Whether line 63's five counts are each labelled with their ref, and which of them are list sizes rather
   than mutation runs.
3. **(b)** What "this branch" and "the set-up branch" referred to, whether that branch reached `main` (and as which
   PRs), and whether the CI checks have run since — with actual run identifiers.
4. **(c)** What the comment audited (which module, which statement, and what it explicitly did not), whether any
   other audit of the four `AIEFProofsKn` modules exists anywhere in the repo or `audit_inbox/`, and whether the
   ledger text predates the comment.
5. **(d)** Whether the two `claims.csv` changes map to the item numbers the direction names (1 and 5), and whether
   every row's "after" text is what `main` shows.

## What I will check, per item, and what counts as a false positive

### (a) `lean/AIEFGateCore/README.md` — `KNOWN_SURVIVORS` contradicts itself

**Checks.** Extract line 70 verbatim with character positions of both phrases; extract line 63 verbatim; read
`research/lean_gate/lean_mutation_check.py` (read only, **NOT RUN**) for what `KNOWN_SURVIVORS` is assigned and what
its entries are; `git log -S` each phrase on the README to date each sentence to a commit and PR; `gh pr view` that
PR. Report whether `main` at `2c4a460` has an empty list or not *by reading the list literal*, not by running the
script.

**Prediction.** Both phrases are on line 70, in that order, and the **"is empty (the former survivor S1 is the
counted M55)"** clause is the **stale** one: the follow-up that predeclared M321 SURVIVE appended it to the list and
added the "no longer empty" sentence, and the two were edited in different PRs. I predict line 63's counts are
ref-labelled and that they are **list sizes**, not mutation runs, and that the file says so.

**False positive.** A `KNOWN_SURVIVORS` hit inside the Python script or a fenced code block, read as README prose;
"empty" matched in an unrelated sentence; treating a list size as a mutation-run count and calling the file wrong for
it — that is the question, not a defect. Also not evidence: "the script would tell you", since I am not running it.

### (b) `CURRENT_STATUS.md:160-161` — "nothing is pushed"

**Checks.** Quote both lines; `git log -S "nothing is pushed"` and `git log -L` on the passage to date it; identify
"this branch" and "the set-up branch" from the surrounding text and from the commits that created those branches;
establish whether that branch is on `main` and by which PRs (`gh pr list --state merged`, `gh pr view`); list the CI
runs with `gh run list` (read only) and give run identifiers.

**Prediction.** The passage was written before the repository's first push to GitHub, "the set-up branch" is the
branch that created the tracked tree and it is on `main` now via several PRs, and the checks **have** run — so the
sentence is stale and the fix is superseded-marking in the style of change 3b, not deletion.

**False positive.** A CI run on a workflow that is not the repo checks, on a fork, or one that predates the merge it
is offered as evidence for; "nothing is pushed" appearing in another document and being quoted as this one.

### (c) `LEAN-KN-01`: "not audited" versus a cited audit — label UNEXPLAINED until shown

**Checks.** Quote `claims.csv`'s `audited_qualifier` and `supporting_artifacts` for `LEAN-KN-01` at `2c4a460`;
quote `lean/AIEFProofsKn/README.md` lines 5 and 33; fetch the comment by number with `gh api` (read only) and quote
its header and body, including the account that posted it; confirm `893e0b6` and `0c8cad0` exist and what they are;
date the ledger string with `git log -S` on `registry/claims.csv` **and** on the reconciliation inputs, since the file
is generated; search the repo and `audit_inbox/` for other audits of the four `AIEFProofsKn` modules with the search
scope written out.

**Prediction.** The comment audits **`KernelDimFormula` only** (plus a docstring remark), at round5 head `893e0b6`,
and explicitly says it is "not an approval". It was posted under the **owner's** GitHub account with the seat name in
the body — my prior before reading Researcher 001 was that it would be a seat account, and I expect to have to say
plainly that the attribution rests on body text. I expect **no** other audit of the other three modules to be found,
and I expect the ledger string to **predate** the comment, which would make both readings live: (i) if "not audited"
speaks about the module set as a whole and about formal audit, the comment does not contradict it; (ii) if it speaks
about `KernelDimFormula` individually, it does.

**False positive.** An "audit" hit that is a different module, a different seat, a different repository, or a
`gh` lookup that resolves to another PR; a search hit in `audit_inbox/` that merely *mentions* `AIEFProofsKn`
without auditing it. An absence is reported with its scope, not as proof.

### (d) Light check of PR #68's own record

**Checks.** For every row of `WORDING_CHANGES_2026-12-05.md` at `2c4a460`: extract the "after" text it claims,
grep the file it names at `2c4a460`, and diff claimed against actual. Separately, `git diff f1ea145 2c4a460 --
registry/claims.csv` to see the two changed rows and map each to the item number the direction names.

**Prediction.** Every prose row's "after" text is present at `2c4a460`. I predict the risk sits in the mapping: the
direction says the two `claims.csv` changes are "items 1 and 5", and I expect to find that the two changed rows are
`RES-FREEZE-GATED.statement` and `LEAN-KN-01.supporting_artifacts` — if those sit on different item numbers than
claimed, that is a mismatch worth reporting; if they match, I propose nothing (d allows no proposal without one).

**False positive.** Quoting "after" text that also occurs elsewhere in the file and calling it a match; treating a
wording row as a claims row.

## Pass/fail for this wave

PASS = `SUMMARY.md` lists (a), (b), (c), (d) as DONE / NOT RUN / UNVERIFIED / UNEXPLAINED with shas, one replacement
sentence per item in one place, every count with its ref and command, every absence with its scope, and (c) still
UNEXPLAINED with both readings spelled out and nothing edited on `main` or in `registry/`.
FAIL = a sentence I propose that is false under the other reading of (c); a count without a ref; an absence without
its scope; or any claim about the mutation script's behaviour from anything but reading it.
