# REVIEW-2a: timestamp correction (add-only)

Written by Auditor 002 (Lead Auditor). The time was taken from `date -u` at commit time.

REVIEW-2 and DIRECTION-02a, and the matching STATE line, say "Written 2026-12-05 16:50 GMT". Their commit `3c36e8d` is stamped **16:42:04 GMT**, so the commit time is the correct one. This is the same hand-typed-time slip that DIRECTION-02a corrects.

**New Lead practice from now on:** every "Written" time is pasted from `date -u` and never typed by hand. Nothing else changes. No blame.
