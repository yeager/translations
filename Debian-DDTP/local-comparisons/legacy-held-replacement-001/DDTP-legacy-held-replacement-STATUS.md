# Guarded local replacement of incorrect legacy drafts

`ddtp_replace_legacy_held.py` replaces an exact locally held `needs_check` revision only after an old independent review proves it incorrect and a new author comparison plus a separate Malin review prove the corrected candidate equivalent. It verifies the old report's batch and QA hashes, current signed English, all five current QA tools, no publication and no live or account receipt. SQLite compare-and-swap supersedes the old item and inserts the new one as `qa_pending` in one transaction.

This is local queue metadata only. It never writes to DDTSS. Three focused replacement tests cover dry run, replay, changed status/item/evidence and published text; the binder and importer tests remain passing. No actual legacy revision was replaced when this code was archived.
