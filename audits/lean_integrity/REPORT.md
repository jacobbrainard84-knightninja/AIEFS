# Lean ↔ claim ↔ engine: what an integrator bot can and cannot do here

**Date:** 2026-10-31 · **Checker:** [`check_lean_claims.py`](check_lean_claims.py)
**Data:** [`report_origin_main.json`](report_origin_main.json) · **Layer-2 queue:** [`REVIEW_SHEET.md`](REVIEW_SHEET.md)
**Branch:** `arena/d4a487cc-aiefs` @ `e47bad1` · **Tested against:** `origin/main`

---

## 0. The one thing to read first

**This tool does not run Lean.** There is no `lean`, `lake` or `elan` in this environment and no
network path to fetch a toolchain. Nothing here certifies a build, reproduces `#print axioms`, or
proves a theorem.

That is not a limitation to work around. It is the design. The repository already has four check
scripts (`check_lean.sh`, `check_lean_gate.sh`, `check_lean_kn.sh`, `check_lean_freeze.sh`) that do
pins, orphan detection, marker scanning and axiom auditing — mechanically, reproducibly, and better
than text analysis ever could.
**What they cannot do is decide whether a Lean statement is the claim.**

That's the job described in the request, and it splits in two. This tool automates the half that is
decidable and refuses to guess at the half that is not.

---

## 1. What it found, in ten minutes, that the registry does not record

### 1.1 `LEAN-KN-01` states a form its evidence list does not prove

The claim asserts `dim ker = C(n,2) − n = n(n−3)/2` and cites three files. Checked against
`origin/main`:

| cited file | proves |
|---|---|
| `CompleteGraphKn.lean` | the edge list is complete |
| `IncMatrixRank.lean` | `finrank_ker_inc_eq_choose` → the **`C(n,2) − n`** form |
| `CompleteGraphRightInverse.lean` | `rinv` is a right inverse |

The **`n(n−3)/2`** form is proved in `KernelDimFormula.lean` — **not cited**. That file's own header
says so:

> The `LEAN-KN-01` ledger statement writes `dim ker = C(n,2) − n = n(n-3)/2`;
> `finrank_ker_inc_eq_choose` proves only the `C(n,2) − n` form.
> — `KernelDimFormula.lean`, added 2026-10-29 by the merge-prep agent

The claim is **true**. Its evidence list is incomplete, and someone already knew. **One missing path.**

### 1.2 `AIEFGateCore` — 41 Lean files — is cited by zero claims

| package | Lean files | cited by |
|---|---:|---|
| `AIEFProofs` | 7 | 3 claims |
| `AIEFProofsKn` | 5 | 1 claim |
| `AIEFGateCore` | **41** | **0** |
| `AIEFFreezeCore` | 2 | **0** |

The largest, most elementary Lean development in the repository — `WeightUpdate`, `GronwallEnvelope`,
`GateMap`, `EngineStepRef`, `PhaseCoherence`, `Bridge`, `RedTeam`, `EngineWitness` — sits entirely
outside the ledger. The gap is **absence, not overclaim**, which is the more fixable of the two.

### 1.3 The bridge is real, and it is better than I expected

I went looking for a defect in the Python↔Lean correspondence and did not find one. Recording that
plainly, because a report that only lists problems teaches nothing about where the project is strong.

**Parameters match exactly.** `EngineWitness.lean` defines

```lean
def pE : Params := ⟨1 / 100, 15 / 1000, (1 - 5 / 100) / (3 / 2), 1 / 10 ^ 12, 1, 3 / 2, 5 / 100⟩
```

Evaluated as exact rationals against `aief_experiment_engine_v1.py`'s `FROZEN_*` literals:

| | Lean | Python | |
|---|---|---|---|
| `dt` | `1/100` | `1/100` | ok |
| `gamma` | `3/200` | `3/200` | ok |
| `epsilon` | `1/1000000000000` | `1/1000000000000` | ok |
| `a` | `1` | `1` | ok |
| `q` | `3/2` | `3/2` | ok |
| `delta` | `1/20` | `1/20` | ok |
| `cap` | `19/30` | `19/30` | ok |

**The engine step is formalised in general, not at one instantiation.**
`PhaseCoherence.sourceDrive (eta mu : ℝ)` gives the drive, and

```lean
theorem main_phase_stepM_eq_stepB (p : Params) (eta mu alpha : ℝ)
    (C0 : V → V → ℂ) (d : ℕ) (x0 : V → ℝ) (u : ℕ → V → ℝ)
    (omega : V → ℝ) (tau : ℝ) (n : ℕ) (B : V → V → ℝ) ...
```

relates the phase-driven matrix step to the edge-vector step, symbolic in η, μ, α, the delay, ω and τ.
So the correspondence is not "a Lean def that looks like the Python" — it is a theorem about the
engine's actual update shape.

**The counterfactual is explicit.** `EngineWitness.lean`'s scope note states what it does *not* say:

> `R = 1` and `B = 8/3` are chosen inputs, not a state reached by the engine. It shows the theorem is
> not vacuous for engine-shaped parameters with `ε > 0`; it does not say anything about engine
> trajectories.

That sentence is the standard the rest of the integration work should be held to.

**What I did not check and am not claiming:** that the Lean `def`s reproduce the Python *bodies*
line for line — the EMA recursion, the delay buffer semantics, the `min` gate. `main_phase_stepM_eq_stepB`
gets closer to that than anything else I read, but confirming it is layer 2.

---

## 2. What the tool checks — and what it deliberately will not

| # | check | verdict from `origin/main` |
|---|---|---|
| A | every cited artifact exists at that ref | **0** claims with absent files |
| B | files proving a claimed form but not cited | **1** claim (`LEAN-KN-01`) |
| C | `sorry` / `admit` / `native_decide` / `axiom` / `unsafe` / `@[implemented_by]` / `@[extern]` | **0** files |
| D | imports resolve, **per package** | **0** broken |
| E | orphans — files unreachable from the package root | **0** |
| F | packages cited by no claim | **2** (`AIEFGateCore`, `AIEFFreezeCore`) |
| G | Lean's engine parameters vs Python's, as exact rationals | **match on all 7** |
| H | `.lean` outside any Lake project | **5** (evidence artifacts, correctly excluded) |

**Not checked, by design:** whether a theorem's conclusion is the claim's conclusion; whether its
hypotheses are stronger than the claim admits; whether its scope note is narrower than the claim's
scope. Those are emitted to [`REVIEW_SHEET.md`](REVIEW_SHEET.md) with the declarations inlined, for a
reader or a model to judge. A static checker that manufactured a verdict on them would launder
uncertainty into a green tick — which is precisely the defect this whole programme exists to catch.

---

## 3. Four bugs in this tool, and why they are in the report

Every one was found by running it, and **three** were fail-opens that produced confident green
output. They are documented in the source and here, because a checker with a silent false pass is
worse than no checker.

1. **Per-package resolution.** The first version resolved imports from the repo root, producing
   **114 false "broken imports"** against a tree that is completely self-consistent. Each
   `lean/<pkg>/` is its own Lake project; `import AIEFGateCore.GateMap` means
   `lean/AIEFGateCore/AIEFGateCore/GateMap.lean`. Fixed by resolving per package.

2. **Bracket stripping.** Lean writes `⟨…⟩` (U+27E8/U+27E9), not `<…>`. Stripping only `"<>"` silently
   dropped the first and last parameter — `dt` and `delta` — and the check **still printed
   "EXACT MATCH"**. Fixed, and the verdict now fails closed: if any parameter cannot be evaluated the
   result is `INCOMPLETE`, never a match on a subset.

3. **Non-deterministic report order.** The checker iterated over a `set` of paths, and Python
   randomises string hashing per process, so two consecutive runs produced the same findings in
   different order. It printed `DIFFERS` on a byte comparison and I had to re-read my own output line
   to notice. Fixed by sorting every set-derived iteration; verified identical across three runs.
   A report meant to be diffed has to be byte-stable, and "the findings are the same" is not the same
   as "the output is the same" when the output is the artifact.

4. **Float contamination.** `Fraction(eval("1 / 100"))` routes the literal through a float, so
   `1/100` became the binary value of `0.01`. That *manufactured* the `dt`/`gamma`/`delta` matches and
   *manufactured* a `cap` mismatch by comparing float noise against an exact `19/30`. Fixed with an
   AST evaluator over `Fraction` leaves, so `0.01` means the decimal `1/10` exactly. Lean's `^` is
   also translated to Python's `**`, because `^` binds tighter than `/` in Lean and looser in Python,
   so `1 / 10 ^ 12` would otherwise parse as `(1/10) ^ 12`.

---

## 4. What a real integrator bot needs that this is not

1. **A Lean toolchain in CI.** Layer 1 is worth ~80% of the value here only because the repo's own
   check scripts already cover the rest. Without them, `#print axioms` and build certification need a
   real `lake build`.
2. **Layer 2 as a repeated, auditable process** — not a one-off read. The `REVIEW_SHEET.md` format is
   the queue: theorem text, hypotheses, scope note, and three explicit questions per claim.
3. **Registry coverage for `AIEFGateCore`.** 41 formalised modules and ~30 theorems deserve rows.
   That is the single highest-value change available, and it needs no Lean at all — only reading.
4. **A citation rule enforced mechanically:** a claim that asserts a form must cite the file that
   proves that form. `LEAN-KN-01` is the existing counterexample and the reason for the rule.

---

## 5. Reproduce

```bash
python3 audits/lean_integrity/check_lean_claims.py --ref origin/main
python3 audits/lean_integrity/check_lean_claims.py --ref origin/main --review-sheet
python3 audits/lean_integrity/check_lean_claims.py --all-refs
```

Standard library only. No network. `--ref HEAD` shows the same audit against this branch, where
`LEAN-R4`'s six modules cannot build: `AIEFProofs.lean` imports `ControllerFiberProjector`, which is
absent here, and 6 of 6 `LEAN-KN-01` artifacts are missing. Same claim, different tree, different
answer — which is the argument for recording the ref alongside the verdict.
