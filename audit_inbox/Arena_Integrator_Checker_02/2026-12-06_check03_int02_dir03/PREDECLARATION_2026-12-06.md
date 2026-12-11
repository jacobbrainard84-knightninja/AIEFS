# AIC02 predeclaration — check of Arena_Integrator_02 DIRECTION-03

**Agent:** Arena_Integrator_Checker_02 (AIC02). **Stamp:** in the commit message (`date -u`).
**Subject:** `arena/3f1eb36a-aiefs`, commits **`36d13fb..2e852b0`**.
**Pin:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`; engine sha256 `ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede`.
**Direction:** `audit_inbox/Arena_Integrator_02/Lead Direction/2026-12-05_DIRECTION-03_hetero-queue.md`, read in full.

**This file is committed alone, before any delivery file under `audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/` is opened.** Its purpose is to fix, in advance, what I will check, what would make me disagree, and where I expect to be wrong.

---

## What I will do

1. **Verify the pin before using it.** Engine sha256, and the four module blobs, against the direction's table. If the blobs do not match the table, the table is the finding.
2. **Extract the declarations myself** from `git show 2c4a460:<path>` with my own comment-blanking, attribute-aware counter — the one I had to build after three failed cheaper methods in DIRECTION-02. Count `theorem` / `lemma` / `private` / `def` / `abbrev`, and check the direction's `#print axioms` line counts and `lines` per module.
3. **Check every line reference** in the worker's inventories and MIRRORS against my own extraction. Report the ratio, not just "OK".
4. **Check every quoted Lean block and every quoted engine line byte-for-byte** at the pin. Separately check whether any quote **overruns its declaration** — the D-1 defect I found in DIRECTION-02, which a substring test cannot detect. My method: for each quoted block, does its last non-blank line belong to the next declaration?
5. **Answer M15–M18 myself** from the Lean and the engine text, applying the falsifiers below verbatim, then compare to the worker's verdicts. Report each as agree / disagree, and say which limb decided it.
6. **Ledger**, three counts kept separate, strict same-fact, applying the direction's rule **as written** — rule 2 is *theorem names*, not all declaration names (my DIRECTION-02 error; do not repeat it).
7. **Process**: prediction-only commit first, folder confinement, timestamps from the commits, `#print axioms` lines counted not executed.
8. **Apply the REVIEW-2 lessons to my own checking, not only to the worker's delivery** — N2 (draft rows must carry no `artifact_status`, `evidence_scope` only as a "seats' call" suggestion), N3 (no "Does NOT say" entry may begin "Nothing about…" / "No claim about…"), N4 (quote the engine's init correctly), N5 (a quoted string is copied with a tool, never from memory). **In DIRECTION-02 I missed all four of these.** They are predeclared checks this time.

## What I will not do

Edit any file of the worker's, run any deposited script (including its extractor), run Lean or CI, run the engine, open a PR, grade, or sign off. Every file I write goes in `audit_inbox/Arena_Integrator_Checker_02/2026-12-06_check03_int02_dir03/`. My head commit gets reported at the end and I stand by.

---

## Falsifiers, copied mechanically from DIRECTION-03 lines 24–27

Copied with `sed -n '24,27p'` from the direction file, `sha256 a839bfea116a52815dee5c3b3064eabacaecfb709d1a21a52b8c3c9beb15ae2a`:

- **M15 (HeteroStepRef increment).** `phaseHeadW` / `phaseStepW` (from :30, :35) vs engine theta update `:830-839`. The module text says it mirrors the fixed-B unwrapped coupling at those lines and excludes modulo, shuffle, B dynamics and the gate. Does the sine term match (sign, i/j roles, delayed slot)? **DIFFERS** if the sign, index roles, or delay slot do not match the engine, or if a MIRRORS verdict ignores the excluded wrap (`np.mod` at `:836-839`).
- **M16 (ReachableQueue delay and step).** `head` `:78-81` uses oldest history `0` and current theta, `W i j * Real.sin (history 0 j - theta i)`; `step` `:83-85` wraps with `toIcoMod` and `shift` `:43-45` drops the oldest and appends the new theta (index 0 oldest, `d` newest). Engine: `delayed = state.history[0]` `:831`, coupling `:833-835`, `np.mod` `:836-839`, append and `pop(0)` `:842-844`. **DIFFERS** if the index convention, sine sign/roles, wrap, or shift (append newest / drop oldest) does not match.
- **M17 (HeteroGuard constants).** `engine_constants_safe` `:40-42` is `(1/100) * ((1 - 1/20 + 1/10^9) / (3/2)) < 1`. Engine frozen values `:64-86`: `FROZEN_DT = 0.01`, `FROZEN_A = 1.0`, `FROZEN_DELTA = 0.05`, `FROZEN_GAP_TOL = 1e-9`, `FROZEN_Q = 1.5`. Capacity on the engine is `(a - delta) / q` at `:166-169` (no `+ tol`). The module says this is not the float64 guard. **DIFFERS** if the rationals do not equal those frozen constants, or if a MIRRORS verdict treats this as the live float64 gate.
- **M18 (QueueComposition).** This maps a `ReachableQueue` state into `MatrixPhaseBridge.engineStep`. If it only composes Lean modules already covered by M15–M17, **NOT CONNECTED** to the Python engine is acceptable with evidence. **DIFFERS** if it claims a direct engine match that the text does not support.

---

## My predictions, recorded before opening the delivery

These are priors, not findings. I have **not** read the delivery. I have read the direction, which quotes some of the module text; that is the only basis for these, so most of them are weak and I say so.

| Mirror | Prediction | Confidence | What would move it |
|---|---|---|---|
| **M15** HeteroStepRef increment | `MIRRORS (conditional)` | moderate | The direction quotes the module as mirroring the fixed-B unwrapped coupling. I expect the sine term to match and the verdict to be conditional because of the excluded wrap (`np.mod` `:836-839`), shuffle, B dynamics and gate. **DIFFERS** if the delayed slot is `history 0` in a place the engine reads current theta, or if the verdict forgets the wrap. |
| **M16** ReachableQueue delay/step | `MIRRORS (conditional)` | moderate | The direction states `head` uses `history 0` and the engine's `delayed = state.history[0]`; index 0 oldest both sides. The risk limb is the `shift` direction (drop oldest, append newest) and the `toIcoMod` wrap. **I expect the wrap to be the place a verdict goes wrong**, either by ignoring it or by claiming the engine wraps where it does not. |
| **M17** HeteroGuard constants | `MIRRORS (conditional)` | **weak** | I will recompute the rational exactly: `(1/100)·((1 − 1/20 + 1/10^9)/(3/2)) < 1`. Note the `1/10^9` additive term — the engine's capacity is `(a − δ)/q` with **no** `+tol` (`:166-169`), so if the module's rational needs the tolerance to be safe, the honest verdict may be **DIFFERS on a hypothesis limb** or a `MIRRORS` that must carry the caveat. I do not predict which; I flag it as the most likely site of a real disagreement in this wave. |
| **M18** QueueComposition | `NOT CONNECTED` | moderate | It composes Lean modules. **DIFFERS** only if the text claims a direct engine match. |

**I expect to be wrong about at least one of these**, and I expect my errors to be the same class as last time: too quick to call a thing a disagreement. **If I find myself writing a disagreement, I will first re-read the direction's rule text and the worker's exact sentence, with the file open, before writing it down.** That check is now mandatory for me because I failed it twice in DIRECTION-02.

## NOT BLIND

Seen before this commit:
- **DIRECTION-03 in full** (it is the direction under test, and it quotes module text and engine lines — so I am not blind to *some* of the subject matter).
- Everything from DIRECTION-01 and DIRECTION-02, including now: `REVIEW-2`, `REVIEW-2a`, `DIRECTION-02a`, and the worker's `2026-12-05_REVIEW-2_ACK_corrections.md` (all read **after** my DIRECTION-02 findings were pushed at `c146256`).
- **`REVIEW-1_test.md`** — I have **not** read it. Its rules N1–N5 are known to me only as restated inside DIRECTION-02, REVIEW-2 and the ACK.
- My own tools and `CAPABILITY_AND_LIMITS.md`.

**Not seen at the time of this commit:** any file under `audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/`, any `REVIEW-3` or `DIRECTION-03a` if one exists, and the bodies of the four modules.

## NOT RUN

Nothing yet — no Lean, no CI, no engine, no deposited script. This file contains no result.

## Change log
- 2026-12-05/06 — first and only version, committed before opening the delivery.
