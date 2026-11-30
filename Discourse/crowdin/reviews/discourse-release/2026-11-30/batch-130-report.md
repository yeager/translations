# Discourse Core release: batch 130 — AI-modeller och söksvar

## Resultat

- 19 saknade strängar i Core `release` hämtades och jämfördes individuellt med Crowdin API före översättning. Källkontexter och tom svensk översättningsstatus verifierades live.
- Översatta områden: namn på AI-modellleverantörer, AWS Bedrock-inställningar, AI-agent- och språkmodellmenyer, AI-samtal samt återanvända AI-söksvar.
- Produktnamn och tekniska termer som CDCK, Gemini Decisions, Cohere, AWS, Bedrock, IAM och ARN bevarades där sammanhanget krävde det. Befintliga Discourse-termer följer bland annat `AI-agent`, `AI-agenter`, `språkmodell` och `Hantera AI-agenter`. AWS-term- och svenska FOSS-referenser granskades; TM användes som stöd och ingen matchning godtogs automatiskt.
- Alla 19 strängar skickades via Crowdin API och lästes tillbaka exakt. Inga godkännanden ändrades.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt anpassade kontroller av platshållare, markup och tredubbla bokstäver passerade. Crowdin QA gav 8 stavningsflaggor, samtliga för produktnamn eller tekniska termer/sammansättningar; de är dokumenterade i `batch-130-hunspell-exceptions.txt`.

## Status efter batchen

Core `release`: 15 008/21 503 fraser översatta; 6 339 godkända. QA: 14 117 passerade, 905 misslyckades totalt. Batchen verifierade 19 nya översättningar; inga befintliga texter rättades.

Källsnapshot, kandidatkontroller, TM-/termstöd, PO, diff, QA, validering, uppladdningskvitton, API-återläsning och progress finns med prefixet `batch-130`.
