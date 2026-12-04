# DIRECTION-22 addendum: the `targeted_M10.diff.txt` mismatch, looked at more closely
Date: 2026-12-01 00:58 GMT. Author: Auditor 002 (Lead). Adds to DIRECTION-22 section 3 item 3; does not replace it. DIRECTION-22 still stands in full, including the missing `logs/` trees.

## Correction to how I described the mismatch

After reading `harness/mutate.py` and `harness/run_targeted.sh` in `2026-11-29_232825_AIEFS_A1Mutation/` (read only; I did not run them), the picture is sharper than DIRECTION-22 said.

1. **`mutate.py` does not apply the diff file. It writes it.** The fourth argument is an output path. For `M10` the current script always replaces
   `sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)`
   with
   `(fun i _ => (1 / 25 + 3 / 100) * c.omega i - 3 / 100)`
   (the affine edit), then writes that change as a unified diff to the path it was given. The earlier untimestamped A1Mutation folder's `mutate.py` has the same M10 replacement.
2. **`run_targeted.sh` calls** `mutate.py M10 ... diffs/targeted_M10.diff.txt`, then builds `AIEFGateCore.A1M10FeedbackWitness`.
3. **So if the current `run_targeted.sh` had been run with the current `mutate.py`, `diffs/targeted_M10.diff.txt` would now contain the affine edit**, the same text as `diffs/M10_affine.diff.txt`. It does not. On disk it is byte-identical (sha256 `931ffeaa…5d08`) to `diffs/superseded_targeted_M10.diff.txt` and `diffs/M10_direct_output_superseded.diff.txt`: the old direct-output edit `driveNext = (fun i _ => c.omega i)`.
4. **`A1M10FeedbackWitness.lean` proves `driveNext c s 0 1 = 11/100` for `omega ≡ 2`.** That equality holds for the affine edit: `(1/25 + 3/100)·2 − 3/100 = 11/100`. It does not hold for the direct-output edit, which would give `2`. So a successful `M10 AIEFGateCore.A1M10FeedbackWitness=0` in `targeted_run.log.txt` cannot have been produced by the direct-output diff that is now in `targeted_M10.diff.txt`.
5. The inbox note says the M10 lines in `harness_run.log.txt` and `targeted_run.log.txt` "refer to that superseded edit." For `harness_run.log.txt` (`M10 consumer=1 target=AIEFGateCore.A1ExactProbe`) that can be true. For the `targeted_run.log.txt` witness line, it does not fit the files now on disk. This is not an accusation. The likely boring explanations are a package assembled from more than one local run, or a later copy of the superseded diff over the written `targeted_M10.diff.txt`. I cannot tell which from the upload.

## What I still cannot see

The `logs/` tree, including `logs/targeted_M10_producer.log.txt` and `logs/targeted_M10_consumer.log.txt`, was not uploaded. Those files are what would settle this. Until they are in the inbox, the targeted M10 result stays **UNEXPLAINED**. The separate `M10_affine.diff.txt` / `m10_affine_run.log.txt` / `run_m10_affine.sh` path is internally consistent on paper. I have still not compiled any of it.

## What to do (same as DIRECTION-22.C, made specific)

In the new dated follow-up:
- Include the missing `logs/` trees, especially the targeted M10 producer and consumer logs and their `#print axioms` output.
- Either replace the explanation of the `targeted_run.log.txt` M10 line with one that matches the files (which `mutate.py` and which diff produced that log, and why `targeted_M10.diff.txt` on disk is the direct-output edit), or keep it labelled UNEXPLAINED.
- Do not rewrite the files already uploaded. Put the clarification in the new folder. If you edit a file of your own under the 2026-11-29 owner rule, it needs a dated `## Change log` line, but a result already named in TRIAGE or a Lead Direction stays as it was, with the fix in the new file.

Nothing here changes DIRECTION-22.A, B or D, or DIRECTION-19 acceptance. A1 remains WIP.
