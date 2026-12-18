# Calamares — svensk Transifex-granskning

Fullständig täckning: **975 av 975** aktuella svenska poster i projektets fyra resurser. Huvudresursens 882 poster radgranskades i tidigare arbete och finns i `github/yeager/translations/Transifex/2026-12-14/calamares/`. Den här kompletteringen radgranskade de övriga 93 posterna: `dummypythonqt` (6), `fdo` (4) och `python` (83). Backupen i den här katalogen innehåller hela aktuella API-snapshoten och radbesluten för de tre resurserna.

Fyra svenska mål korrigerades och lästes tillbaka från Transifex API. Alla 975 mål är ifyllda. Inga ändringar av granskad-status skickades, eftersom teamrollen är `translator`.

QA för de tre kompletterande resurserna: `l10n-lint` utan fel eller varningar, `svlang skrivregler` utan fynd, `svlang svengelska` utan fynd och `msgfmt --check` utan fel. Hunspell-resultat granskades manuellt; flaggorna är bland annat kodnamn, platshållare och tekniska beteckningar. Platshållare, avslutande skiljetecken och versalisering kontrollerades. 45 exakta källtermsträffar i Swedish FOSS Terminology bedömdes i kontext. Befintlig Calamares-TMX lästes men ändrades inte; inga exakta källtextträffar hittades där.

Se `project-review-report.json` för omfattning och QA, `additional-resources-review.json` för beslut per rad, `additional-resources-changes.json` och `additional-resources-readback.json` för ändringarna och API-kvittona. Varje resurs har en egen granskad PO-fil och `line-review.json`.
