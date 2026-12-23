# Music Assistant — färsk Lokalise-synk och svensk granskning

Datum: 2026-12-23

## Omfattning och synk

- Frontend-källa: `1523fd9a57235dc83201520cf70d079005b4050b`; serverkälla: `95fe1049afc1bde31916df5e3d5ea7e18df807b4`.
- Färsk Lokalise-export: frontend 3 436, mobil 774, server 3 438 och desktop 182 nycklar.
- Server och frontend har 0 saknade nycklar och 0 avvikelser i engelsk källtext mot aktuell källkod.
- 28 frontend- och 40 serveröversättningar skiljer sig från incheckad `sv_SE.json`; de live-lästa Lokalise-målen har 0 fuzzy- och 0 unverified-flaggor. Skillnaderna är granskade sedan tidigare och behölls i Lokalise.

## Granskningsverktyg

- `l10n-lint`: frontend 3 382 poster, 0 fel/0 varningar; server 3 415 poster, 0 fel/0 varningar. Kontrollen använde MA/HA-översättningsminnet och FOSS-pluginterminologin.
- `svlang`: skrivregler utan träffar i frontend och server; konsistenskontrollen utan träffar.
- `hunspell-sv`: frontend 469 markeringar/151 unika och server 1 725/928; listorna domineras av produktnamn, tjänster, tekniska ord, identifierare och engelska nyckelfragment. Inget bekräftat svenskt stavfel hittades i denna passering.
- `swedish-tm`: MA:s kanoniska TMX ingick i TM-underlaget.
- `swedish-foss-terminology`: plugin-termstädlistan användes som linterordlista; inga fel rapporterades.
- Referenskontroll: inga HA-liknande källreferenser förekom i granskningsdelta, så inga referensändringar var aktuella.

Inga ändringar skickades till Lokalise i denna avstämning; inga verifierade innehållsfel hittades.
