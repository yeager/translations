# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Backupen från 2026-11-12 omfattade 19 granskade poster. Batch 1–6 täcker raderna 1–300; rad 7 överlappar äldre arbete. Totalt är 318 unika rader granskade och 798 återstår.

Trettio två mål har korrigerats och lästs tillbaka från Transifex API utan avvikelser. Ändringarna rör svenska namn, idiomatiska formuleringar och Matrix/XMPP-communitytexter. Officiella organisations-, orts- och produktnamn har behållits.

QA: `l10n-lint` utan fel eller varningar; noter om omordnade platshållare är informationsmässiga. `svlang skrivregler` utan fynd; `svlang svengelska` markerar endast den avsiktligt bevarade variabeln `{community}`. Hunspellflaggor kontrollerades manuellt som namn, produkttermer eller platshållare. `msgfmt --check` utan syntaxfel. Platshållare och avslutande skiljetecken kontrollerades. Termbankens exakta källtextträffar har kontrollerats i kontext. Ingen iD/OSM-TMX hittades i `swedish-tm`; den katalogen lämnas orörd medan en annan agent slår ihop TM-filerna.

`review-0001.json`–`review-0006.json` innehåller beslut per rad. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och återläsning. `current-rows.json` är aktuell snapshot.
