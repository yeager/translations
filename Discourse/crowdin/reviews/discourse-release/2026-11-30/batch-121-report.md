# Discourse Core release: batch 121 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Alla 32 källsträngar radgranskades och översattes; inga befintliga översättningar behövde rättas.
- Crowdin API återläste alla 32 förslag med exakt förväntad text. Inga godkännanden ändrades (0 före och efter).
- Translation Memory: inga exakta måltextträffar.
- Den svenska termen för “Top P” är **kärnsampling**; “Top P” är inte en svensk översättning.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända.
- Platshållare, tal, sögesyntax och identifierare kontrollerade; inga avvikelser eller tredubbla bokstäver. Markup, länkar och acceleratorer är inte relevanta för dessa 32 strängar.
- Hunspell/Crowdin stavningsflaggor manuellt bedömda och dokumenterade i `batch-121-hunspell-exceptions.txt`; se där för `indataobjekt`, `LLM`, `begäranden` och sökexemplen.

## Crowdin QA

- `249972`: Spellcheck found 1 possible error: "indataobjekt"
- `249992`: Spellcheck found 1 possible error: "begäranden"
- `250020`: Spellcheck found 2 possible errors: "user1", "topic"

## Status efter uppladdning

Core `release`: 14,784/21,503 fraser (62 %) och 91,144/145,569 ord översatta; 6,719 fraser återstår. 6,339 fraser är godkända. QA totalt: 13,925 passerade och 873 misslyckade kontroller. Batchens flaggor är stavningsvarningar bedömda manuellt.

## Underlag

Källsnapshot, förslag, granskad PO, ID-lista, uppladdningskvitton, API-återläsning, godkännandestatus före/efter, progress, Crowdin QA, TM-kontroll, Hunspell-underlag, anpassade formatkontroller och uppladdningsskript finns i samma katalog med prefixet `batch-121`.
