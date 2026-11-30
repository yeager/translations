# Discourse Core release: batch 131 — AI-agenter och webbkällor

## Resultat

- 32 nya källsträngar hämtades och verifierades individuellt från Crowdin API; 35 målformer skickades upp och lästes tillbaka, inklusive samtliga tre `one`/`other`-pluralpar.
- Översatta områden: loggretention, delegering till underordnade AI-agenter, agentfel, bildstöd samt webbkällor i RAG-inställningarna.
- `Discourse AI` och `spawn_agent` behölls som produktnamn respektive tekniskt identifierarnamn. Övriga begrepp följer sammanhanget: `AI-agent`, `underordnade agenter`, `webbkällor`, `webbadresser` och `språkmodell`. Lokal Discourse-TM och svensk FOSS-terminologi kontrollerades; ingen TM-träff accepterades automatiskt.
- `msgfmt`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt kontroller av platshållare, pluralformer, markup och tredubbla bokstäver passerade. Crowdin QA flaggade produktnamnet `Discourse` och parenteserna i `Kopia`-etiketten. Den senare ändrades till `Kopia av %{name}` och en ny live QA-hämtning visade att flaggan för sträng 250198 försvunnit. Produktnamnsflaggan dokumenteras.
- Inga godkännanden ändrades. Den befintliga feldelen av QA-statusen är 906 efter korrigeringen.

## Status efter batchen

Core `release`: 15 040/21 503 fraser översatta; 6 339 godkända. QA: 14 148 passerade, 906 misslyckades totalt. Batchen lade till 32 strängar och rättade en nyss tillagd översättning.

Källsnapshot, API-kontroller, TM-/termnoteringar, PO, diff, QA, validering, uppladdningskvitton, korrigeringsverifiering och progress finns med prefixet `batch-131`.
