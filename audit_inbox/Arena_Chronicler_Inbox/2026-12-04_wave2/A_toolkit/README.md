# A — the fixed toolkit copy (items a and b)

- **Base:** the Wave-1 copy delivered in PR #63 (`2026-12-04_wave1/A_toolkit_fix/chronicler/`), itself a copy of
  `chronicler/` at `audit-inbox` `a7024c8`
- **Changed files:** `chronicler/checks.py`, `chronicler/tests/test_chronicler.py`. Nothing else differs from PR #63.
  `facts.py` and `docs.py` are byte-identical to PR #63. **Root `chronicler/` is untouched.**
- **Collected tests:** 42 → **45** (`evidence_files/g_test_counts_{before,after}.txt`), decomposed 40 + 2 (Wave 1 N1) +
  1 (real N2) + 2 (item b rejecting tests)

## Item (a): the N2 test is real now

In PR #63 the test was indented inside the module-level helper `_git`, after its `return`, so Python never defined
it: `Ran 42 tests`, no `history_depth` line, and the "three new tests" claim in Wave 1's SUMMARY was wrong (it
counted `def` lines, not collected tests).

It is now a method of its own class, `TestHistoryDepth`, and it builds a temporary repository where the two refs
have **different** counts:

```
4 commits on main -> git branch short HEAD~2
HEAD  = 4 commits
short = 2 commits
history_depth("short")["commits"] == 2   # the assertion PR #63 never made
history_depth("HEAD")["commits"]  == 4
history_depth("no-such-ref")["commits"] == 4  # falls back to HEAD
```

The toolkit is pointed at the fixture with `CHRONICLER_REPO` (its documented override), not by `chdir` and not by
copying files, so the assertion is about the fixture and nothing else.

**It fails on the old code, two ways** (all three in `evidence_files/`):

| Run | Against | Result |
|---|---|---|
| `a_n2_old_root_fails.txt` | root `chronicler/facts.py` (`history_depth()` takes no ref) | `TypeError: history_depth() takes 0 positional arguments but 1 was given` — FAILED (errors=1) |
| `a_n2_old_headcount_fails.txt` | mutant that keeps the new signature but counts `HEAD` | `AssertionError: 4 != 2` — FAILED (failures=1) |
| `a_n2_test_old_code_fails.txt` | Wave 1's `A_toolkit_fix/chronicler/facts.py` | **OK** — and that is the point: Wave 1's *code* was right; the defect was that its test was never collected. Run against the code that existed before the fix (root `chronicler/`, and the `HEAD`-counting mutant), it fails. |
| `g_test_counts_after.txt` | this copy | 45 tests, OK |

The second row is the one that matters: it shows the assertion *discriminates between refs* rather than merely
touching the function. The mutant is a one-line edit in a throwaway copy under `<scratch>`, not in the deposit.

## Item (b): the seven false positives

**Cause, confirmed:** `in`, `at`, `from` were in `ASSERT_CUE`, so an output instruction ("Write X **in** the run
directory") looked assertive and the name was reported.

**Fix (three parts):**

1. `ASSERT_CUE` loses `in`, `at`, `from` and gains `refer|refers|referring|reference|referenced` — "refer to
   `ghost3.md`" points at a name and REVIEW-3 requires it reported.
2. `MENTION_CUE` gains `written|output|outputs|emitted`, and `e.g.` gets its own alternation branch, because `\b`
   after a `.` never matches (that is why the `e.g.` cue was dead).
3. The adjacency window is now the **final clause only**, with a fallback to the clause before a separator when the
   final one is bare ("`Output: \`x\``"). The Wave-1 window spanned six raw words, which let a `write` in an
   earlier clause suppress a name that a later clause points at.

**A false negative nobody had reported.** Running the row table against PR #63's `checks.py` shows not seven but
**eight** mismatches: `Do not write anything. Full details: \`ghost5.md\`.` was *suppressed* by Wave 1 — a
missed report, which is worse than the seven false reports. The narrowed window fixes it, and
`test_b2_assertive_rows_still_reported` now pins it. REVIEW-3 lists that row as reported in the reviewer's
re-implementation; my code was not doing it.

Per-row before/after for all 23 rows: `../B_n1_rows.md` and `evidence_files/b_rows_before_after.txt`
(**0 mismatches after, 8 before**).

## How to run this copy (Wave 1 got this wrong)

`python3 -m` puts the **current directory** first on `sys.path`. Run from the repository root with
`PYTHONPATH=<copy>` and you import the root `chronicler/`, not the copy — which is exactly what happened to the
Wave-1 evidence runs. Reproduced:

```
$ cd <repo> && PYTHONPATH=.../2026-12-04_wave1/A_toolkit_fix python3 -c "import chronicler; print(chronicler.__file__)"
<repo>/chronicler/__init__.py          <- the root copy, unpatched
```

Also note `util.repo_root()` defaults to the **package's parent directory**, not the shell's cwd, so a copy inspects
itself unless told otherwise. Run it like this:

```
cd <scratch> && CHRONICLER_REPO=/path/to/checkout PYTHONPATH=/path/to/A_toolkit \
  python3 -m chronicler.cli check --ref <sha> -v
```

and print `chronicler.__file__` in the evidence header. Reports produced with this wave's runs say both.

## Not done here

- No Lean, no `pytest` (not installed), no engine, no other agent's script.
- `x/../` still reported as a path form (known Wave-1 limit, unfixed, still unfixed).
- `reliable` still requires `not shallow`; on this shallow clone it stays false for every ref. REVIEW-3 is right
  that the N2 change only bites on non-shallow clones with a short `HEAD`.
