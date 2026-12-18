# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Backupen från 2026-11-12 omfattade 19 granskade poster. Batch 1–3 täcker raderna 1–150; rad 7 överlappar äldre arbete. Totalt är 168 unika rader granskade och 948 återstår.

Nio mål har korrigerats och lästs tillbaka från Transifex API utan avvikelser. Ändringarna gäller fyra svenska namn i batch 1, Hongkong i batch 2 samt Kazakstan och tre regionnamn i batch 3. Officiella organisations-, orts- och produktnamn har behållits.

QA: `l10n-lint` utan fel eller varningar; `svlang skrivregler` och `svlang svengelska` utan fynd. Hunspellflaggor kontrollerades manuellt som namn. `msgfmt --check` utan syntaxfel. Platshållare och avslutande skiljetecken kontrollerades. Termbanken hade inga exakta källtextträffar i batch 3. Ingen iD/OSM-TMX hittades i `swedish-tm`; den katalogen lämnas orörd medan en annan agent slår ihop TM-filerna.

`review-0001.json`–`review-0003.json` innehåller beslut per rad. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och återläsning. `current-rows.json` är aktuell snapshot.
