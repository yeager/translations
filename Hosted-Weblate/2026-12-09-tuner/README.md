# Tuner Swedish localization review (2026-12-09)

Reviewed the `tuner-ui` component line by line: all 180 units are translated and API-readback verified; 132 entries were changed or completed, including plural forms. The project also had 31 untranslated entries in the `extra` component. They have now been reviewed, translated, saved to Hosted Weblate, and API-readback verified. All four Swedish project components (`tuner-ui`, `glossary`, `countries-languages`, and `extra`) are complete at 100%.

The Tuner Swedish TMX at the project root contains the reviewed application strings plus the 31 newly completed `extra` strings. It does not claim that the already translated glossary and country/language catalog entries were reviewed in this pass.

Validation for `tuner-ui`: 0 l10n-lint errors and warnings; svlang reports no anglicisms or style issues. Four Weblate checks remain documented in `manifest.json`: capitalization variant reuses an equivalent translation, Swedish singular/plural forms are correct, and `Spår-ID` is the established Swedish spelling.

Validation for `extra`: 35 translated PO entries (`msgfmt --check` passes), 0 l10n-lint errors/warnings, and 0 svlang anglicisms. Hunspell flags only technical names/domain terms (`radio-browser.info`, MusicBrainz, MPRIS, GstPlayer, freedesktop).
