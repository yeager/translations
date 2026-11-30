# Discourse Core release: batch 128 — AI-granskning och översättningsinställningar

## Resultat

- 32 nya källsträngar hämtades och verifierades individuellt från Crowdin API; inga svenska förslag fanns. Samtliga laddades upp och återlästes.
- Granskade områden: inbäddningsmodeller, AI-förslag för granskningskön, språksektioner, läsarvisning, personliga meddelanden och översättning av befintligt innehåll. Terminologin följer tidigare batchar: `granskningskö`, `personliga meddelanden`, `befintligt innehåll` och `Läsare`. FOSS-termkällan användes bland annat för `Läsare` och `Språkväxlare`.
- Svenska TM gav 9 råa exakta träffar, två unika källfraser. `Languages` → `Språk` och `Selected categories` → `Valda kategorier` granskades manuellt. Ingen TM-träff godkändes automatiskt.
- `msgfmt`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt kontroller av platshållare, HTML-taggar, href-mål och tredubbla bokstäver passerade. Crowdin QA efter uppladdning markerade `granskningskön` (3) och `botkonton` (2); båda är dokumenterade svenska sammansättningar. 32 väntade dubblettnotiser kom från att QA-förkontrollen kördes efter att förslagen redan sparats.
- Inga godkännanden ändrades.

## Status efter batchen

Core `release`: 14 957/21 503 fraser översatta; 6 339 godkända. QA: 14 078 passerade, 893 misslyckades totalt.

Färsk källsnapshot, kontexter och befintliga översättningar, TM-resultat, PO, diff, QA, validering, kvitton, API-återläsning och progress finns med prefixet `batch-128`.
