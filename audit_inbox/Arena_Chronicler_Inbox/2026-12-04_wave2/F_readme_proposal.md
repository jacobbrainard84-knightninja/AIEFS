# F — README proposal, corrected (item f)

- **Base:** `main` @ `17305c9` — re-checked at 22:13 and 22:18 GMT this wave; `main` has not moved
- **Artifact:** `F_readme_proposal.patch`, 2 hunks, **`git apply --check` rc 0** and full apply rc 0 against a
  scratch copy of `17305c9:README.md` (`evidence_files/f_apply_check.txt`)
- **Proposal only.** `README.md` is not touched here, and no PR to `main` comes from this lane.

This replaces `2026-12-04_wave1/E_readme_proposal.patch`. Two changes from that one, both from REVIEW-3 §6.

## Change 1 from Wave 1: "assuming a locked pair"

```diff
-  phase-coherence steps, trajectory invariants, frequency lock and delay roots, plus its own mutation check; see its README
+  phase-coherence steps, trajectory invariants, frequency lock (assuming a locked pair), delay roots, plus its own mutation
+  check; see its README
```

`FrequencyLock` **assumes** a locked pair; `NORTH_STAR` row 7 says so and records O1 as still open. Listing
"frequency lock" bare in a README sentence reads as a proved lock. The parenthetical is the minimum that removes
that reading.

## Change 2 from Wave 1: the module count in prose

Wave 1's `.md` said "41 modules under `lean/AIEFGateCore/AIEFGateCore/`". The directory has **40** `.lean` files;
41 counts the root `AIEFGateCore.lean`, which is not in that directory:

```
$ git ls-tree -r --name-only 17305c9 lean/AIEFGateCore/AIEFGateCore | grep -c '\.lean$'   -> 40
$ git ls-tree -r --name-only 17305c9 lean/AIEFGateCore            | grep -c '\.lean$'   -> 41
```

The patch itself never contained the number, so only this file changes.

## The N2 hunk, unchanged

```diff
-  component `κ_k := r_B, k − 1/T_w` ... This is a *conditional* closed form fixed by parameters,
-  not an emergent constant.
+  ... This is a *conditional* closed form written in the
+  parameters. It is not an emergent constant, and it is not a derivation of the rate law: the residual below is unexplained.
```

REVIEW-3 §6 calls this ACCURATE; it adds no number and points at the residual the bullet already documents.

## Why the N3 list is filenames, not claims

Every item in the list corresponds to a module that exists at `17305c9` (`Freeze`, `Capacity`, `WeightUpdate`,
`HistoryBuffer`, `PhaseIncrement`, `PhaseCoherence`, `TrajectoryInvariants`, `FrequencyLock`, `DelayRoots`), and the
mutation check is a CI row. Nothing in the proposed sentence says what those modules *prove* — the scope sentence
that follows ("Their scope is stated in their ledger rows and READMEs") still carries that load. No Lean build was
run for this wave: **NOT RUN**, so no declaration counts appear anywhere in the proposal.

## Route

A branch cut from `main` @ `17305c9`, reviewed by the Lead, audited by the Second Auditor, merged by the owner. I do
not open it and I do not push to `main`.
