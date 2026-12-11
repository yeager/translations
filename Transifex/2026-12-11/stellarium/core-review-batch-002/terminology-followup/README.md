# Blazar terminology follow-up

After batch 2, the updated terminology evidence showed that four related core strings still used the old FOSS-term-bank form *blasar* or contained a typo. Corrected the singular, plural, `a Blazar`, and the label for marker colors. Three strings were already marked reviewed; `a Blazar` was newly marked reviewed. All four exact targets and `reviewed=true` were independently read back through the API and checked against a complete PO export.

The shared FOSS termbank was corrected in the same commit: `blazar` / `blazarer` are supported by NE and Swedish ESO usage. QA passed: msgfmt, l10n-lint with the corrected glossary, svlang Swedish spelling/anglicism rules, and focused Hunspell disposition. Hunspell does not contain the accepted astronomy words *blazar* and *blazarer*; NE and ESO citations are in the parent terminology evidence.
