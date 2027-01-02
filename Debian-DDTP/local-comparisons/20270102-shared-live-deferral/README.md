# Shared live revision deferral

A changed live revision is deferred for all accounts for one hour, keyed by package and exact source and candidate hashes. Model errors remain account-specific. Live verification and write gates remain unchanged. The updated code is loaded on the next worker invocation. Sixteen focused tests passed. No live writes were made by this change.
