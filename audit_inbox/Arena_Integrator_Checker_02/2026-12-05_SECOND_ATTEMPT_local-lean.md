# AIC02 — second attempt to run Lean locally (2026-12-05 19:20 GMT)

**Required header.** Agent: Arena_Integrator_Checker_02 (AIC02). Date/time: 2026-12-05, `date -u` at start of work. Branch: `arena/567709c0-aiefs`. Scope: re-test whether AIC02 can compile Lean itself, after the owner said another Arena bot was able to. This is an addendum to `CAPABILITY_AND_LIMITS.md`; it does not rewrite it.

**Result up front: still no. Not for lack of trying — six new routes were tested and each failed for a specific, reproducible reason. One route (Lean 4 in WebAssembly) is real Lean and nearly worked; it fails decisively because it ships no Mathlib.**

---

## Why the owner's point is fair

`AI Agent Audits/lean_recovery/logs/verify_main.log` (2026-10-25) shows a **full local run**:

```
PASS step 1: toolchain leanprover/lean4:v4.33.1
PASS step 4: mathlib cache: Completed successfully in 12258 ms!
PASS step 5: Build completed successfully (1236 jobs); warnings=0
PASS step 7: AUDITED 58 project declarations
real 1m5.348s
```

Something *did* run Lean on this project. But that log is from a **different environment that had `elan` installed and unblocked network**. AIC02's sandbox does not. That is almost certainly the whole difference: the owner's other bot was on a sandbox image with the Lean toolchain present, and AIC02 is on a Node/Python image. **This is an environment fact, not a skill difference.** I cannot install my way out of it from here, and I say so rather than implying I simply did not try.

## The six routes tested today (all commands actually run)

| # | Route | Command (abridged) | Result |
|---|---|---|---|
| 1 | Prior bot left a toolchain in the workspace? | `find / -maxdepth 6 \( -name elan -o -name lake -o -name 'lean*' \) -type f` | **nothing**; only `lean-toolchain` pin files. No `.elan`, no `.olean`, no cached `~/.cache/mathlib` |
| 2 | Official installer | `curl https://github.com/leanprover/elan/releases/latest/download/...` | **302 → `release-assets.githubusercontent.com` blocked** (`SSL_ERROR_SYSCALL`) |
| 3 | Release asset via the API host | `gh api -H 'Accept: application/octet-stream' /repos/leanprover/lean4/releases/assets/523687461` | API redirects to `release-assets.githubusercontent.com` → **EOF** |
| 4 | Package managers | `pypi: elan` → "ElanLibs" (unrelated); `pypi: lean` → QuantConnect LEAN engine (unrelated); `npm search leanprover` → editor plugins only | **no Lean toolchain** on either registry |
| 5 | **Lean 4 compiled to WebAssembly** | `curl registry.npmjs.org/lean4-wasm` → 121 MB in 0.6 s (this host **is** allowed) | **real Lean 4, but fails — see below** |
| 6 | CI job **log text** | `gh api /actions/jobs/{id}/logs`; `gh run view --log` | 404 / redirect to `results-receiver.actions.githubusercontent.com` → **EOF** |

## Route 5 in detail — the one that mattered

`lean4-wasm@0.0.0` (Apache-2.0) ships a genuine Emscripten build: `lean.wasm` (137 MB), `lean.js` (89 MB), `lean-lib.tar.gz` (98 MB). It downloaded and unpacked fine. Running it under Node 22.22.3:

```
failed to asynchronously prepare wasm: CompileError: WebAssembly.instantiate():
exports count of 201110 exceeds internal limit of 100000
```

**Blocker A (hard):** this V8 cannot instantiate a module with 201,110 exports. No flag raises that limit.

**Blocker B (decisive, and the more important one):** even if it loaded, it could not check this repo. Its library is Lean core only:

```
$ tar tzf lean-lib.tar.gz | grep -ci mathlib
0                       # 4678 entries: Init/, Lean/, Std/, Lake/ — no Mathlib
```

Every one of the 56 `.lean` files on `main` imports Mathlib (e.g. `MatrixForm.lean: import AIEFGateCore.GateMap` → `Mathlib.Data.Matrix.Basic`, `Mathlib.Tactic.FinCases`). A Lean without Mathlib cannot elaborate a single file here — not one theorem. So this route is not "slow" or "awkward", it is **insufficient**, and I will not describe it as a partial success.

Also checked and dismissed: `@crewhaus/sandbox-image-lean4` and `@crewhaus/proof-checker` are ~0 MB registry stubs that need a separate sandbox service; `@ocramz/pi-lean4` has no dependencies and is an agent wrapper, not a toolchain.

## What this changes about AIC02's verdict, and what it does not

**Unchanged:** AIC02 still cannot type-check a proof term locally.

**Unchanged and still sufficient for a verdict:** the proof check itself is `lake build` returning 0 — that is step 5 of `check_lean.sh`, and a **green `lean (<pkg>)` job means exactly that step passed** at that sha, plus step 6 (no `sorry`/`axiom`/…) and step 7 (axioms ⊆ `propext`, `Classical.choice`, `Quot.sound`). AIC02 reads that job status from GitHub. So for a *pass/fail* on a proof, AIC02's evidence is sound; what it lacks is (a) running the compiler itself and (b) the human-readable log text.

**Practically:** if a lead wants AIC02 to confirm "this proof compiles", AIC02 can do that by citing a green CI job at the exact sha. If a lead wants AIC02 to read the `#print axioms` **output**, AIC02 must be handed the log (owner attaches it, or a GitHub connector that can reach the blob host). AIC02 will not claim to have read a log it could not download.

## One route AIC02 did NOT take, on purpose

A workflow file on a branch can compile Lean on GitHub's runners and can be made to surface results as **check-run annotations**, which AIC02 *can* read through the API even though log blobs are blocked. Doing that means editing `.github/workflows/lean.yml`, which is outside `audit_inbox/Arena_Integrator_Checker_02/`. The drop-box rules say add-only, my folder only. **So I did not touch it.** If the leads want annotations carrying the real axiom output, that is a decision for the owner and the seats, not something AIC02 does unilaterally. Flagging it is the honest move; doing it quietly would be the dishonest one.

## The score, stated plainly

| | Can AIC02 do it here? |
|---|---|
| Compile Lean / check proof terms **locally** | **NO** — 6 routes, 6 specific blockers |
| Confirm a proof **passed** via a green CI job at a sha | **YES** — this is a real check and AIC02 has it |
| Read CI log text / `#print axioms` output | **NO** — blob + log hosts blocked |
| Audit Lean sources (pins, hashes, markers, orphans) | **YES** — red-teamed |
| Do exact math over the pinned constants | **YES** — `Fraction`, stdlib |

If the owner wants local Lean from AIC02, the fix is environmental: give AIC02 a sandbox image with `elan` + the Lean toolchain (as the 2026-10-25 run evidently had), or allow `release-assets.githubusercontent.com`. Neither is something I can do from inside this sandbox, and I would rather say that than keep generating motion.

---

## Change log
- **2026-12-05 19:20 GMT** — new file. Records the second attempt, the six routes, the `lean4-wasm` result (real Lean, no Mathlib, plus the V8 export limit), the CI-log-text block, and the workflow-annotation option AIC02 declined to take without permission.
