# Wave 4 segment: prose-level ledger adjudication

Written 2026-12-05T12:17:18Z GMT (`date -u`). Subject `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`. This add-only segment supersedes the UNREVIEWED prose result in `LEDGER_2026-12-05.md`; that file is unchanged. Predictions are **NOT BLIND**.

## Rule and search scope

A **prose-described candidate** must state the same mathematical conclusion, under comparable hypotheses, as a specified theorem in the four-module batch; merely mentioning the same topic, an assumption, a different observable or a different empirical result is not enough. Even an accepted prose candidate would be a related description, **not** a source-path citation or evidence that the row's author intended this theorem. This is a narrow interpretive rule; another reasonable broader rule may count topical relationships differently.

The exact-term scan covers all **13 fields of all 80 rows** in `registry/claims.csv` at `2c4a460`, using the four full paths, basenames, qualified module names and all 120 theorem names with token boundaries; the JSON records per-theorem hits. For prose triage I also searched every field in those same 80 rows for the terms/patterns `pairwise lock`, `pair lock`, `shared rate`, `common rate`, `coherence` near `bound`, `speed`, `increment`, or `exponential`, `unit modulus`, the `2(1-alpha)` shape, `1213`, `1214`, `2427`, `4031`, `0.00114`, `geometric` near `coherence` or `EMA`, and `phase-lock`, and read the six named candidate rows below. Spellings, punctuation and unsearched paraphrases can escape that triage; the prose result is a **scoped adjudication**, not a proof of absence from arbitrary language.

| Rule @ `2c4a460` | SUPPORT | CAVEAT / hit | NONE / no hit | Qualification |
|---|---:|---:|---:|---|
| File-level exact path/basename/module | 0 | 0 | 120 | SUPPORT requires a full path in `supporting_artifacts`; no file-name or qualified-module hits in the all-field scan. |
| Literal theorem-name | 0 | 0 | 120 | No name hits among the 120 names in the all-field scan; collision adjudication was therefore unnecessary within that scope. |
| Prose-described, narrow candidate rule above | 0 | 0 | 120 | No same-conclusion candidate identified in the specified prose triage; 120 means not identified in this scope, not a universal semantic absence. |

The predicted 0 / 0 / 120 at `2c4a460` agrees with these three scoped rules, but was **NOT BLIND** to the Lead's quick grep and is not independent evidence. All individual file-level coverage labels remain NONE within the stated scope; actions are proposals only.

## Named topical rows checked

| Row at `2c4a460` | Adjudication under the narrow prose rule |
|---|---|
| `AUD-RATELAW` | Assumes phase-locked components for a conditional **weight-sector multiplier**; that is not the FrequencyLock theorem's conditional pair-input constancy or coherence lower bound. Related hypothesis, not the same conclusion or a citation of these four modules. Its unexplained residual remains **UNEXPLAINED**. |
| `REJ-LOCK-03` | Rejects bare zero-sum oscillator-frequency locking without a rotating frame; it does not state these pair-lock theorems or their hypotheses. Its rejected status is not changed here. |
| `RES-FREEZE-GATED` | Gives conditional support-freezing certificates and says phase-locking remains open; it does not state the specific pairwise-lock coherence theorem or the unit-input speed bound. Its documented Lean caveat points to other files. |
| `RES-FREEZE-NOVELTY` | Assesses literature on phase-locking and coupling convergence, including continuous-time results; it does not describe the same discrete pairwise coherence theorem. This is topical overlap, not promotion of a literature claim. |
| `AUD-SLOWPOLE` | Quarantines a unique-EMA-slow-pole claim in an inadequate state-space model; it is not the CoherenceMotion unit-input speed bound or alpha pin. Its quarantined scope remains unchanged. |
| `S14` | Retires a loop-gain interpretation of a relative-retention factor; it does not state the CoherenceMotion exponential coefficient identity or speed bound. Its retired scope remains unchanged. |

`registry/artifacts_current.csv` independently lists the four source paths as `worktree` / `not_in_snapshot` at `2c4a460`; this is an artifact inventory fact, not ledger support. No registry edits or artifact-status proposals were made. Engine, Lean build, axiom checks, research tests and mutation harness: **NOT RUN**.
