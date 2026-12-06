# Python documentation review status

2026-12-06 live Transifex API verification: Python 3.14 has 540 resources and 85,683 Swedish resource-translation rows. The base snapshot contains 57 reviewed rows; the API-verified overlay now adds 167, for **224 reviewed** total. Current inventory: **76,795 translated**, **8,888 untranslated** across 372 resources with gaps.

Recent reviewed batches: 40 exact-source TM candidates, 9 C API allocation and built-ins overview rows, 5 False/True and bytearray safety rows, and 3 built-in constant definitions. Every row was read back with reviewer status. TM exact-source candidates are exhausted. Python 3.13 comparison was checked by matching document resources; no further exact shared rows were found among the scanned small and medium resources.

All batches used svlang check, svlang skrivregler, Hunspell and l10n-lint. Latest lint runs report zero errors and zero warnings. Hunspell flags code identifiers and a few technical compounds, manually reviewed in context. Receipts and lint outputs are stored with the overlay.

Separately, 54 Python 3.11 rows had reviewer status verified earlier; they are not included in Python 3.14 counts. Python 3.14 remains in progress with 8,888 untranslated rows. Continue with the newest Python documentation first and cross-check matching strings by document context before reuse.