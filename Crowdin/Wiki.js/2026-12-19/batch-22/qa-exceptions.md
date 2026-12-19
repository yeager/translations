# QA-undantag, Wiki.js svenska

- Crowdin/Hunspell markerar `XWiki-sidan`, `Main` och `WebHome` i `admin.utilities.xwikiImport.prefixHint`. De är avsiktliga: `XWiki` är produktnamnet och `Main.WebHome` är den tekniska sididentifieraren från källan. Den återges exakt; den tidigare översättningen hade felaktigt ändrat den till `fast.WebHome`.
- Crowdin markerar `30s`, `1m`, `5m` och `1h` i tidsformatsexemplet. De är appens dokumenterade syntax och bevaras exakt.
- Crowdin markerar `JSON-objekt`, `draw.io` och `draw.io...` i två strängar. `JSON-objekt` är ett korrekt svenskt sammansatt ord; `draw.io` är ett produktnamn och ellipsen behålls exakt.
- Crowdin/Hunspell hittar `actor` och `path` inuti platshållarna `{actor}` och `{path}`. Variabelnamnen är programstyrda och återges oförändrade.
- Helspråkkontrollen markerar `feedback` endast i behörighetsidentifieraren `write:feedback`, som måste bevaras. Förslaget att ändra det vanliga svenska verbet `identifiera` till `fastställa` är inte motiverat i dess meningar.
- Svlang-rapportens skrivregelrader med citattecken, mellanslag, skiljetecken och sifferintervall pekar på PO-rader som inte innehåller den rapporterade texten. Direkt kontroll av hela JSON-filen hittar inga dubbla mellanslag. Procentsatserna i CSS-färgexemplet (`79%`, `46%`), URI-tecknen och IPv4-exemplet är tekniska värden och lämnas oförändrade.
- Crowdin markerar samma svenska text som duplicerad när den redan har lagts till för motsvarande identiska källsträngar. Detta är väntat, inte en översättningskonflikt.
