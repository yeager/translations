# Discourse Core release: batch 132 — bildhantering och AI-rapporter

## Resultat

- 32 nya källsträngar hämtades och verifierades individuellt från Crowdin API; inga svenska förslag fanns. Samtliga laddades upp och återlästes.
- Översatta områden: bildhanteringslägen och modellberoenden, AI-leverantörer och modellinställningar, svarstider för AI-anrop samt Ask AI-rapporter i adminpanelen.
- De tre bildlägena använder konsekvent `Inaktiverad`, `Använd en annan modell` och `Inbyggd bildinmatning`. Produktnamnen `Google Gemini` och `Google Gemini (äldre API)` skiljs åt som i källan. `Ask AI` följer den etablerade översättningen `Fråga AI`; `First token` följer tidigare `Tid till första token`.
- Lokal Discourse-TM och FOSS-termkällan kontrollerades. Exakta TM-träffar saknades; ingen TM-match godkändes automatiskt. FOSS-termerna `Nyttolast`, `Personligt meddelande` och `Rapportperiod` granskades mot sammanhanget.
- `msgfmt`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` samt kontroller av platshållare, markup och tredubbla bokstäver passerade. Crowdin QA flaggade `Gemini` i de två Google-produktnamnen; undantaget är dokumenterat i `batch-132-hunspell-exceptions.txt`.
- Inga godkännanden ändrades.

## Status efter batchen

Core `release`: 15 072/21 503 fraser översatta; 6 339 godkända. QA: 14 178 passerade, 908 misslyckades totalt. Batchen verifierade 32 nya strängar; inga befintliga översättningar rättades.

Källsnapshot, kandidatuppslag, TM-/termkontroll, PO, diff, QA, validering, uppladdningskvitton, API-återläsning och progress finns med prefixet `batch-132`.
