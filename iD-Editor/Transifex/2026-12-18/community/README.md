# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Backupen från 2026-11-12 omfattade 19 granskade poster. Batch 1–17 täcker raderna 1–850; rad 7 överlappar äldre arbete. Totalt är 868 unika rader granskade och 248 återstår.

364 mål har korrigerats och lästs tillbaka från Transifex API utan avvikelser. Ändringarna rör svenska namn, idiomatiska formuleringar, Matrix/XMPP-communitytexter och flera längre beskrivningar. Officiella organisations-, orts- och produktnamn har behållits. Upprepade identiska texter har granskats rad för rad och korrigerats konsekvent.

QA: `l10n-lint` utan fel eller varningar; noter om omordnade platshållare är informationsmässiga. `svlang skrivregler` utan fynd; anglicismmarkeringar gäller bevarade organisations- och institutionsnamn. Hunspellflaggor kontrollerades manuellt som namn eller identifierare. `msgfmt --check` utan syntaxfel. Platshållare och avslutande skiljetecken kontrollerades. Termbankens exakta källtextträffar har kontrollerats i kontext. Ingen iD/OSM-TMX hittades i `swedish-tm`; den katalogen lämnas orörd medan en annan agent slår ihop TM-filerna.

`review-0001.json`–`review-0017.json` innehåller beslut per rad. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och återläsning. `current-rows.json` är aktuell snapshot.
