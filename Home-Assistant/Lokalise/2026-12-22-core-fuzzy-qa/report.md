# Home Assistant Core – granskning av fuzzy/ogranskade strängar

Granskad **2026-12-22** mot Home Assistant Core-källrevision `454105a479c32624746b2b963a4a0a572799637b` och livevärden i Lokalise.

## Omfattning och resultat

- 597 poster hade fuzzy-/ogranskad status i projektet. 591 finns i aktuell Core-källa och granskades; sex saknar aktuell källnyckel och lämnades orörda enligt instruktionen.
- Alla 591 aktuella mål har nu `is_unverified=false` och `is_fuzzy=false`. 534 Lokalise-översättningar skrevs och lästes tillbaka; resterande 57 hade redan verifierad status.
- Alla 591 mål hade korrekta platshållare. Elva källnycklar använder referenser; deras svenska mål kontrollerades mot fem ägarsträngar och matchar livevärdena.
- Fyra synliga texter förbättrades i den här granskningen: ESS-effektetiketten och tre Victron-gränsvärden. De tidigare korrigerade Sonos-, Backblaze-, Transmission-, Zendure-, Intesis- och Kostal-målen fanns redan i det inlästa snapshotet. Alla ändringar lästes tillbaka från API:t.

## Verktyg

- `l10n-lint`: 591 poster, **0 fel**, 22 varningar.
- `svlang skrivregler`: 0 träffar.
- `svlang svengelska`: 0 träffar.
- Hunspell-sv: 148 ord-/formkandidater. Granskningen identifierade tekniska namn, kod-/API-värden och etablerade produkttermer; synlig fras **”ESS maximal feed in-effekt”** rättades till **”Maximal inmatningseffekt för ESS”**. Källans CCL, CVL och DCL behölls i tre tekniska etiketter.
- Swedish TM och Swedish FOSS-terminologin användes för jämförelse. Termbanksförslag bedömdes i integrationernas sammanhang; till exempel är `gateway`-postens generiska träff ”betalmodul” inte relevant för Intesis gateway.

Lintvarningarna gäller främst svensk meningsinterpunktion där HA-källan saknar slutpunkt, en naturlig placering av platshållaren sist i en svensk mening, den tillverkarspecifika inställningen “Temp. 2” samt kompakta sensorbegrepp “Feed in” och “Upload”. De granskades i käll- och integrationskontext.

## Separat kontroll av tomma mål

En live-filterkontroll hittade 25 untranslated/tomma Lokalise-poster. Alla 25 nycklar saknas i aktuell Core-källrevision och har därför lämnats orörda enligt instruktionen. Nycklar och ID:n finns i `current-untranslated-empty-skip.json`.

## Genomförda synliga textändringar

- `component::victron_gx::entity::sensor::battery_max_charge_current::name`: `Högsta tillåtna laddningsström (CCL)`
- `component::victron_gx::entity::sensor::battery_max_charge_voltage::name`: `Högsta tillåtna laddningsspänning (CVL)`
- `component::victron_gx::entity::sensor::battery_max_discharge_current::name`: `Högsta tillåtna urladdningsström (DCL)`
- `component::victron_gx::entity::number::system_ess_max_feed_in_power::name`: `Maximal inmatningseffekt för ESS`


## Bilagor

`manifest.json` innehåller samtliga 591 nycklar, livevärden, källtext, ägarreferenser, platshållarkontroll och status efter readback. Linter-, svlang- och Hunspell-utdata finns bredvid rapporten.
