# Strukturerad fallback, åttonde gruppen

Tio nya Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release. Tidigare hållna `amanda-client` ingick inte. Slutlig revision är `DDTP-fallback-structured-reviewed-008-v2.json`.

Femverktygsrapporten för v2 har 10/10 aktuella rader, inga lintfel och inga lintvarningar. Identifierartriage, format och liststruktur passerar. Malins oberoende hashbundna rapport `malin-independent-fallback-structured-008-v2.json` bedömer 10/10 som betydelsemässigt likvärdiga och kontrollerar bland annat Java-typparametrar, alla OpenSlide-format, Bio++-programnamn och Dust Racing-siffror.

En samtidig offlineförberedelse hade redan lagt äldre, ej granskade strukturerade utkast för samma tio källor i `qa_pending`. Den nya riktade grinden `--replace-unreviewed-qa-pending` kontrollerade exakt gammal källa och kandidat, att posten var ensam och orörd utan språk-/livegranskning eller QA-bevis samt den nya revisionens signerade källa och fullständiga QA. Elva fokuserade grindtester passerade. Därefter ersattes alla tio äldre utkast. Varje paket har nu exakt v2-kandidathash i lokal `model_pending` och sin gamla kandidat som `superseded`.

Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
