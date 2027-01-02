# Live semantic checkpoints

The previous worker reached its two-hour limit. Complete exact-revision passes are now checkpointed independently. The next invocation reuses the first pass if the second times out. The service limits queue wait and HTTP timeouts and processes six candidates per run. Existing running work was not interrupted. Eleven focused tests passed. No DDTSS writes were added.
