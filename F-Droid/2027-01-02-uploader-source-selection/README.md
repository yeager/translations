# F-Droid – svensk Weblate-uppladdning

Tre fullständiga granskade PO-filer för website-docs, website-pages och website-posts. Svenska målspråk har ännu inte kunnat skapas med tillgänglig Weblate-behörighet. Ingen uppladdning av dessa tre filer är bekräftad.

Den aktiva användartimern fdroid-sv-po-upload kör dagligen från 1 januari 2027 kl. 11.15 CET. Skriptet hämtar befintliga mål, jämför källnycklar och fyller endast tomma översättningar. Befintliga avvikande eller fuzzy översättningar skrivs inte över. Det hanterar rate limit med väntetid och verifierar via återläsning innan timern stängs av och arbetet arkiveras.

Nio simulerade tester passerade. msgfmt kontrollerades för alla tre kataloger. l10n-lint rapporterade 0 fel och sammanlagt 996 varningar (147 för docs och 849 för posts). Varningarna är automatiska träffar och är inte i sig bekräftade språkfel. Tidigare språkgranskning och underlag finns i fdroid-editorial-followup-20270101.

## Upload recovery

The uploader now persists the Weblate task URL before polling, resumes that task before considering another upload, and respects the shared Weblate cooldown. A regression test verifies that a pending task resumes without a second POST. All 10 tests passed.

A manual service run again found all three Swedish targets unavailable. The timer remains enabled.

## Source-aligned documentation draft

The uploader also considers website-docs.source-aligned.sv.po when the live
Weblate source keys exactly match that reviewed draft. It retains the original
draft for the current checked-in keys. Unknown key sets are rejected for
review. Existing live translations remain protected by the merge logic.

The updated draft comes from the source extraction in
fdroid-website-source-check-20270102. No live upload was performed in this
change. The test suite now passes 12 tests, including source selection.
