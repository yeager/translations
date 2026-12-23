# Music Assistant: färsk QA av aktuella kataloger

Datum: 2026-12-23. Inga Lokalise-värden ändrades i denna passering.

## Aktuell status

Live API-status för frontend, mobile, server och desktop visar noll tomma, fuzzy eller unverified aktiva svenska mål. API-fältet `is_reviewed` är däremot inte satt för katalogposterna; detta statusfält ska inte tolkas som att varje sträng har fått en individuell mänsklig omgranskning i denna passering.

Källcommits är oförändrade: frontend `1523fd9a57235dc83201520cf70d079005b4050b`, server `95fe1049afc1bde31916df5e3d5ea7e18df807b4`, mobile `999195c874b9f09c54eccb32f10d910702fe326d`.

## Katalogkontroller

- `l10n-lint` på aktuell sv-SE frontend JSON: 3 382 poster, 0 fel, 0 varningar.
- `l10n-lint` på aktuell sv-SE server JSON: 3 415 poster, 0 fel, 0 varningar.
- `l10n-lint` på aktuell svensk mobilresurs (`strings.xml`): 774 poster, 0 fel, 0 varningar.
- Mobile `svlang skrivregler`: inga fel. Samlad frontend/server/mobil PO-konvertering: `svlang skrivregler` utan fel och konsekvenskontroll ren. `svlang svengelska` gav träffar på `item`, `Buster` och `Task`; de förekommer som platshållare/egennamn/tekniska namn.
- Hunspell-sv gav 2 250 kandidatord från den kombinerade MA-katalogen. Resultatet innehåller många egennamn, provider-namn, tekniska termer och identifierare, och är inte i sig belägg för stavfel. Stickprov på de granskade formuleringarna fick 10/10 i `svlang natural`.
- FOSS-terminologin bekräftar `Track artist` → `Spårartist`, vilket används i MA:s sorteringsetikett. Canonical MA TMX och källresurser jämfördes för snapshot-avvikelser.

## Jämförelse med incheckade sv-SE-snapshots

Lokalise innehåller 28 frontend- och 40 serversträngar som skiljer sig från repots svenska snapshot. Samtidigt matchar alla engelska källor exakt, inga källnycklar saknas i Lokalise och inga extra nycklar hittades. Flera avvikelser är nyare Lokalise-innehåll eller nycklar som saknas i den aktuella svenska snapshot-filen; difflistan är bifogad och ska inte tolkas som 68 fel.

Kontrollerade stickprov, bland annat ICY-metadata, dark ambient och AirPlay-anslutningsfel, behåller källans tekniska innebörd. Den svenska termbanken stöder även `Spårartist` för `Track artist`. Inga verifierade korrigeringar återstod i denna passering.
