# Home Assistant Core — Lokalise-granskning

Datum: 2026-12-06  
Projekt: `130246255a974bd3b5e8a1.51616605`  
Språk: svenska (`sv`)

## Resultat

- 437 svenska poster var tomma vid inventeringen.
- 404 aktiva poster hade engelsk källtext. Alla 404 översattes eller fick entydig, manuellt kontrollerad TM-återanvändning. Samtliga värden sparades i Lokalise och verifierades genom återläsning; de fem sista terminologiska justeringarna sparades och återlästes också direkt.
- 24 aktiva poster saknar engelsk källtext i Lokalise. De består av strukturella/tomma objekt eller nycklar vars källsökväg är inaktuell. 9 ytterligare poster pekar på borttagna Lokalise-nycklar. De finns specificerade i `untranslatable-rows.json` och fick inga gissade översättningar.
- Inga giltiga strängar med källtext hoppades över.

## QA

- Platshållare: 0 avvikelser.
- `l10n-lint` med svensk terminologikontroll: 0 fel och 0 varningar.
- `svlang` användes för svensk språkgranskning. Domännamn, API-termer och Home Assistant-nycklar i långa källtexter flaggas som ovanliga ord och har granskats i sitt sammanhang.
- `hunspell-sv` användes. Flaggningar är samlade i `hunspell-unrecognized.txt`; många är produktnamn, protokoll, identifierare eller sammansättningar.
- `swedish-foss-terminology` jämfördes. Kontextberoende avvikelser från termbankens generella träffar dokumenteras i `terminology-candidates.json`; bland annat gäller det Victron-laddlägen, fjärrkontrollsknappar och LIFX-parametrar.
- 404 poster har lagts till i den kanoniska HA-TM-filen. Befintliga översättningar med andra nycklar har inte skrivits över eftersom de inte är dessa Lokalise-poster.

## Lokalise-status

API:t sparade alla 404 översättningar, men projektets behörighet avvisade `is_reviewed`/statusändringen med HTTP 403 (`No permission to update translation status`). Lokalise visar därför posterna som ogranskade/overifierade trots att den svenska texten har granskats här. Textvärdena är sparade; reviewer-markeringen kräver en Lokalise-roll med rätt statusbehörighet.

## Filer

- `candidate-review.po` — samtliga 404 granskade käll- och målsträngar med Lokalise-nyckel som kontext.
- `candidates.json` — poster, metoder (manuell/TM), ID:n och översättningar.
- `readback-results.json` — API-återläsning av alla 404 före de sista fem ändringarna.
- `final-adjustment-readback.json` — ny GET-återläsning av de fem slutliga justeringarna.
- `upload-results.json` — resultat från Lokalise-skrivningarna.
- `untranslatable-rows.json` — 24 aktiva källfria poster och 9 borttagna nyckelreferenser.
- `lint.json`, `svlang.json`, `hunspell-unrecognized.txt`, `terminology-candidates.json` — QA-underlag.
- `sv-home-assistant-core-lokalise-verified-canonical-2026-12-06.tmx` — kanonisk TM-uppdatering, validerad för alla 404 nya par.

## Publicering

- Granskningsfil: [sv-home-assistant-core-404-reviewed.po](sv-home-assistant-core-404-reviewed.po)
- Kanoniskt HA-termminne: [yeager/swedish-tm — root-TMX på main](https://github.com/yeager/swedish-tm/blob/main/sv-home-assistant-core-lokalise-verified-canonical.tmx)
