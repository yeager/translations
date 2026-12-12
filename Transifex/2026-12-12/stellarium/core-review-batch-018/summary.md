# Stellarium core review batch 018

- Scope: 75 general core UI and calendar-related interface strings, including the reviewed Mayan Long Count HTML description. Sky Culture Maker, sky-culture content, constellation content, and Planetary Features records and one ObjectVisibility source-definition string about a surface feature were excluded.
- 75 strings reviewed on Transifex; 32 Swedish targets corrected.
- All 75 targets were independently read back exactly through the Transifex API and matched the full-resource PO export.
- Core resource: 7583/7966 strings reviewed.
- QA: focused PO compiles (75 messages); Swedish writing rules and svengelska pass; l10n-lint reports no issues; Hunspell-SV recognizes all Swedish terms, with only proper names, historical date labels, Latin, acronyms, and code identifiers left unknown.
- Full-resource PO compiles to MO with 7,966 translated messages. `msgfmt --check` still flags an existing upstream `c-format` annotation on a source sentence containing literal `2%`; this unrelated source annotation was not altered.
- No Sky Cultures, Planetary Features, constellation names/descriptions, Sky Culture Maker strings, or the ObjectVisibility surface-feature definition were selected.
