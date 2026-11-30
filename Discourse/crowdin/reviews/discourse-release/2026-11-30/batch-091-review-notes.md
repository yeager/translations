# Discourse release – batch 091 (2026-11-30)

Den färska källskanningen hittade fyra oöversatta strängar i blogginställningarna. Övriga synliga kandidater till och med sträng-ID 273672 hade redan svenska förslag och hoppades över.

## Inskick och kontroll

- Fyra nya förslag skickades via Crowdin-API och alla fyra återlästes.
- Fil 2640 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen gav inga flaggor.
- Efter batchen: 13 880/21 503 fraser och 86 383/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 167 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Lint och svlang passerade. Hunspell markerade `UTC`, som är korrekt tidszonsförkortning. Platshållare, format, identifierare och trippelbokstäver kontrollerades.

## Translation Memory

Sökning i `swedish-tm/sv-discourse.tmx` gav inga exakta träffar.

## Granskade texter

- `273674` `Publication date` → `Publiceringsdatum`
- `273676` `Leave blank to use the first publication time. For imported articles, choose a date in the past. Dates use UTC.` → `Lämna tomt om du vill använda den första publiceringstidpunkten. För importerade artiklar väljer du ett datum i det förflutna. Datum anges i UTC.`
- `273678` `Feature on the homepage` → `Lyft fram på startsidan`
- `273680` `Save settings` → `Spara inställningar`

Färsk källsnapshot, översättningsstatus, granskad PO, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-091-*`.
