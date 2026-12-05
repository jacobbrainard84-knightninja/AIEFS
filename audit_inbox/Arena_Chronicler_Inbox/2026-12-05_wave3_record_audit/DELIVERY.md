# Delivery record — wave 3

- **Stamp:** 2026-12-05T02:26:05Z GMT (`date -u`)
- **Branch:** `arena/52cc6689-aiefs`, no PR, nothing pushed to `audit-inbox` or `main`.
- **Ref everything is pinned to:** `main` `2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b`.

## Commits in this wave

| Commit | What |
|---|---|
| `4107dd3` | merge of `origin/audit-inbox` `4ac1d40` (a merge, not a fast-forward: this branch also carries the errata commits) |
| `dc9195b` | **predeclaration only** — `PREDICTION.md`, no findings |
| `8d0bb0c` | (a) and (b) + `evidence_files/a_list_sizes.txt`, `b_current_status_runs.txt` |
| `265436f` | (c) + `evidence_files/c_kn_audit.txt` |
| `75038ac` | (d) + `SUMMARY.md` + `evidence_files/d_rows_vs_main.txt` |

Add-only throughout: no earlier deposit was edited (`2026-12-04_wave2/`, the handoff folder and the errata folder
are untouched by this wave), and the only files this wave adds are in this folder.

## Also on this branch, reviewed with this delivery

- `268e99a` — the errata item-3 correction (41/40 are the GateCore directory counts). Not rewritten here.

## NOT RUN

Lean build, `check_lean_kn.sh`, `lean_mutation_check.py` (read, never imported or executed), the engine, `pytest`.

## Head

The head sha at delivery is stated in the message that accompanies this wave, not here — a file cannot name the
commit that contains it.
