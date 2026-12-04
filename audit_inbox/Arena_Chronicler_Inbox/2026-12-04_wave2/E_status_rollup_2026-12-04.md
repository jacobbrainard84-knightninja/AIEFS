# E — refreshed status rollup, 2026-12-04

- **Stamp:** 2026-12-04T22:18:12Z (`date -u`, written immediately before this file's own commit)
- **Supersedes:** `2026-12-04_wave1/D_status_rollup_2026-12-04.md` (not edited; that file is frozen)
- **Sources:** `git ls-remote --heads origin` (20 heads), `gh pr list --state open`, `git log`
- **Snapshot.** Every sha is what the command returned at the stamp. Re-run before citing.

## Correction to the Wave-1 rollup

Wave 1 wrote that PR #61 merged "after the Lead's 19:50 GMT direction was written". **Both halves were wrong.** The
direction was written at **21:50 GMT** (`b7564c9`, committed 21:49:38), and #61 merged at **21:45:13** — five
minutes **before** the direction existed. So DIRECTION-01's fact block was stale when it was written; the staleness
was not caused by a later change. REVIEW-3 records the same thing against its author; this is the Chronicler's
correction of the report that misdated it.

## `main`

`17305c9` (2026-12-04, PR #61 merged 21:45:13 GMT). Tracked files: 3,153.

## Open pull requests (1)

| PR | Base | Head branch | Head | Opened |
|---|---|---|---|---|
| [#62](https://github.com/jacobbrainard84-knightninja/AIEFS/pull/62) | `main` | `research/h13-discrete-halanay` | `91d17e6` (moved since Wave 1 recorded `e426e88`) | 2026-12-04 21:42:47 GMT |

## Merged since the Wave-1 rollup

| PR | Base | Merged |
|---|---|---|
| [#63](https://github.com/jacobbrainard84-knightninja/AIEFS/pull/63) — Chronicler Wave 1 | `audit-inbox` | 22:09:58 GMT |
| [#64](https://github.com/jacobbrainard84-knightninja/AIEFS/pull/64) — Asym Wave 4 | `audit-inbox` | 22:10:54 GMT |

Neither touched `main`; `audit-inbox` is now `37e6869`.

## Live branch tips (20 heads, all of them)

| Branch | Tip | Note |
|---|---|---|
| `main` | `17305c9` | PR #61 merged 21:45:13 GMT |
| `audit-inbox` | `37e6869` | drop box; never merge into `main`. **Does not carry the root docs** — see `D_B_corrections.md` D3 |
| `research/h13-discrete-halanay` | `91d17e6` | PR #62 head; it moved during this wave |
| `wording/ledger-fixes-2026-12-04` | `4c25d5b` | PR #61 head, merged |
| `research/lean-gate-ema-radial` | `0602c77` | in progress, no PR |
| `research/arena-bundle` | `82a5a1f` | PR #52 merged as `daa977a`; branch kept |
| `research/h2-engine-invariants` | `cf340b4` | no PR |
| `research/h3-gap-tests` | `1ce14d2` | no PR |
| `research/h3-py-mutation` | `e4341ca` | no PR |
| `research/h7-spec-pins` | `e55b418` | no PR |
| `research/h9b-h16-envelopes` | `e35fd55` | PR #57 merged as `c210c69` (`gh pr view 57`) |
| `research/h10-gate-properties` | `84c1446` | PR #54 merged as `b5f7b2c` |
| `research/h12-hebbian-contrast` | `552d583` | PR #55 merged as `6eb2fb9` |
| `research/h17-wrapphase-toicomod` | `35803dc` | PR #56 merged as `4325e45` |
| `fix/validate-theta-history` | `2c71648` | no PR |
| `fix/arena-bundle-audit-notes` | `2ca6635` | no PR |
| `docs/freezing-report-fixes` | `660d536` | no PR |
| `arena/d4a487cc-aiefs` | `2af3859` | Arena working tree; **never merge it** |
| `arena/fdb04703-aiefs` | `dffe18a` | Asym lane; moved since Wave 1 (`28c32dd`) |
| `arena/52cc6689-aiefs` | this wave's branch | Wave 2 deposit; PR opened after this snapshot |

## Pending owner decisions (unchanged in substance)

1. **Do equivalent mutants ever count?** Open — `2026-12-04_DIRECTION-25-ADDENDUM.md` records M09 as an equivalent
   mutant and the strict count as 8.
2. **Arena intake acceptance.** Open; not accepted as of DIRECTION-01.
3. **Merge PR #61.** Resolved 21:45:13 GMT → `17305c9`.
4. **Merge the H13 branch once it has a PR.** Precondition met: #62 is open and has moved to `91d17e6`. Awaiting
   review and the owner.

## What this rollup does not do

No review of #62's content, no verdict on H13, no recommendation on the mutant policy, no branch-deletion advice.
"Not merged" means only that no PR from that head exists; whether a branch merged by another route is not shown here.
