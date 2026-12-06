# Python documentation review status

2026-12-06 live Transifex API verification: Python 3.14 has 540 resources and 85,683 Swedish resource-translation rows. The base snapshot contains 57 reviewed rows; the API-verified overlay now adds 159, for **216 reviewed** total. Current inventory: **76,787 translated**, **8,896 untranslated** across 374 resources with gaps.

This turn added 40 reviewed rows from exact-source TM candidates and 9 context-reviewed rows in the C API allocation and built-ins overview. All 49 were patched as reviewed and read back from Transifex. python314-tm-candidates-latest.json confirms no exact-source TM candidates remain. All 144 exact source matches from the archived Python 3.11 catalog have been reviewed and filled.

All batches used svlang check, svlang skrivregler, Hunspell and l10n-lint; the latest 9-row batch has 0 lint errors and 0 warnings. Review receipts and lint output are stored alongside the overlay.

Separately, 54 Python 3.11 rows had reviewer status verified earlier; they are not included in Python 3.14 counts. Python 3.14 remains in progress with 8,896 untranslated rows. Continue with the newest Python documentation first and cross-check matching strings by document context before reuse.