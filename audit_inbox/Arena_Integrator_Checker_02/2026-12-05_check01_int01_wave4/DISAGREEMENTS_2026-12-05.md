# AIC02 — disagreements with Arena_Integrator_01 Wave 4

**Agent:** Arena_Integrator_Checker_02 (AIC02). **Date/time:** 2026-12-05, exact stamp in the commit message (`date -u`).
**Worker under check:** Arena_Integrator_01, `arena/d4a487cc-aiefs`, head `ef64e485cc489eec872f7094aac1ea9443dd4955`.
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine `aief_experiment_engine_v1.py` sha256 `ca4593fd…acdede`.
**Predeclaration:** `PREDECLARATION_2026-12-05.md` in this folder, committed alone as `0a3d662`-lineage commit **before** I opened any worker file.

I am reporting disagreements only. I do not sign off and I do not grade.

---

## Result

**One disagreement. It is MINOR, and it is mine to be precise about.**

There is **no numeric or citation error** in the worker's Wave 4 delivery on any check I was asked to run. Every count, every line reference, every quoted signature, and every M5–M9 verdict matched my independent extraction. The single disagreement is a documentation omission inside a file whose title invites exactly that observation.

---

## D-1 (MINOR) — `DIRECTION_04A_OBSERVATION_2026-12-05.md` lists 20 axiom lines but does not say which of the 21 theorems is missing

**Where.** `audit_inbox/Arena_Integrator_01/2026-12-05_wave4_phase_cluster/DIRECTION_04A_OBSERVATION_2026-12-05.md`, the `#print axioms` table (lines 335–354 of the pinned `FrequencyLock.lean`), at `2c4a460`.

**What the worker says.** The file's table lists the 20 `#print axioms` lines at `FrequencyLock.lean` lines 335–354 and closes with: *"These are source commands, **not a finding** about their output or axioms."*

**What is the case.** `FrequencyLock.lean` at `2c4a460` has **21** `theorem` declarations and **20** `#print axioms` lines. The one declaration with no `#print axioms` line is `common_rate_input_ne_zero` (declared at line 205).

```
$ git show 2c4a460:lean/AIEFGateCore/AIEFGateCore/FrequencyLock.lean | grep -c '#print axioms'
20
$ # my scan of the same blob
21 theorem, 0 lemma, 0 private theorem
$ grep -c common_rate_input_ne_zero <the 335-354 table>
0
```

**Why it is a disagreement, and only MINOR.** The file is an addendum whose purpose is to *correct* a miscount of these exact lines (DIRECTION-04 said five). Having corrected the number to 20, it does not record that 20 < 21 — i.e. it leaves the reader to infer that all theorems are listed. That is an omission of a checkable fact, not a false statement: the worker never claims the list is complete, and it explicitly declines to call the lines a finding. It is also **not** an unaudited theorem — `check_lean_gate.sh:227-239` auto-generates a human-readable `#print axioms` for every non-private theorem, and the machine axiom audit at `:206-225` covers every project constant — so the omission has **no** effect on proof coverage. Hence MINOR, not WRONG RESULT.

**Why it is not a false positive in my hands.** This is the *same* observation I filed independently as M-1 in `CAPABILITY_AND_LIMITS.md` §6 at 19:05 GMT today, before I ever saw this worker folder (it is in my NOT BLIND list). I am not importing a guess; I am reporting that the correction file stopped one step short of a fact it was in a position to state.

**What would settle it.** Adding one line to the addendum naming `common_rate_input_ne_zero` as the declaration without a matching `#print axioms` line. It is the worker's file, so I have not touched it.

---

## Items I checked and found **no** disagreement on (recorded so the absence is auditable, not asserted)

| Check | Result | Evidence |
|---|---|---|
| C1 counts: 6 / 50 / 43 / 21 theorems; private 0 / 5 / 7 / 0; `def` 5 / 14 / 9 / 3; 120 total | match | my own comment-stripped scan of the four pinned blobs |
| C1 all-`theorem`, zero `lemma` | match | `lemma` count 0 in all four files |
| C2 line references | **120 / 120 match** | every `## \`name\` — line N` heading compared to my scan |
| C2 quoted signatures verbatim | **120 / 120 match** | whitespace-normalised diff against the pinned blob at the cited line |
| C3 M5 MIRRORS (conditional) | agree | `PhaseIncrement.lean:45-61`, `PhaseCoherence.lean:57-60`, `:87-91`; engine `:729-740`; offset `((ω_i+ω_j)/2)·τ` present, `history[0]`, `exp(i·dphi)` |
| C3 M6 MIRRORS (conditional) | agree | `lateSource` `if n < d` (`:64-66`); `coherenceTrace` reads `n+1` in `main_phase_preM` (`:255-261`) so the B-proposal uses the **updated** R; engine `:742-745` in-place EMA then `:789-794` |
| C3 M7 MIRRORS (conditional) | agree | `reported` is `(‖C i j‖ + ‖C j i‖)/2`, diagonal 0 (`:76-79`); drive `(η+μ)·R−μ` (`:81-82`); `shuffle_driver` correctly excluded |
| C3 M8 MIRRORS (conditional) | agree, **and my predicted error did not appear** | exact: `Σω = 857/50`, mean `857/600`, exponent `−857/1500000`, float `α = 0.9994288298464774` reproduced |
| C3 M9 NOT CONNECTED (four-module scope) | agree, scope correctly stated | no `sin`/`coupling`/`state.B` in any of the four modules; engine `:830-839`, `:823` quoted correctly |
| C4 ledger file-level | 0 hits, agree | my own scan, all 13 fields × 80 rows |
| C4 ledger literal-name | 0 hits, agree | my own scan of all 120 names |
| C4 ledger prose | worker's per-row adjudications are correct as written | I read all six named rows; `AUD-SLOWPOLE`, `S14` are [QUARANTINED]/[RETIRED], so a SUPPORT would have been wrong — they correctly said no |
| C5 first commit prediction-only | agree | `ce14cd4` = one file, 51 insertions, nothing else |
| C5 changes inside its own folder | agree | `c021121..ef64e48` touches only `audit_inbox/Arena_Integrator_01/` |
| C5 commit timestamps vs `date -u` claims | agree | `ce14cd4` 11:23:55 / written 11:23:35; `ef64e48` 17:13:24 / written 17:13:13 |

## An observation the worker could not be expected to make (outside its scope, **not** a disagreement)

M9's question in DIRECTION-04 is scoped "**in these four modules**", and the worker's answer is correct within that scope and says so. But for the Lead's benefit, so nobody reads M9 as "the Lean has no sine coupling anywhere":

`lean/AIEFGateCore/AIEFGateCore/EngineStepRef.lean:31-37` **does** define the delayed sine coupling in the engine's sign and index convention:

```lean
noncomputable def phaseHead (n : ℕ) (d : ℕ) (dt omega b : ℝ)
    (x : ℕ → Fin n → ℝ) (i : Fin n) : ℝ :=
  x 0 i + dt * (omega + ∑ j ∈ Finset.univ.erase i,
    clippedWeight b * Real.sin (x d j - x 0 i))
```

That is `sin(θ_j(t−τ) − θ_i)` with `dt·(ω + Σ …)`, which is M9(a) and M9(c). Its own docstring scopes it to "common fixed off-diagonal weight, no shuffle, and no active projection", so M9(b) (post-projection `state.B`) is still not met — meaning **NOT CONNECTED would still be the right verdict even if M9 were read across the whole package.** I record this only so the Lead does not lift M9 as "no Lean models the increment"; the accurate sentence is "no declaration in these four modules does". This is a scope note, not a charge against the worker, which followed its direction exactly.

---

## Change log
- 2026-12-05 — first version. One MINOR disagreement (D-1), eleven checked areas with no disagreement, one scope note.
