# Strukturerad fallback, sjätte gruppen

Tio nya Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release. Tidigare hållna `amanda-client` ingick inte. Slutlig revision är `DDTP-fallback-structured-reviewed-006-v2.json`.

Femverktygsrapporten har 10/10 aktuella rader, inga lintfel och en rådgivande falsk nummerintervallvarning för den bokstavliga paketversionen `1.0.24-2` i `emscripten`. Malins oberoende hashbundna rapport `malin-independent-fallback-structured-006-v2.json` bedömer 10/10 som betydelsemässigt likvärdiga och bekräftar versionen och två triagefynd. Käll- och kandidathash, batchhash och QA-hash verifierades lokalt.

Två exakt revisionsbundna undantag sparades i `DDTP-triage-exceptions.json` och ett utdrag finns i `DDTP-fallback-structured-006-triage-exceptions.json`: `node-accepts` har bevarade kodexempel men triageregexen fångar text mellan apostrof-innehållande backticks; X2Go:s engelska varningsrubrik `IMPORTANT` är korrekt översatt till `VIKTIGT`. Undantagen ändrar inte andra kandidater eller språkgranskningskrav. Fokuserade tester för triage och strukturerad kögrind passerade (6 tester).

Den befintliga käll-, QA- och hashgrinden lade sju poster i lokal `model_pending`. Tre andra hade redan aktiva, avvikande men ännu oprövade strukturerade revisioner från samtidig förberedelse. Den riktade `--replace-pending`-grinden ersatte dessa tre. Alla tio har nu exakt v2-kandidathash som aktiv `model_pending`-revision. Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
