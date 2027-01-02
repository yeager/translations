# Correction queue cadence

Reduced the inactive interval from 7m30s to 3m45s. Each invocation still submits at most one verified correction through the shared paced write gate. Existing service locks and retry conditions remain in effect.
