# Ampache

All 5,067 Swedish rows across the two resources were reviewed row by row. The 2,755 `messagespot` rows were checked against the live API; three corrections were submitted and read back.

The 2,312 `DONOTUSE` rows were reconciled against the exact-source reviewed Ampache decisions where possible, and the 45 unmatched sources were reviewed manually. This produced 1,367 correction proposals. Transifex returned HTTP 409 source-string-locked errors on 107 sampled proposals, so the remaining suggestions are saved in `donotuse-locked-proposals.json` and were not retried.

Quality checks: svlang reports no anglicisms after refinement and no writing-rule issues. Hunspell flags are primarily product names, API identifiers, and code tokens.
