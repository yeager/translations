# iD Editor — community, svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:community` har 1 116 rader. Hela resursen är nu radgranskad på svenska. 19 rader var granskade sedan tidigare; de ingick också i helhetskontrollen. Inga poster återstår och inga översättningar är tomma.

543 ändringar har skickats till Transifex och lästs tillbaka från API utan avvikelser. De gäller bland annat inkonsekventa översättningar av YouthMappers-grupper, felaktiga direktöversättningar, grammatik och långa gruppbeskrivningar. Officiella organisations-, orts- och produktnamn har behållits där de ska stå kvar.

Kvalitetskontroll: alla batchar passerar `msgfmt --check`; `l10n-lint` visar inga olösta fel eller varningar. `svlang` skrivregler och svengelska kontrollerades. Hunspellmarkeringar granskades manuellt som namn, akronymer eller URL:er. Avslutande skiljetecken och platshållare kontrollerades. Exakta träffar i den svenska FOSS-termbanken kontrollerades i sitt sammanhang. Ingen iD/OSM-TMX hittades i `swedish-tm`, som lämnades orört under pågående konsolidering.

`review-0001.json`–`review-0022.json` innehåller beslut och kommentarer per rad. `changes-*.json` och `api-receipt-*.json` dokumenterar ändringar och API-återläsning. `current-rows.json` är slutlig snapshot.
