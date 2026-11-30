# Discourse Core release: batch 133 — Ask AI-rapporter

## Resultat

- 32 nya källsträngar hämtades och verifierades individuellt från Crowdin API; 34 singular- och pluralformer skickades upp och lästes tillbaka.
- Översatta områden: ämnen och frågor i Ask AI-rapporter, rapportjobbens status, fel- och laddningsmeddelanden, frågemätvärden och utfall i adminpanelen.
- `Ask AI` följer den etablerade termen `Fråga AI`; `Retry` följer tidigare `Försök igen`. `Personligt meddelande`, `Rapportperiod` och `Nyttolast` kontrollerades mot FOSS-termkällan. Lokal Discourse-TM och Crowdin-TM söktes; inga exakta källträffar hittades. Ingen TM-match accepterades automatiskt.
- `msgfmt`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt kontroller av platshållare, percenttecken, markup, pluralformer och tredubbla bokstäver passerade. Crowdin QA flaggade först `Köad`; den ändrades till den naturligare `I kö`. Live QA-kontrollen visar inga flaggor på batchens strängar efter rättningen.
- Inga godkännanden ändrades. En föreslagen sträng rättades efter QA; den gamla texten togs bort.

## Status efter batchen

Core `release`: 15 104/21 503 fraser översatta; 6 339 godkända. QA: 14 210 passerade, 908 misslyckades totalt. Batchen lade till 32 strängar; en statusöversättning rättades.

Källsnapshot, kandidatuppslag, TM-/termkontroll, PO, diff, QA, validering, uppladdningskvitton, korrigeringskontroll och progress finns med prefixet `batch-133`.
