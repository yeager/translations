# Home Assistant Core: färsk QA- och varningstriage

Datum: 2026-12-23

## Omfattning

- Källkod: HA Core `454105a479c32624746b2b963a4a0a572799637b`.
- Lokalise-underlaget var exporterat 2026-12-23 00:51:54 UTC: 81 178 poster, 71 250 engelska källsträngar.
- 50 642 vanliga svenska strängar ingick i bred lintkörning. 203 saknade källnycklar, 20 403 referensnycklar och 2 källavvikelser hanterades separat enligt tidigare granskningsmanifest.

## Verktyg och utfall

- `l10n-lint`: 50 642 poster, 12 fel och 2 690 varningar. Samtliga 12 fel är skillnad i antal escaped radbrytningar efter API-normalisering. Varningarna domineras av 1 263 `inconsistent-punctuation` och 1 262 `end-stop-mismatch`; de är inte i sig belägg för fel eftersom många HA-fält avsiktligt saknar slutpunkt. Övriga varningsklasser (gränslängd, radbrytning, bindestreck, versalisering, procentmellanrum, URL, upprepade ord och terminologi) kräver kontextuell bedömning.
- `svlang skrivregler`: fyra flaggor, enbart två förekomster vardera av tekniska namnen `www` och `WattTime`; falska positiva. `svlang consistency`: ren. `svlang svengelska`-utdrag granskades; tekniska identifierare bedömdes i kontext.
- `hunspell-sv`: bred kontroll av den svenska PO-exporten; träffarna domineras av produktnamn, API-termer och identifierare. Inget konkret svenskt stavfel verifierades i den här passeringen.
- `swedish-tm`: HA:s kanoniska TMX jämfördes manuellt med kandidater. Den installerade l10n-lint-versionen tar inte TMX direkt som `--translation-memory`, så ingen automatiserad TM-passering påstås.
- `swedish-foss-terminology`: termbanken kontrollerades för kandidatens nyckelord; ingen termkonflikt hittades.
- `l10n-reference-check`: de tidigare granskade 20 403 referenserna jämfördes separat mot HA-källans alias/ID-karta; exportens 17 frånvarande alias lämnades orörda.

## Konkret triage

`component::forecast_solar::options::step::init::description` flaggas av skrivregelns heuristik för ordet ”otydligt”. Källtexten säger “if a field is unclear” i en beskrivning av inställningsfält. Nuvarande svenska “om något fält är otydligt” är begriplig och sakligt korrekt. HA-källkoden visar att inställningarna finjusterar Forecast.Solar-resultatet; den svenska formuleringen “justera resultatet” stämmer. Lokalise-texten matchar den kanoniska HA-TMX-posten. Ingen ändring gjordes.

Ingen annan l10n-lint-varning verifierades som fel efter kontextuell triage. Inga Lokalise-värden ändrades i denna passering.
