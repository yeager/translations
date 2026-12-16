# Translation review archive policy

Every localization review performed for this user must be copied to this repository, including reviews done in separate sessions and workspaces. Do not rely only on a local backup.

For each review, retain the available original source snapshot, reviewed translations, diffs, terminology and TM audit, validation outputs, spelling exceptions, upload/readback receipts, component status report, and blockers. Keep each project and review date in a clear folder structure. Record the repository path in the session summary/status report so later sessions can continue.

Backfill prior reviews into the retroactive archive when requested. The retroactive review archive is stored under `Review-archive/retroactive-2026-12-16/`; its README documents reassembly and verification.

Never archive API tokens, passwords, private keys, or other credentials. Run secret scanning before creating Git commits. Use the user's approved daily source-download limit and reuse the verified snapshot within that period.
