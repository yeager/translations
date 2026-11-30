# Discourse Core release: batch 127 — AI-funktionsstatus och sökfunktioner

## Resultat

- 32 nya källsträngar hämtades och verifierades individuellt från Crowdin API; inga svenska förslag fanns. Samtliga laddades upp och 35 plural-/singularformer återlästes med rätt kategori.
- Översatta områden: status för AI-funktioner, chattbotar, språkmodeller och sökning samt konfigurationsetiketter för Discord-integrationen. Tre källor hade svenska pluralformer; båda formerna granskades och bevarades.
- TM gav tre exakta träffar (`Set up`, `public key`, `chatbot`) och samtliga granskades manuellt. `Konfigurera` valdes för en knapp som öppnar inställningar; `publik nyckel` och `chattbot` följer TM/terminologi. Övriga korta TM-matchningar och FOSS-termträffar vägdes mot strängkontexten, aldrig automatiskt godkända.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` och platshållar-/plural-/teckenkontroller kördes. Lintens informationsnotering om kolon är avsiktlig: kontexten kräver `Beslutsmodell:` som inledning till ett länkat modellnamn trots att isolerad källtext saknar kolon.
- Crowdin QA-efterkontrollen visar åtta stavningsförslag: `AI-chattbot` (två pluralformer), `Chattbot`, `chattbot`, `omnämning` (två), `botanvändare` och `HyDE`. De tekniska termerna är rimliga i sammanhanget och dokumenteras i `batch-127-hunspell-exceptions.txt`. Crowdins dubblettkontroll efter uppladdningen känner igen de nu sparade förslagen; dessa dubblettnotiser är väntade och ingen dublett skickades.
- Inga godkännanden ändrades.

## Status efter batchen

Core `release`: 14 925/21 503 fraser översatta; 6 339 godkända. Crowdin QA: 14 051 passerade och 888 misslyckades totalt.

Färsk källsnapshot, kontexter och befintliga översättningar, TM- och termbeslut, PO, diff, verktygskontroller, QA-underlag, uppladdningskvitton, återläsning och progress finns med prefixet `batch-127`.
