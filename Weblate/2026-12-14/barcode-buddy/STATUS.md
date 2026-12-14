# Barcode Buddy Swedish review — 2026-12-14

Reviewed all 37 Swedish units in `barcode-buddy/strings`, including existing fuzzy entries and five untranslated entries. The project's latest release is v1.9.0.1 (2026-09-25), within the requested 24-month activity window.

The Weblate component is locked for this account (`locked: true`, `manage_units: false`). Direct writes were denied, so the reviewed translations were submitted as suggestions. The suggestions API readback confirmed all 37 reviewed targets are present. No accepted translations were changed; these remain pending review by a project reviewer.

QA: preserved all `%s`/`%d` placeholders; `l10n-lint` reported 0 errors and 0 warnings; `svlang skrivregler` and `svlang svengelska` reported no findings; naturalness scored 10/10; Hunspell reported no unknown words using the project's Swedish dictionary and its expanded dictionary.

Review files include the row-by-row source/old-target/reviewed-target data, PO catalog, suggestion actions, and readback. The upstream implementation constructs the `Set state to ...` log by concatenating English state labels in source code; the prefix can be translated, but the appended mode remains English unless upstream localizes it too.
