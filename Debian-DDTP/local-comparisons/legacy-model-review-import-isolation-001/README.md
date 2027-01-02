# Import isolation for legacy model review

Importing the report verifier no longer mutates DDTP_MODEL_URL, DDTP_MODEL_LOCK or DDTP_MODEL_PRIORITY in unrelated workers. Actual inference requires the service-provided isolated 8081 endpoint, shared Malin-model lock and background priority. Twelve focused tests pass, including import-environment preservation and rejection of stale source/QA evidence. No DDTSS write.
