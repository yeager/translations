# Tuner Swedish localization follow-up (2026-12-10)

The Hosted Weblate project has four Swedish components: `tuner-ui` (180 units), `glossary` (52), `countries-languages` (437), and `extra` (35). All are fully translated. Existing review records cover the 180 UI units and the extra component; this follow-up fixes one clear language-name error in the country/language catalog.

`Norwegian Bokmal` was translated as `Norska Bokmal`. It is now `norskt bokmål`, saved through the Weblate API and verified by reading the unit back. The root TMX contains the Tuner units and has been updated accordingly. The project still reports 4 failing checks in `tuner-ui` and 2 in `countries-languages`; no untranslated strings remain.
