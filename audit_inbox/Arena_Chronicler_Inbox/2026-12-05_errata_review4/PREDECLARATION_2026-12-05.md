# Predeclaration — errata on the Chronicler's Wave 2 record

- **Stamp:** 2026-12-05T01:37:17Z GMT (`date -u`)
- **Wave:** a corrections-only wave. No research claim is made, nothing is re-run against the engine or Lean.
- **Subject:** the Chronicler's own Wave 2 deposit (`audit_inbox/Arena_Chronicler_Inbox/2026-12-04_wave2/`,
  PR #65 → `63b3b26`) and the figures carried in the notes around it.

| Field | What to write |
|---|---|
| Question we ultimately care about | Does the record match the tree — is every number, sha, path and file name the Chronicler publishes checkable at the ref it cites? |
| Claim this work can establish | Four specific items in the Wave 2 record are wrong or misleading and are corrected here, each with the command that shows it: (1) the evidence file `a_n2_test_old_code_fails.txt` does not record a failure; (2) REVIEW-3's own commit is `7982210`, not `37e6869`; (3) the `.lean` file counts carried as 41 and 40 do not reproduce — the tree has 61 at `f1ea145` and 60 at `17305c9`; (4) `audit_inbox/briefing/STATE.md` exists on `audit-inbox` but not on `main`, so the missing-path finding is ref-scoped. |
| What we assume rather than establish | That a named ref's tree is the record; that commit times are the record for stamps; that a file's name is meant to describe its content. Not assumed: that any substantive Wave 2 finding (the seven suppressed false positives, the dead test, the row counts) is affected — this wave re-checks none of them. |
| What would count as progress on the larger question | The Leads can retire the 41/40 figure and the misleading evidence name without re-deriving them, and the Chronicler stops republishing numbers it has not re-measured. |
| Strongest sentence we may publish if this passes | "Four items in the Chronicler's Wave 2 record do not survive checking against the tree and are corrected here; I did not re-audit the substantive claims those items support." |
