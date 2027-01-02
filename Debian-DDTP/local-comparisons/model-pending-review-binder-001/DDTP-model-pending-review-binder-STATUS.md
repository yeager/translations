# Guarded local model_pending review binding

`ddtp_bind_model_pending_review.py` is an opt-in local queue metadata binder. It requires a real author semantic comparison and a separate Malin-role review, both bound to the exact candidate and signed English. It checks all five current QA tools, exact release, untouched model_pending item and evidence, then uses a SQLite compare-and-swap update. It does not submit or vote on DDTSS. A later import step may promote the locally compared revision only if its own evidence gates pass.

The independent reviewer may use different substantive prose than the author. Both observations are verified against exact source, candidate, batch, QA and report hashes. Focused tests: `python3 -m unittest -v test_ddtp_bind_model_pending_review.py test_ddtp_bind_separate_local_review.py test_ddtp_import_compared_drafts.py test_ddtp_bound_separate_import.py` (17 passed).

No existing queue record was bound by this change. Batch 010 needs genuine per-row author and independent reports before using `--apply`.
