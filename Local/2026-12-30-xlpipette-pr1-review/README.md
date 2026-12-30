# xl-Pipette Swedish PR 1

Reviewed the 511-entry Swedish catalog against the template and freshly extracted Python and desktop strings at main revision 28a3fa733c90eeb630a8030f87702622342afe35. The keys matched exactly, with no fuzzy or untranslated entries.

Corrected the typed color-name example to retain “steel blue”. The program's color parser accepts that name and rejects “stålblå”. Also clarified the drag-to-copy instruction and used “ogenomskinlig” for opaque.

The existing PR branch was updated with a file-SHA guard and the new file was read back successfully. See submission.json.

msgfmt passed. l10n-lint reported zero errors and eight punctuation or spacing warnings across the catalog. svlang, Hunspell, local Swedish TMX and the FOSS term bank were used for supporting checks. The GUI and D-Bus tests were not run.
