# abrechnung/frontend — svensk komplettering (2026-12-23)

Projekt: [abrechnung på Hosted Weblate](https://hosted.weblate.org/projects/abrechnung/frontend/sv/)
Källkod: [SFTtech/abrechnung](https://github.com/SFTtech/abrechnung)

## Förkontroll

- Senaste release: v1.9.0, publicerad 2026-11-14. Projektet är aktivt; källgrenen innehöll commit `fd07116de100369391eb8f09fcafd8feb7f06682` från 2026-12-17.
- Projektet har komponenterna `frontend` och `glossary`. `frontend` använder i18next v4 JSON, källfilen `libs/translations/src/lib/en.json` och filmasken `libs/translations/src/lib/*.json`.
- Projektets översättningsgranskning är avstängd. Komponenten var olåst. Weblates projekt- och komponent-repository-API svarade 403, så synk-/pushstatus gick inte att läsa; API-översättningen gick däremot att uppdatera.
- Före: 296/296 översatta (100 %), 0 fuzzy, 8 enheter med kontrollflaggor, 0 godkända.

## Ändringar

- 1 befintlig sträng rättad: `navbar.imprint`, “Imprint” → “Juridisk information”. Den svenska texten “Impressum” var tyska. Källkoden visar att länken går till instansens `imprint_url`. Swedish TM stöder ordvalet i närliggande sammanhang med “Legal information” → “Juridisk information”.
- 0 nya strängar. Inga tomma eller fuzzy strängar fanns.
- Övriga kontrollflaggor granskades: `OK` och `QR-kod` är korrekta svenska former; två “Logga in”-rader återanvänder avsiktligt samma översättning; ellips-/punktflaggorna för `komprimerar …` och e-postmeddelandet motsvarar naturlig svensk interpunktion. `mimo` är ett transaktionstypsvärde i källkoden och bevarades som programvärde.

## Validering

- i18next v4 JSON parsas korrekt.
- `l10n-lint` utan `--gtk`, i terminologiläge: 299 poster, 0 fel och 0 varningar. TBX-filen är giltig XML men saknar svenska termposter, så ingen TBX-termjämförelse kunde göras.
- Egna jämförelser av platshållare, markup, radbrytningar och acceleratorer: 0 avvikelser.
- `svlang skrivregler`: inga träffar. `svlang svengelska`: inga träffar.
- Hunspell Swedish (`sv_SE`): endast dokumenterade undantag `Abrechnung` (produktnamn) och `mimo` (enum-värde), 18 förekomster totalt.
- Gitleaks skannade den staged ändringsmängden via stdin: inga läckor.
- Weblate API PATCH svarade 200. Efterföljande GET av enhet 229699388 bekräftade exakt `Juridisk information`, state 20, translated=true och fuzzy=false.
- Efter: 296/296 översatta (100 %), 0 fuzzy, 8 flaggade enheter. Flaggräknaren ändrades inte; rättningen av `navbar.imprint` var inte en av de flaggade enheterna.
- Ingen fullständig fil hämtades en andra gång. Den sparade serverexporten före ändringen plus den enda rättade delta-raden motsvarar den granskade filen; ändringen verifierades direkt via API.

## Arkivfiler

`en-full.json` och `sv-full.json` är sparade original; `sv-reviewed.json` är granskad fil; `diff.patch` och `reviewed-delta.json` innehåller den enda ändringen. `write-readback.json`, `statistics-current.json`, `statistics-after.json`, `l10n-lint-reviewed.json`, `structural-checks-reviewed.json`, `hunspell-exceptions.md` och `release-check.json` dokumenterar resultatet.

## Kvarstående observationer

De 8 kontrollflaggorna finns kvar och är dokumenterade som falsklarm eller korrekta programvärden. Projektets Weblate repository-endpoints gav 403, så serverns Git-synkstatus kan inte verifieras här. Ingen ytterligare ändring behövdes.
