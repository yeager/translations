# Python documentation review status

2026-12-06 live Transifex API verification: Python 3.14 has 540 resources and 85,683 Swedish resource-translation rows. The base snapshot contains 57 reviewed rows; the API-verified overlay now adds 357, for **414 reviewed** total. Current inventory: **76,829 translated**, **8,854 untranslated**.

Complete row-by-row audits have covered c-api--bool (11 rows), c-api--bytearray (24 rows), c-api--codec (30 rows), c-api--call (96 rows), c-api--abstract (3 rows), c-api--coro (6 rows), and c-api--index (2 rows). The c-api--call audit verified every row and fixed incorrect callee/anropare meanings, missing code delimiters, an extra backtick, API reference labels, and technical terminology. All 96 rows were read back with reviewer status. The c-api--abstract audit corrected two awkward translations and verified all three rows. The coroutine and index resources were also checked in full; an awkward passive translation was corrected and the accepted TM wording was applied consistently.

Earlier batches include 40 exact-source TM candidates; 9 C API allocation and built-ins overview rows; 5 boolean and bytearray safety rows; 3 built-in constant definitions; 8 buffer/capsule/codec API rows; 8 code object API rows; 8 vectorcall/argument parsing rows; and 10 function/generator API rows. Same-resource Python 3.13 comparison was completed for all 372 resources that had gaps during that scan, with no additional exact shared rows.

For c-api--call, QA reported 0 catalog errors and 0 warnings, passed svlang writing rules, and scored 8/10 in svlang check. Hunspell flagged code identifiers and technical words, checked in context. The catalog contains one informational notice about a closing asterisk required by inline-code markup. Receipts and lint outputs are stored with the overlay.

Separately, 54 Python 3.11 rows had reviewer status verified earlier; they are not included in Python 3.14 counts. Python 3.14 remains in progress with 8,854 untranslated rows. Continue with the newest Python documentation first and cross-check matching strings by document context before reuse.
