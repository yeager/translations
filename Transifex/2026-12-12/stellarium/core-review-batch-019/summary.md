# Stellarium core review batch 019

- Scope: 176 context-specific strings from Stellarium’s Calendars plugin: Hindu lunar stations, yogas and karanas; Tibetan nakshatras, month/day names, yogas, karanas, animal totems and calendar elements; Roman calendar terms; calendar name and epoch.
- 176 strings reviewed on Transifex; no Swedish targets needed correction after contextual review.
- All 176 targets were independently read back through the API and matched the full-resource PO by source and context.
- Core resource: 7759/7966 strings reviewed.
- QA: focused PO compiles (176 messages); Swedish writing rules and svengelska pass; l10n-lint has 0 errors and 0 warnings. It reports informational source-equals-target notices for the Sanskrit, Tibetan and Latin names deliberately preserved in their source forms. Hunspell recognizes the Swedish animal/element translations; its remaining unknowns are the original-language names and calendar abbreviations.
- Full-resource PO compiles to MO with 7,966 translated messages. The inherited upstream c-format flag on a literal 2% source string still makes `msgfmt --check` fail on the full catalog; it is unrelated to these rows.
- Sky Cultures, Planetary Features, constellations and object narration remain excluded.
