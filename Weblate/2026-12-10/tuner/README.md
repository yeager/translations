# Tuner Swedish localization review (2026-12-10)

All 704 rows across the four Swedish components were reviewed: `tuner-ui` (180), `glossary` (52), `countries-languages` (437), and `extra` (35). The component API readbacks and the 705-unit TMX (including plural forms) are saved with the review evidence. There are no untranslated rows.

During follow-up, `Norwegian Bokmal` was corrected from `Norska Bokmal` to `norskt bokmål`. The change was saved through Hosted Weblate's API, read back successfully, and synchronized to the PO and root TMX. There are 273 API writes with verified readback across the review artifacts.

`MusicBrainz` is an empty, read-only Weblate unit; the Swedish TMX records the proposed brand name without claiming that the server unit was changed. Weblate currently reports four failing checks in `tuner-ui` and two in `countries-languages`; these counters do not indicate missing translations. The review records identify known capitalization, plural, and technical catalog cases.
