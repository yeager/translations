# DDTP review batch finalization

The user timer checks source-reviewed batches numbered 727 onward every 15 minutes after the previous run. It requires a current five-tool QA report and an exact saved readback receipt for each candidate, or an explicitly recorded replacement with matching source and candidate hashes. Incomplete batches remain queued.

For resolved batches, the service writes receipts, checks public visibility at a paced interval, and archives the evidence to yeager/translations using the shared publisher lock, SHA-256 manifest and secret scan. A pending public check is recorded as pending. The service does not cast review votes or claim publication from a saved submission.

Run `python3 ddtp_finalize_review_batches.py --dry-run` to inspect eligibility and `python3 -m unittest -v test_ddtp_finalize_review_batches` to test disposition handling. The systemd units use the local workspace path and require adjustment on another host. Existing submission workers and their shared lock remain responsible for network pacing.

The submission snapshot is revalidated under the shared lock after waiting. The resume helper waits for higher-priority batches and distinguishes an active writer from an interrupted attempt.

The finalizer also handles model-generated batches from 523 onward when exact review evidence identifies the batch, source and candidate. Already archived batch files are skipped, including those stored in grouped archives. Model-generated batches include their review evidence and workbench source in the archive.
