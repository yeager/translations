# 0 A.D. svensk översättning – granskning 2026-12-18

## Omfattning

- Transifex-projekt: `o:wildfire-games:p:0ad`
- 18 resurser, 7 486 svenska poster.
- Alla 7 486 poster har översättning och är markerade som granskade i Transifex.
- Den lokala API-snapshoten jämfördes rad för rad mot Transifex efter ändringarna: 7 486/7 486 stämmer, 0 tomma översättningar och 0 skillnader i måltext eller granskningsstatus.
- Jämfört med snapshoten från 2026-12-17 har 1 288 måltexter ändrats. `delta-since-2026-12-17.json` innehåller ändringarna och deras källtexter.

## Ändringar i denna genomgång

99 poster korrigerades och lästes tillbaka från Transifex med `reviewed=true`:

- 95 språknamn i listan under ”Translators” fick svensk gemen begynnelsebokstav, till exempel `Afrikaans` → `afrikaans`, `Hindi` → `hindi` och `Toki Pona` → `toki pona`. Landsnamn inom parentes behöll versal. Namnformerna kontrollerades mot [CLDR:s svenska språklista](https://raw.githubusercontent.com/unicode-org/cldr/main/common/main/sv.xml).
- 2 förekomster: `Xenophon` → `Xenofon`, enligt [Nationalencyklopedins svenska namnform](https://www.ne.se/uppslagsverk/encyklopedi/l%C3%A5ng/xenofon).
- Pluralraden `There is/are %(inactiveString)s.` fick `Det finns %(inactiveString)s.` i båda formerna.
- En kartbeskrivning förenklades till `Två landområden i Medelhavet binds samman av ett smalt näs.`

## Kontroller

- Transifex API: 7 486 poster, samtliga granskade; komplett återläsning stämmer med snapshoten.
- `msgfmt --check`: godkänd, 7 486 översatta meddelanden.
- `l10n-lint`: 0 fel. Verktyget flaggar 95 gemena svenska språknamn som versalavvikelser; det är falska positiva eftersom svenska språkbenämningar skrivs med liten begynnelsebokstav. Fyra varningar om identiska pluralformer gäller korrekt svensk form (`meter` respektive `Det finns`). En skiljeteckensvarning gäller punktens placering runt engelska citattecken i källtexten; svensk måltext har korrekt slutpunkt.
- `svlang`: ingen svengelska hittades i fullkatalogen. Skrivregelkontrollen av korrigerade formuleringar gav inga fel. De fullständiga verktygsresultaten finns i de angränsande QA-filerna.
- Hunspell och termbank användes som granskningsstöd. Egennamn, historiska namn och speltermer behölls; osäkra termbanksförslag användes inte utan kontextstöd.

## Filer

- `all-current.sv.po`: fullständig svensk PO-katalog med uppdaterad header.
- `current-rows.json`: Transifex API-snapshot.
- `corrections-reviewed.json`: ändringar och verifierad återläsning per post.
- `delta-since-2026-12-17.json`: full måltextdiff mot föregående snapshot.
- `l10n-lint.json` och `l10n-lint-swedish-style-adjusted.json`: lintresultat.

`swedish-tm` ändrades inte; pågående hopslagning där lämnas till den andra agenten.
