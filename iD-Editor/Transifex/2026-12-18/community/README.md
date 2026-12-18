# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Den tidigare backupen från 2026-11-12 omfattade 19 granskade poster. De nya blocken täcker raderna 1–100; 99 är nya och en överlappar tidigare arbete. Totalt är 118 unika rader granskade och 998 återstår.

Fem mål korrigerades och lästes tillbaka från Transifex API utan avvikelser. Officiella organisations-, orts- och produktnamn behölls. Land- och regionnamn lokaliserades där det passar.

QA: `l10n-lint` utan fel; informationsnotiser för oförändrade officiella namn är förväntade. `svlang skrivregler` och `svlang svengelska` utan fynd. Hunspellflaggor granskades manuellt som namn. `msgfmt --check` utan syntaxfel. Platshållare och avslutande skiljetecken kontrollerades. Ingen iD/OSM-TMX hittades i `swedish-tm`, som lämnas orört under sammanslagningen.

`review-0001.json` och `review-0002.json` innehåller beslut per rad. Termbankkontrollen hittade inga exakta träffar i de två blocken. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och återläsning. `current-rows.json` är aktuell snapshot.
