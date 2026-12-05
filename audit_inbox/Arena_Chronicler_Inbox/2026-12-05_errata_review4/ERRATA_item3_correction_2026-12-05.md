# Correction to my own errata, item 3: 41/40 do reproduce, as GateCore directory counts

- **Stamp:** 2026-12-05T02:07:30Z GMT (`date -u`)
- **Add-only.** This does not edit `ERRATA_2026-12-05.md` (reviewed CLEAN WITH NOTES, lifted at `124c580`); it
  corrects it here. Evidence: `evidence_files/errata_item3_counts.txt`.
- **Reviewer's finding.** Item 3 was right that the whole-tree counts are 61/60, and wrong to call 41/40
  unreproducible: they are the GateCore directory counts.

## What I got wrong

Item 3 said: *"I could not reconstruct any scope that yields 41 or 40 — not `lean/`, not
`lean/AIEFGateCore/**` (42), not the non-`Pinned` subset (38). I therefore withdraw the numbers."*

The comparison was wrong at the pair level, not the scope level. I measured `lean/AIEFGateCore/**` **at `f1ea145`
only** (42) and then tested it against the quoted **pair** 41/40. The pair matches the directory **one level down**,
and I never checked 40 at the earlier ref. Measured, both refs:

| Scope | `17305c9` | `f1ea145` |
|---|---|---|
| `lean/AIEFGateCore/AIEFGateCore/**` (incl. `Pinned/`) | **40** | **41** |
| …`/AIEFGateCore/AIEFGateCore/` (no `Pinned/`) | 36 | 37 |
| …`/AIEFGateCore/AIEFGateCore/Pinned/` | 4 | 4 |
| `lean/AIEFGateCore/*.lean` (the one root file) | 1 | 1 |
| `lean/AIEFGateCore/**` (root + package) | **41** | **42** |
| whole tree | 60 | 61 |

So both quoted pairs are real, at adjacent scopes:

- **40 / 41** = `lean/AIEFGateCore/AIEFGateCore/**`, **including** its `Pinned/` subdirectory.
- **41 / 42** = the same, **plus** the single root file `lean/AIEFGateCore/*.lean`.

The pair moves by exactly one because the tree gained exactly one file inside that package between the two refs
(36 → 37 excluding `Pinned/`), which is also the +1 in the whole-tree 60 → 61.

## The corrected sentence to use

> 41 `.lean` files at `f1ea145` and 40 at `17305c9` are the counts for
> `lean/AIEFGateCore/AIEFGateCore/**`, including its `Pinned/` subdirectory. Adding the single root file
> `lean/AIEFGateCore/*.lean` gives 42 and 41. The whole tree at those refs is 61 and 60.

**I withdraw the withdrawal.** The numbers 41/40 were never wrong and must not be retired; what was wrong was my
"unreproducible" claim, which is the error this file corrects.

## What still stands from item 3

- Whole-tree **61** at `f1ea145` and **60** at `17305c9` — confirmed by the reviewer.
- The cross-ref trap: `audit-inbox` refs `37e6869` and `7982210` carry the archive tree and have **816** `.lean`
  files, so any `.lean` count that crosses refs must name the ref **and** the scope. The table above is the shape
  such a count should take.

## Lesson kept

A count is only a number once its scope and its refs are both named, and a scope must be tested **at every ref it is
quoted for** — not at one ref and compared against a pair. Items 1, 2 and 4 were accepted as written; item 3's
numbers stay, item 3's conclusion is retracted here.
