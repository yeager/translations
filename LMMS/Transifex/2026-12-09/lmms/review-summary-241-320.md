# LMMS Transifex: radgranskning 241–320

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Alla svenska måltexter, källtexter, komponentkontexter och förekomster kontrollerades.
- Transifex-rättningar: 1. `Sample length` i `lmms::BitInvader` ändrades från `Samplingens längd` till `Vågformens längd`. LMMS-manualen beskriver reglaget som längden på den genererade vågformen (8–128 punkter), inte ljudfilens varaktighet.
- API: rättningen sparades och lästes tillbaka exakt. Strängen är fortfarande inte Transifex-markerad som granskad; API-kontot saknar granskarbehörighet på resursen.
- Ingen av de 80 posterna var låst som granskad. Inga översättningar var tomma.
- Huvudresursens manuellt granskade spann: rader 1–320 av 3 048; 2 728 återstår.

## Verktyg och QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster, 0 fel och 0 varningar; en informationsnotis gäller att `Förhållande` är 4,6 gånger längre än den korta källtexten `Ratio`. I sammanhanget är termen korrekt.
- `svlang natural`: 80/80 analyserade utan verktygsfel; poäng 10/10.
- `svlang svengelska`: inga flaggade anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållare och HTML: inga avvikelser. Fyra Qt-acceleratorer har lokaliserats till svenska bokstäver; alla fyra acceleratorer är bevarade.
- Hunspell flaggade en blandning av produktnamnet LMMS, akronymerna LFO/RMS, algoritmnamnet Sinc och tekniska audioetiketter. De bedömdes som avsiktliga facktermer/namn. `Ingångsbrus` är ett korrekt svenskt ljudtekniskt sammansatt ord och finns i termbanken; det har lagts till i Hunspell.
- Swedish TM: exakta källtextträffar för 80/80. Endast 40 befintliga mål matchade den kontextgranskade nuvarande översättningen exakt. De äldre varianterna bedömdes i sammanhang och kopierades inte blint.
- Termbanken: den generella termen `Sample length → Ljudfilens längd` behålls för ljudfilers längd. Ett LMMS/BitInvader-specifikt kontextundantag `Sample length → Vågformens längd` dokumenterades i verktygets granskningslogg.

## Filer

- `main-rows-241-320-review.json`: beslut för samtliga 80 rader.
- `main-rows-241-320-reviewed.sv.po`: granskad PO-kopia.
- `main-rows-241-320-changes.json` och `main-rows-241-320-api-receipt.json`: rättningen och API-kvittot.
- `sv-transifex-lmms-rows-241-320.tmx`: 80 kontextmärkta TM-enheter.
