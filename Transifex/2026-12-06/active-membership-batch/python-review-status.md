# Python documentation review status

2026-12-06 API verification: the latest Transifex project is Python 3.14, with 540 resources and 85,683 Swedish resource-translation rows. The base paginated inventory is `python314-current-state.json.gz` (57 rows marked reviewed); apply `python314-current-state-overlay-20261206.json` to get the current state: 76,640 translated, 9,043 untranslated and 69 reviewed across 387 resources with gaps. Exact-source comparison with the archived Python 3.11 Swedish catalog found 144 candidates among the previously empty rows; 57 have now been reviewed and filled, leaving 87 exact-source candidates. See `shared-untranslated-candidates-remaining.json` and `python314-current-summary-latest.json`.

Python 3.14 rows reviewed and read back as reviewed: 10 in `about`, 2 in `c-api--utilities`, 30 shared C API rows, 15 in `c-api--picklebuffer` and 3 in `library--getpass` (60 total). QA results and row-level API readbacks are stored in the matching JSON files. The 30-row C API batch reused exact-source Python 3.11 targets; the pickle-buffer batch reused exact-source catalog entries. Sphinx explicit-role warnings from `l10n-lint` were excluded in those two checks because `<target>` is valid role syntax; both checks report 0 errors and 0 warnings after that exclusion. `svlang skrivregler` passed.

Separately, 54 previously reviewed Python 3.11 rows have `reviewed=true` verified by API, including `library--urllib_robotparser` (18 rows, 3 corrected translations). They are not included in the Python 3.14 inventory counts.

The inventory gzip is a base snapshot at 57 reviewed rows; the API-verified overlay brings it to 69. The latest counts are in `python314-current-summary-latest.json`.

Most of the Python 3.14 project and the other Transifex projects still require row-by-row review. GNOME projects remain excluded by the existing scope instruction.
