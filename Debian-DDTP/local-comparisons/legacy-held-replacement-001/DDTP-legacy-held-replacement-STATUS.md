# Guarded local replacement of incorrect or QA-held legacy drafts

`ddtp_replace_legacy_held.py` replaces an exact locally held `needs_check` revision only after an old independent review proves it incorrect, or proves it equivalent while an exact five-tool QA report contains warnings. A new author comparison plus a separate Malin review must prove the corrected candidate equivalent. It verifies old batch/QA hashes, current signed English, current five-tool QA, no publication and no live or account receipt. SQLite compare-and-swap supersedes the old item and inserts the new one as `qa_pending` in one transaction.

This is local queue metadata only. It never writes to DDTSS. Four focused replacement tests cover dry run, replay, changed status/item/evidence, published text and mismatched old warning evidence.
