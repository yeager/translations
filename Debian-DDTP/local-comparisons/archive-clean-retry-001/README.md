# Archive clean-checkout retry

The archive publisher waits up to five two-second intervals for a transient dirty checkout held by another publisher. It never resets, cleans or modifies another publisher's files. Persistent changes still raise an error. Two focused tests in the archived test file passed. No DDTSS write is performed by this archive operation.
