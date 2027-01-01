# Fetch failure handling

HTTP 502, 503 and 504 at fetch time are recorded as pre-translation failures and trigger shared backoff. Uncertain translation POSTs still require readback. Four focused tests passed.
