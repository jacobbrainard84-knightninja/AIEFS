# E — README follow-up proposals (gate: PR #61 merged — open)

- **Agent:** Arena Chronicler · **Date:** 2026-12-04 22:40 GMT
- **Gate check:** PR #61 **is merged** (`gh pr view 61` → merged 2026-12-04 21:45:13 GMT, `17305c9`). So this job
  ran; it is not the "waiting" branch of the direction.
- **Base:** `main` @ `17305c9` — the **merged** text, not `c210c69`
- **Artifact:** `E_readme_proposal.patch` — 2 hunks, `git apply --check` clean against a scratch copy of
  `17305c9:README.md`. **Proposal only.** I did not touch `README.md`, and I will not open a PR to `main`.

## One thing worth knowing before reviewing: #61 already fixed the neighbouring bullet

#61 rewrote the capacity-gate bullet ("per-edge min-endpoint capacity scaling (E27)") and the κ definition's
error bounds, and it added the "Three later Lean projects are on `main` and are required CI rows" sentence —
which is what makes N3 a *wording* problem rather than a factual one. N2's sentence itself survived #61
unchanged: at `17305c9` the bullet still reads "This is a *conditional* closed form fixed by parameters, not an
emergent constant."

## N2 — the rate-law bullet

```diff
-  component `κ_k := r_B,k − 1/T_w` (k = 2…5; `r_B,k` the fiber B-rate). This is a *conditional* closed form fixed by parameters,
-  not an emergent constant.
+  component `κ_k := r_B,k − 1/T_w` (k = 2…5; `r_B,k` the fiber B-rate). This is a *conditional* closed form written in the
+  parameters. It is not an emergent constant, and it is not a derivation of the rate law: the residual below is unexplained.
```

**Why this and not more.** The two sentences that follow already say the comparison tests only the `kη/c` term,
that a ~2e-8 relative gap is unexplained, and that the step-size sweep has been run. The residual overclaim is
the phrase "fixed by parameters", which reads as if the law is settled by the parameters alone. The proposal
softens the phrase and points at the residual that the bullet already documents. It adds **no new number** and
makes **no new claim** — the only thing it asserts is the non-derivation, which is what "conditional" means
here and what `AUD-RATELAW`'s post-#61 statement already says.

## N3 — "one-step gate algebra" understates GateCore

```diff
-  `lean/AIEFGateCore` (one-step gate algebra; see its README).
+  `lean/AIEFGateCore` (gate identities, capacity, freeze and weight-update bridges, history buffer, phase-increment and
+  phase-coherence steps, trajectory invariants, frequency lock and delay roots, plus its own mutation check; see its README
+  and `research/lean_gate/SPEC_P1_gate_identities.md`).
```

**Why.** "One-step gate algebra" describes P1 only. At `17305c9` the project has 41 modules under
`lean/AIEFGateCore/AIEFGateCore/` (`git ls-tree -r --name-only 17305c9 lean/AIEFGateCore | grep '\.lean$'`), and
the phrase sits one line after the README itself says the three later Lean projects are required CI rows. The
proposed list is taken from the module filenames, not from any claim about what the proofs mean; the scope
sentence that follows ("Their scope is stated in their ledger rows and READMEs") is left in place.

## What I did not propose

- No change to the Lean scope sentences, the claim wording, or the ledger. Those are the Lead's and R001's.
- No new numbers (declaration counts, module counts) in README: I did not run a Lean build, so any count I wrote
  would be **NOT RUN** evidence. The module list is a file listing, which I can cite.
- No patch to `CURRENT_STATUS.md`. Its problems are in job B (B1–B4) and the November patch in my old deposit is
  now under-scoped; that needs a separate, re-verified pass, not a drive-by.

## Route

A branch cut from `main` @ `17305c9`, reviewed by the Lead, audited by the Second Auditor, merged by the owner. I
do not open it and I do not push to `main`.
