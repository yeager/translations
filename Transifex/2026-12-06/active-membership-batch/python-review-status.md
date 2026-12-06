# Python documentation review status

2026-12-06 live Transifex API verification: Python 3.14 has 540 resources and 85,683 Swedish resource-translation rows. The base snapshot contains 57 reviewed rows; the API-verified overlay now adds 201, for **258 reviewed** total. Current inventory: **76,829 translated**, **8,854 untranslated** across 361 resources with gaps.

Recent reviewed batches: 40 exact-source TM candidates; 9 C API allocation and built-ins overview rows; 5 False/True and bytearray safety rows; 3 built-in constant definitions; 8 buffer/capsule/codec API rows; 8 code object API rows; 8 vectorcall/argument parsing rows; and 10 function/generator API rows. Every row was read back with reviewer status. Exact-source TM candidates are exhausted. Same-resource Python 3.13 comparison was completed for all 372 resources that had gaps during that scan, with no additional exact shared rows.

All batches used svlang check, svlang skrivregler, Hunspell and l10n-lint. Latest lint runs report zero errors and zero warnings. Hunspell flags code identifiers and technical terms; these were checked in context. The missing general programming term iterator was added to the Hunspell dictionaries and verified with regular forms. Receipts and lint outputs are stored with the overlay.

Separately, 54 Python 3.11 rows had reviewer status verified earlier; they are not included in Python 3.14 counts. Python 3.14 remains in progress with 8,854 untranslated rows. Continue with the newest Python documentation first and cross-check matching strings by document context before reuse.