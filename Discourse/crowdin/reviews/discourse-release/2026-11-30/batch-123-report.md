# Discourse Core release: batch 123 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Alla 13 aktuella källsträngar radgranskades; inga befintliga översättningar behövde rättas.
- Crowdin API återläste alla 13 förslag med exakt text. Inga godkännanden ändrades (0 före och efter).
- Translation Memory: inga exakta svenska träffar.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska`, `svlang skrivregler` och Hunspell `sv_SE`: passerade utan fel eller stavningsflaggor.
- Platshållaren `%{max}`, siffergränser och mellanpunkterna `·` bevarades; inga formatavvikelser eller tredubbla bokstäver. HTML, länkar och acceleratorer förekommer inte i batchen.
- Crowdin QA efter uppladdning: inga flaggor för batchens 13 strängar.

## Status efter uppladdning

Core `release`: 14,829/21,503 fraser (62 % enligt Crowdins progressfält); 6,674 fraser återstår. 91,369/145,569 ord är översatta och 6,339 fraser godkända. QA: 13,969 passerade och 874 misslyckade.

## Underlag

Källsnapshot och aktuell översättningsstatus per sträng, ID-lista, förslag, granskad PO, formatkontroller, TM-kontroll, uppladdningskvitton, API-återläsning, godkännandestatus före/efter, Crowdin QA, progress och skript finns i katalogen med prefixet `batch-123`.
