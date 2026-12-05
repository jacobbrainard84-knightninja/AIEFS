# (a) `lean/AIEFGateCore/README.md`: `KNOWN_SURVIVORS` contradicts itself — DONE

- **Subject:** `main` `2c4a460`, `lean/AIEFGateCore/README.md` (73 lines, 23,762 bytes)
- **Status:** **DONE.** The contradiction is real, one sentence is stale, and it can be dated to a PR.
- **Not run:** the mutation script. Everything below comes from reading its source at the named refs.
- **Stamps:** this file's work was done 2026-12-05 after 02:20 GMT; the wave's stamp is in `PREDICTION.md`.

## 1. Both phrases, verbatim, with positions

Both sit on **line 70**, which is 3,906 characters / 3,991 bytes long:

| Phrase | Chars into L70 | Bytes into L70 | Verbatim |
|---|---|---|---|
| P1 | 2,245 | 2,295 | "and `KNOWN_SURVIVORS` is empty (the former survivor S1 is the counted M55)." |
| P2 | 3,461 | 3,537 | "the documented survivor M321 (`6/5` → `123/100`, a true strengthening, predeclared SURVIVE; `KNOWN_SURVIVORS` is no longer empty)." |

Commands: `git show 2c4a460:lean/AIEFGateCore/README.md`, then a character scan of line 70 and `grep -bo` on the file
(line 70 starts at byte 19,558; the phrases are at bytes 21,853 and 23,095).

**Discrepancy with the Lead's/R001's numbers, stated rather than smoothed.** Researcher 001's check (`4ac1d40`) gives
2,263 and 3,479 of a "3,992-character line". My figures are 2,245/3,461 of a 3,906-character (3,991-byte) line. The
line length differs by one, which is the newline (chars + `\n` = 3,907; bytes + `\n` = 3,992, so R001's "3,992" is
**bytes including the newline**). The two offsets are 32 and 58 bytes earlier than mine and I cannot reconstruct the
anchor they used. Nothing turns on it — both agree the phrases are on one long line, in this order — but if the Lead
plans to publish offsets, mine are reproducible with the command above and R001's are not, yet.

## 2. What the list actually holds at `2c4a460`

From `research/lean_gate/lean_mutation_check.py` at `2c4a460`, line 1211 onward — **read, not imported**:

```python
KNOWN_SURVIVORS = [
    ("M321_binding_witness_l1_six_fifths_to_123_100", "GateContraction.lean",
     [("    6 / 5 * l1 B3 B3' < l1 (stepM", "    123 / 100 * l1 B3 B3' < l1 (stepM", 1)]),
]
```

**One entry: M321.** The list is **not empty**. It was already non-empty at `c210c69` (the same single entry), so this
is not a 2c4a460-only state.

## 3. Which sentence is stale, and since which PR

Method note first: `git log -S` finds **nothing** for either phrase, because both arrived on `main` through **merge
commits**, and pickaxe does not diff merges. I therefore walked every commit that touches the file (48 of them) and
every commit on `main`'s first-parent chain, testing each version for both phrases. That is the only reason the
dating below exists.

| Sentence | Reaches `main` at | Time (GMT) | Verdict |
|---|---|---|---|
| **P1** "`KNOWN_SURVIVORS` is empty (… S1 is the counted M55)" | **PR #31** (`26671e0`) | 2026-11-14 13:44:49 | **STALE** — false from 2026-11-28 on |
| **P2** "`KNOWN_SURVIVORS` is no longer empty" (M321) | **PR #57** (`c210c69`) | 2026-11-28 07:40:14 | current |

P1 was **true** between the two: after S1 was converted into the counted definition mutant M55 (PR #31) and before M321
was added (PR #57). It became false the moment M321 landed, and nothing has revised it in the seven `main` commits
that have touched the file since.

**A sharper point, independent of dates:** line 63 of the *same file* already says the list has **"1 `KNOWN_SURVIVORS`"**
on `c210c69`. So the file has contradicted itself within one line and its neighbour since PR #57, not merely "before
and after".

## 4. Line 63's counts: refs and what they are

Line 63, verbatim in the parts that matter:

> "On `main` c210c69, `research/lean_gate/lean_mutation_check.py` lists 135 entries in `MUTANTS`, 91 in
> `DEF_MUTANTS`, 23 `EQUIV_CONTROLS`, 4 `TYPO_CONTROLS` and 1 `KNOWN_SURVIVORS` (counted by importing the script; this
> is a list size, not a fresh mutation run). With H13 merged, the same count gives 143 `MUTANTS` and 95 `DEF_MUTANTS`
> (238 in total)."

- **135 / 91 / 23 / 4 / 1: labelled with their ref** — "On `main` c210c69". ✓
- **143 / 95: NO ref.** They are labelled only by a condition ("With H13 merged"). They are the values at `2c4a460`,
  but a reader in a later tree cannot tell which commit they describe. **This is the one labelling gap on the line.**
- **All of them are list sizes, not mutation runs**, and the file says so in the same sentence ("counted by importing
  the script; this is a list size, not a fresh mutation run").
- **"238 in total"** is the sum of the two lists (143 + 95). It is not the total of all six lists: with
  `STATEMENT_PIN_MUTANTS` 2, `EQUIV_CONTROLS` 23, `TYPO_CONTROLS` 4 and `KNOWN_SURVIVORS` 1 the six come to **268**.

Reading the source text and counting entries per list reproduces every number: at `c210c69` 135 / 91 / 23 / 4 / 1, at
`2c4a460` 143 / 95 / 23 / 4 / 1 (`evidence_files/a_list_sizes.txt`; method: count lines beginning with four spaces
and `("` inside each `NAME = [` block; single-line lists counted on their own line). I did **not** import or run the
script, so this corroborates the *list sizes* only — the mutation **outcomes** remain NOT RUN.

## 5. Proposed replacement sentence (one)

Replace P1 with:

> **`KNOWN_SURVIVORS` is not empty: it holds the single documented survivor M321 (`6/5` → `123/100`, a true
> strengthening, predeclared SURVIVE). The former survivor S1 is not in the list — S1 is the counted definition
> mutant M55.**

Optional second one-liner, for the ref gap in §4 (**not** required by the direction, offered because it is the same
line's other defect):

> Change "With H13 merged, the same count gives 143 … and 95 …" to "At `2c4a460` (H13 merged), the same count gives
> 143 `MUTANTS` and 95 `DEF_MUTANTS` (238 in the two lists together)".

## 6. Red team

- **Still true if the list changes again?** The sentence is true of `2c4a460` and says so by naming the contents; it
  will need editing whenever `KNOWN_SURVIVORS` changes, exactly as P1 did. That is unavoidable and is why it should
  name the ref or live next to the count in line 63, which already tracks the list size.
- **Contradicts anything else on `main`?** No. Line 63 says 1 entry; the script's own comment above the list says
  M321 "is predeclared SURVIVE and listed in `KNOWN_SURVIVORS`"; the script defines the list with that one tuple.
- **Reverse test:** if P1 were the correct sentence, the script would have to define `KNOWN_SURVIVORS = []` at
  `2c4a460`. It does not; it has one tuple. So P1 cannot be right at this ref under any reading.
- **Word "empty" elsewhere:** `git grep -c "is empty"` at `2c4a460` in this file returns only P1 (1 hit) — the other
  "empty" sentences in the repository are unrelated (`git grep -n "is empty" 2c4a460` shows 20 files, none about this
  list); not counted as evidence here.
