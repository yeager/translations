# Separate-review rejection cache

Batch 445 failed exact signed-source validation. The processor records a rejection tied to the batch, review, QA and signed release, retrying if any changes. Transient errors remain retryable. Three unit tests pass.
