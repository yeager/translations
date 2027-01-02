# Dawarich PR 4212 catalog verification

Compared the live PR branch at the revision in report.json with the reviewed ledger in Svenska/dawarich-catalog-review-23-20261231/ledger.jsonl. All 4,888 entries were present in the 15 files. One map-notes hint differs from the ledger. The PR wording explicitly says that the location is not displayed, matching the English. The other 4,887 entries match exactly.

Run python3 verify.py CHECKOUT LEDGER with PyYAML installed. The check covers the Swedish values listed in the ledger. It does not test the running application or prove PR approval.
