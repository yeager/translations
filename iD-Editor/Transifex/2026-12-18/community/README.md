# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Backupen från 2026-11-12 omfattade 19 granskade poster. Batch 1–5 täcker raderna 1–250; rad 7 överlappar äldre arbete. Totalt är 268 unika rader granskade och 848 återstår.

Nitton mål har korrigerats och lästs tillbaka från Transifex API utan avvikelser. Ändringarna gäller fyra svenska namn i batch 1, Hongkong i batch 2, Kazakstan och tre regionnamn i batch 3, Syrien/USA/Rhen-Neckar i batch 4 samt förbättrade namn och fraser i batch 5. Officiella organisations-, orts- och produktnamn har behållits.

QA: `l10n-lint` utan fel eller varningar; noter om bevarade platshållare är informationsmässiga. `svlang skrivregler` utan fynd; `svlang svengelska` markerar endast den avsiktligt bevarade variabeln `{community}`. Hunspellflaggor kontrollerades manuellt som namn eller platshållare. `msgfmt --check` utan syntaxfel. Platshållare och avslutande skiljetecken kontrollerades. Termbankens exakta källtextträffar har kontrollerats i kontext. Ingen iD/OSM-TMX hittades i `swedish-tm`; den katalogen lämnas orörd medan en annan agent slår ihop TM-filerna.

`review-0001.json`–`review-0005.json` innehåller beslut per rad. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och återläsning. `current-rows.json` är aktuell snapshot.
