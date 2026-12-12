# Stellarium core review batch 017

- Scope: 37 general Stellarium plugin UI strings (TelescopeControl, Satellites, Oculars, RemoteControl, PointerCoordinates, NavStars, Pulsars, SolarSystemEditor, ObjectVisibility); excludes Sky Cultures, Planetary Features, constellations and contextual constellation/nakshatra strings.
- 37 strings reviewed on Transifex; 23 Swedish targets corrected.
- All 37 targets were independently read back exactly through the Transifex API.
- Current core resource: 7508/7966 strings reviewed.
- QA: focused PO compiles (37 messages); writing rules and svengelska pass; l10n-lint reports 0 errors and 0 warnings (one informational boundary-character note); Hunspell-SV reports no unknown terms.
- Full-resource PO compiles to MO with 7,966 translated messages. `msgfmt --check` still flags an existing upstream `c-format` annotation on a source sentence containing literal `2%`; this unrelated source annotation was not altered.
- Scope safeguard: contextual `Legend` in `constellation origin` was restored to its original text and `reviewed=false` and excluded from this batch and TMX.
- Sky Cultures, Planetary Features, constellations and constellation-origin/nakshatra-specific strings remain excluded.
