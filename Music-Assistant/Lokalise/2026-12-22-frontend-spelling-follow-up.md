# Music Assistant Frontend: uppföljande stavningsgranskning

Datum: 2026-12-22  
Projekt: MA Frontend i Lokalise  
Källkod: music-assistant/frontend @ 1523fd9a57235dc83201520cf70d079005b4050b

## Omfattning

Hämtade den aktuella Lokalise-kön för stavning och grammatik på svenska och jämförde mot frontendens engelska källsträngar. Granskningen omfattade 201 svenska strängar. Frontendens aktuella checkout är samma commit som Lokalise-kopians tidigare granskning.

## Resultat

Inga nya ändringar behövdes i den här uppföljningen.

- `l10n-lint`: 201 poster, 0 fel och 0 varningar. Verktyget visar även en separat source-equals-translation-träff för `Home Assistant Link`; detta är ett produktnamn i [frontendens källtext](https://github.com/music-assistant/frontend/blob/1523fd9a57235dc83201520cf70d079005b4050b/src/translations/en.json#L583) och ska behållas.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga träffar.
- Hunspell-sv: alla 201 strängar kontrollerades. Flaggade produktnamn, förkortningar, tekniska termer och sammansättningar granskades i sammanhang. Stavningen `spellistfil` förekommer även i FOSS-termbanken i sammansättningen `Blu-ray-spellistfiler`, så den ändras inte på grund av en isolerad stavningsflagga.
- Swedish TM: MA-minnet innehåller 550 kompletta engelsk-svenska poster. Åtta exakta källtextträffar i den granskade kön jämfördes; ingen av de svenska översättningarna stod i konflikt med minnet.
- Swedish FOSS Terminology: termbanken laddades och användes för att kontrollera sammansättningar och tekniska termer, inklusive spellistfil.

Lokalise-strängarna lämnades orörda eftersom kontrollerna inte visade något belagt översättningsfel.
