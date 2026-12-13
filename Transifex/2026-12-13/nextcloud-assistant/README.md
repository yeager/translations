# Nextcloud Assistant – svensk granskning

Granskningen av resursen sker radvis mot aktuell Transifex-export och svensk TM.

## Läget 2026-12-13

- 731 rader i aktuell resurs; inga tomma översättningar.
- 151 tidigare granskade rader återanvändes efter kontroll mot aktuell källtext.
- 54 nya rader matchade tidigare granskad TM och kontrollerades.
- 526 nya rader behövde manuell radgranskning. Batch 1–10 omfattar position 1–400; 126 återstår.
- 68 unika rättelser skickades via Transifex API och lästes tillbaka. Äldre rader har inte skrivits över om de inte behövde ändras.
- Granskningsflaggor ändrades inte.

## Kontroller

Batchkatalogerna innehåller före/efter-beslut, API-kvitton, PO-underlag och QA-resultat. För batch 1–10 har GNU `msgfmt`, `svlang` skrivregler och svengelska samt konsekvenskontroll körts. `l10n-lint` rapporterar inga fel eller varningar i batch 1–9; batch 9 har inga fel eller varningar och en informationsnotis om en platshållares placering. Batch 10 har inga fel eller varningar. Hunspellträffarna är sparade för manuell bedömning, eftersom produktnamn och variabelnamn förekommer.

Batch 6:s långa beskrivning hade en liveversion med felaktigt hopslagna radbrytningar. Den radgranskade texten återställdes med källans styckeindelning, sparades via API och verifierades mot Transifex.
