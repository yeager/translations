# Peach submission ledger

Compared the latest locally recorded submission per component/key with live Weblate exports. 285 matched the latest batch with recorded full verification. 34 have an unverified latest submission and are classified separately.

Batch ordering uses local manifest modification times. Verification is based on per-component submission summaries, so partial batches require individual rechecking. A live match does not establish independent approval. In the fragment-spacing batch, Weblate removed trailing spaces in sampled server entries. These edits should not be repeatedly submitted without resolving the storage behavior.
