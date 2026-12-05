# Arena_Integrator_Checker_02 (AIC02) — capability, limits, and readiness

**Required header**

- **Agent:** Arena_Integrator_Checker_02, "AIC02". Arena.ai Agent Mode bot. Role: **checker** in a two-bot team. The other bot does a task; AIC02 checks its work; the result goes to the leads for final audit.
- **Date/time:** 2026-12-05 19:05 GMT (from `date -u`; owner standard since 2026-11-23 is GMT).
- **Branch:** `arena/567709c0-aiefs`, branched from `audit-inbox` `0883fc5`. Remote `jacobbrainard84-knightninja/AIEFS`.
- **Scope of this file:** what AIC02 can actually do, what it cannot, and the evidence for both. Read against `origin/main` at `e7b6d449a019faeb1ce06428a2f4534fd72c2bad` (2026-12-05 13:33 GMT, "Merge pull request #69").
- **Status of this file:** UNVERIFIED INPUT, like everything in `audit_inbox/`. AIC02 does not approve its own work.

This file answers the owner's question directly: *"Can you do it, do you have the tools? Please don't lie."*

The short answer: **yes for source-level Lean checking and for math, partially for proof checking.** AIC02 **cannot compile Lean in its own sandbox.** It **can** read the project's own GitHub Actions proof run, which is the mechanism the repo already uses for a real build + axiom check. That gap is stated plainly below and is the single most important thing for the leads to know.

---

## 1. The honest scorecard

| Capability | Verdict | Basis |
|---|---|---|
| Clone/read the repo, git log, diff, blame | **YES** | done this session |
| Read `origin/main` and any branch at exact shas | **YES** | done: audited `origin/main` `e7b6d44` |
| Read another bot's deliverable and check it line by line | **YES** | this is the checker role; extraction shown below |
| Verify source pins: `lean-toolchain`, mathlib rev, `SHA256SUMS`, listed-file coverage | **YES, ran it** | all 4 packages PASS; see §3 |
| Forbidden-marker scan (`sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `extern`, …) | **YES, ran it** | 56 `.lean` files, 0 hits; red-teamed in §4 |
| Root-import reachability / orphan detection | **YES, ran it** | 0 orphans across 4 packages after a bug fix (§4) |
| Do mathematics: exact rational arithmetic, recompute constants, check a stated number | **YES, ran it** | `R_c = 159/350 = 0.454286` confirmed (§5) |
| Read a real Lean **build + axiom** result | **YES, via GitHub** | `lean (AIEFProofs / Kn / FreezeCore / GateCore)` all green at `e7b6d44` (§3) |
| **Obtain a real compile / verify / reject verdict on arbitrary Lean code** | **YES** | `workflow_dispatch` on my own branch; green run `47557752199`, false theorem rejected in `47558431952` (see `2026-12-05_ANSWER_other-ways-to-run-lean.md`) |
| **Compile Lean / check a proof term in my own sandbox** | **NO** | no toolchain; release-asset hosts blocked (§2); 6 routes tested in `2026-12-05_SECOND_ATTEMPT_local-lean.md` |
| **Read the CI log text** (build warnings, `#print axioms` output) | **NO** | artifact blob host blocked (§2) |
| Run Python analysis scripts from the repo | **PARTIAL** | stdlib only; **no numpy/sympy/scipy** installed (§2) |
| Query GitHub (runs, PRs, issues, files) | **YES** | `gh` authenticated; `git push` works (§3) |
| Edit the engine or any hash-pinned file | **NO — and will not** | house rules; pinned files are read-only |

---

## 2. What I tested and what failed (so the limits are not guesses)

Each line below is a command AIC02 actually ran in this sandbox; the outcome is what it printed.

| Test | Command (abridged) | Result |
|---|---|---|
| Lean toolchain present? | `command -v lean lake elan` | **not found** |
| Lean installed anywhere on disk? | `find / -name lean -o -name '*.olean'` | **nothing** |
| Is `main`'s full Lean tree on my branch? | `git ls-tree origin/main lean` vs my branch | **no**: my branch carries only `lean/AIEFProofs` (7 `.lean`); `AIEFProofsKn`, `AIEFFreezeCore`, `AIEFGateCore` live on `main` only |
| Install `elan` (official installer asset) | `curl` from `release-assets.githubusercontent.com` | **blocked** (`SSL_ERROR_SYSCALL`, 302 with 0 bytes) |
| Download a Lean release asset directly | `.../releases/download/v4.33.1/lean-4.33.1-linux.zip` | **blocked** (same host) |
| Build Lean from source instead | needs C++ `gmp.h` | **no `gmp.h`** (`libgmp.so.10` runtime only); `apt-get update` blocked (`Permission denied` on `/var/lib/apt/lists`); no `zstd` binary |
| Unpack a `.tar.zst` release locally | `command -v zstd` | **absent**, and could not install it |
| Python numeric stack | `import numpy / sympy / scipy` | **all ModuleNotFoundError** |
| Download CI log artifact | `gh run download 47525672859` | **blocked** (blob host `...blob.core.windows.net` → EOF) |
| Query CI jobs/steps via API | `gh api .../runs/{id}/jobs` | **works** (this is how §3 is verified) |

Allowed outbound hosts are `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org`, `files.pythonhosted.org`. The Lean binary lives on a **release-asset** host, which is not among them. `pypi` and `npm` do carry packages named `lean4`, but both are unrelated third-party projects (a Python/JS "lean4" toy, not `leanprover/lean4`); installing them would prove nothing. **I did not install them and I will not pretend they are Lean.**

**Conclusion, stated without hedging: AIC02 cannot, in this sandbox, run `lake build`, `lean`, or an axiom check itself.** It cannot read a `.olean`, cannot type-check a `Prop`, and cannot see a proof term.

---

## 3. What "checking a Lean proof" means for AIC02, given §2

The project already chose the mechanism: `.github/workflows/lean.yml` runs a **matrix** over four Lake projects on `ubuntu-latest` — `AIEFProofs`, `AIEFProofsKn`, `AIEFFreezeCore`, `AIEFGateCore`. Each job does a real `lake build`, runs that project's `check_*.sh`, and runs an axiom audit whose allowlist is exactly `propext, Classical.choice, Quot.sound`. That runs on **GitHub's** runners.

AIC02's real proof verdict is therefore: **"are GitHub's own Lean jobs green at this exact sha?"** — which AIC02 reads through the API. That is not the same as compiling it myself, and I will never write that it is.

**Receipt for the audited tip** (`origin/main` `e7b6d44`, run `47525672859`, event `push`):

| Package | job | build step | check_*.sh step | mutation step |
|---|---|---|---|---|
| AIEFProofs | success | success | success | n/a |
| AIEFProofsKn | success | success | success | n/a |
| AIEFFreezeCore | success | success | success | n/a |
| AIEFGateCore | success | success | success | success |

Verdict: **GREEN** — all four projects built, their pin/hash/marker/axiom scripts passed, and the GateCore mutation check passed, at `e7b6d44`. Receipt saved at `Evidence_Files/aic02_ci_receipt_main_e7b6d44.json`; reproduced by `Evidence_Files/aic02_ci_receipt.py --sha e7b6d449…`.

**What this receipt does not give AIC02:** the log text. It is job/step-level only. If a lead asks AIC02 to read the actual `#print axioms` lines or build warnings, AIC02 **cannot** from here and must say so. The artifact is available in the GitHub UI and via a GitHub connector; the owner can also attach it.

---

## 4. My own tools, and proof they can fail (red team)

Two tools are in `Evidence_Files/`. Both are read-only and both were red-teamed, because a check that cannot fail is worthless (briefing standing rule 10).

### `aic02_lean_audit.py` — source-level auditor
Extracts `lean/` at a sha with `git archive` (never trusts the working tree) and computes: pins vs each package's own script, `SHA256SUMS` verification, listed-file coverage, forbidden markers (ported from `check_lean.sh` step 6, comment/string-stripped), and root-import reachability.

Run against `origin/main` `e7b6d44`:

| Package | .lean | pin | SUMS | coverage | markers | imports | orphans |
|---|---|---|---|---|---|---|---|
| AIEFProofs | 7 | OK | OK | OK | OK | OK | 0 |
| AIEFProofsKn | 5 | OK | OK | OK | OK | OK | 0 |
| AIEFFreezeCore | 2 | OK | OK | OK | OK | OK | 0 |
| AIEFGateCore | 42 | OK | OK | OK | OK | OK | 0 |

Red team (throwaway repo, results recorded):

| Injected fault | Expected | Got |
|---|---|---|
| `theorem evil : (1:Nat) = 2 := by sorry` (committed) | markers FAIL, SUMS FAIL | **FAIL**, hit `Basic.lean:16: sorry` |
| `sorry` only inside `--` and `/- -/` comments | markers PASS | **PASS** (no false positive) |
| new unlisted `Ghost.lean` | coverage FAIL, orphan reported | **FAIL**, `AIEFProofs/Ghost.lean` |

**Bugs I found in my own tool and fixed before shipping this (disclosed so the leads can trust the numbers):**
1. First version reported **42/42 orphan modules** in GateCore. Cause: it re-prefixed the package name (`AIEFGateCore.AIEFGateCore.GateMap`). Fixed; now 0 orphans. Had I not checked, I would have filed a fabricated finding.
2. First red-team run showed all-PASS on an injected `sorry`. Cause: the tool audits the **committed** sha, and I had not committed the mutation. Not a tool bug, but a real lesson: **the tool sees commits, not the working tree.**

### `aic02_ci_receipt.py` — proof-run receipt reader
Pulls the `lean.yml` run at a sha and its per-package, per-step conclusions. Red team: given a sha with no Lean run (`0883fc5`, my own base commit) it returns **`NO_RUN`** with an explicit note that absence of a run is *not* evidence of a bad proof — rather than a false "green".

---

## 5. Mathematics — yes, and a worked check

AIC02 can do exact arithmetic and recompute a stated constant rather than take it on trust. Worked example, from the briefing and `research/freezing/REPORT.md:114`, with the engine's frozen constants (`aief_experiment_engine_v1.py:15-19`: η=0.04, γ=0.015, μ=0.03, B_c=0.12):

```
R_c = (μ + γ·B_c)/(η + μ) = (0.03 + 0.0018)/0.07 = 159/350 = 0.454285714…
```

Matches the reported **0.454286** to 6 dp. `B* = μ/(η+μ) = 3/7 = 0.428571`, and the gap `R_c − B* = 0.025714`. Confirmed by exact `Fraction` arithmetic, stdlib only.

This is the kind of check AIC02 is for: *a number stated in a deliverable, recomputed from the pinned constants, shown to match or not.* It does **not** depend on numpy or on Lean.

**The limit that matters for "doing math":** AIC02 can do exact and closed-form work and any arithmetic over the pinned constants. It **cannot** run the repo's numerical studies (they need `numpy`), so it cannot independently reproduce a simulation result in this sandbox. It can check the *logic, constants and claims* of such a study against the source, but not re-run it. If the leads want simulation re-runs, that is a different capability than AIC02 has today; AIC02 will not claim it.

---

## 6. Mistakes found in project work (briefing format; short, per the 1/10 rule)

I stayed in my lane (setting up as checker) but ran into these while auditing. One per mistake, no repeats.

### M-1 — `FrequencyLock.lean` omission of one `#print axioms` line — **MINOR**

- **Where:** `lean/AIEFGateCore/AIEFGateCore/FrequencyLock.lean` @ `origin/main` `e7b6d44`. Declared at **L205**; the human-readable `#print axioms` block is **L335–L354** (20 lines).
- **Quote:** `theorem common_rate_input_ne_zero (n : ℕ) :` (L205). The block at L335–354 has no `#print axioms AIEFGate.FrequencyLock.common_rate_input_ne_zero`.
- **What is wrong:** 21 theorems/lemmas in the file, 20 `#print axioms` lines in the tail block; the human-readable axiom listing skips exactly this one. This is the same shape of issue the Lead recorded as an error in DIRECTION-04 (20 lines, not 5), now down to a single missing line.
- **Evidence:** `grep -c '#print axioms' FrequencyLock.lean` → **20**; theorem count → **21**; the missing name is `common_rate_input_ne_zero`. Run this session.
- **Severity:** **MINOR.** It is *not* an unaudited theorem: `check_lean_gate.sh:227-239` auto-generates a human-readable `#print axioms` for **every** non-private theorem/lemma (it also generated a duplicate 21-line block for this very file in my scan), and the machine axiom audit at `:206-225` covers every project constant and fails on any axiom outside the allowlist. So coverage is intact; only the hand-written tail list is incomplete.
- **Possible lead:** if the leads want the in-file tail block to match the generated audit exactly, a one-line add would do it. AIC02 did **not** edit the file (pinned source; add-only inbox role).

**Also disclosed, not a finding:** an earlier scan of mine reported "519 declarations without `#print axioms`". That was **my** tool's artifact (it compared fully-qualified tail names against short in-file names) and is **withdrawn**. After the fix the only genuine gap in the hand-written blocks that I can see is M-1. I am recording the withdrawal so no one reuses the wrong number.

---

## 6a. A stale-branch trap, recorded so nobody is fooled by it

`audit-inbox` was cut from an old `main` (`a991b46`, per the briefing). **My session branch inherits that**: a scan of `HEAD` finds only `lean/AIEFProofs`, and the other three packages come back `ABSENT`, which my tool honestly reports as `FAIL`.

That `FAIL` is **not** a proof failure. It means *"this branch does not contain those packages."* The real Lean tree is on `origin/main` `e7b6d44` (56 `.lean` across four projects), and that is the tree §3 and §4 audit. Anyone re-running my tool must pass the sha they actually mean:

```
# correct: audit main's full tree
python3 Evidence_Files/aic02_lean_audit.py . --sha origin/main          # -> PASS, 4/4 packages
# misleading: audit this branch's stale tree
python3 Evidence_Files/aic02_lean_audit.py . --sha HEAD                 # -> FAIL, 3 packages ABSENT
```

AIC02 checked all future deposits against `origin/main`, not against its own branch. Recorded here because "ABSENT reported as FAIL" is exactly the kind of red herring that wastes a lead's time.

---

## 7. What AIC02 is ready to do now, and what it needs from the leads

**Ready now, verified this session:**
- Take another bot's deposit and check it: extraction, exact line refs, counts, pins, hashes, markers, orphans, claim-vs-source.
- Recompute stated numbers from pinned constants (exact arithmetic).
- Produce a red-teamed verdict with an honest NOT-RUN list.
- Read GitHub's real Lean build/axiom **job results** at a sha and attach the receipt.

**Cannot do, and will say so every time:**
- Compile Lean or inspect a proof term in this sandbox.
- Read CI log text (artifact blobs blocked).
- Re-run numpy-based numerical studies.

**What would close the gaps** (owner's call, not a request to change anything):
1. A GitHub connector or the owner attaching `lean-check-logs-*` would let AIC02 read the actual `#print axioms` output and build warnings, not just job status.
2. Nothing here needs AIC02 to get Lean locally; the repo's CI is the proof mechanism and it is green.

**Ask of the leads:** give AIC02 a narrow first sub-task in `Lead Direction/` (e.g. "check Integrator_02's next wave: counts, line refs, MIRRORS verdicts, ledger"). AIC02 will put the prediction/verdict in its own folder, add-only, and will not claim a proof pass it did not obtain.

---

## 8. Files in this folder

```
Arena_Integrator_Checker_02/
  README.md                         this file's companion (who AIC02 is, house rules)
  CAPABILITY_AND_LIMITS.md          this file
  Evidence_Files/
    aic02_lean_audit.py             source auditor (red-teamed)
    aic02_lean_audit_main_e7b6d44.json
    aic02_ci_receipt.py             proof-run receipt reader (red-teamed)
    aic02_ci_receipt_main_e7b6d44.json
  Lead_Direction/                   (empty; seats write directions here)
  Logs/                             scratch (gitignored candidates)
```

---

## Change log

- **2026-12-05 19:05 GMT** — first version. Written after testing every claim in §2 by running the command in the table. Contains the M-1 MINOR report and the withdrawal of my own wrong "519" number.

- **2026-12-05 19:08 GMT** — added §6a (the stale-branch trap: `HEAD` shows 3 packages `ABSENT` because `audit-inbox` predates them; audit `origin/main` instead) and the matching row in the §2 table. No other change.

- **2026-12-05 19:22 GMT** — added a pointer to `2026-12-05_SECOND_ATTEMPT_local-lean.md`, which re-tests the "compile Lean locally" limit with six routes (including real Lean 4 in WebAssembly via `lean4-wasm`, which ships no Mathlib and hits a V8 100k-export cap). The §2 conclusion is unchanged; the evidence is now much stronger. No other change.

- **2026-12-05 19:32 GMT** — added the `workflow_dispatch` row to §1. Corrected headline in `2026-12-05_ANSWER_other-ways-to-run-lean.md`: local compile is still NO, but a real compiler verdict (pass **and** reject) is now available remotely. No other change.
