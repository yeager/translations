# Stellarium core review batch 011

- Scope: 89 remaining general core strings; 20 target corrections.
- All 89 eligible strings were marked reviewed on Transifex and independently read back through the API.
- One Nebula narration string had already been reviewed in the live API and was excluded.
- Sky Cultures, Planetary Features, IAU constellation names, constellation-origin and nakshatra-specific strings were excluded.
- Full-resource Swedish PO export and focused review PO are included with QA output and terminology evidence.
- Stellarium core now has 7214 of 7966 strings reviewed.

QA: focused `msgfmt` passed for all 89 entries; full-resource `msgfmt` passed for all 7,966 entries. `l10n-lint` reported 0 errors and 2 capitalization warnings on unit fragments; those translations correctly use lowercase because Stellarium appends them after numeric values. `svlang` found no writing-rule issues or anglicisms. Hunspell findings are technical names/abbreviations and the verified form “Metons”; each was manually checked.
