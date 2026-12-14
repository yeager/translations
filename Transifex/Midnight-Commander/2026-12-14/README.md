# Midnight Commander Swedish review

Both active resources were reviewed row by row using the existing audited review data, exact-source Midnight Commander TM where available, and fresh Transifex API source/target reads. Every live target matched the reviewed snapshot at readback. The reviewed PO files and JSON preserve source, target, plural forms, and review notes.

| Resource | Rows | Target changes in review | Exact TM matches | Current Transifex reviewed flag |
|---|---:|---:|---:|---|
| `mc-pot--master` | 1,235 | 149 | 1,209 | 0 rows flagged reviewed |
| `mc-hint--master` | 44 | 40 | 0 | 0 rows flagged reviewed |

The account has translator membership, so API readback reports `reviewed=false` for the resources; no reviewer flag was asserted. Translation updates are saved in Transifex. These are legacy resource names and should be rechecked against project configuration if upstream replaces them.
