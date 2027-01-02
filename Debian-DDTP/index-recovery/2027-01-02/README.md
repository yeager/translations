# Debian index refresh recovery

The signed release became visible before its referenced binary package indexes were cached. The refresh now calls ensure_binary_indexes to verify hashes and stage binary indexes before exposing the release. The focused tests passed.

Run `python3 -m unittest test_ddtp_refresh_binary_indexes`.
