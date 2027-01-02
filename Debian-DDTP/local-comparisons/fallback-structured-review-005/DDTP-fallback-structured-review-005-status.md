# Strukturerad fallback, femte gruppen

De tio högst Popcon-rankade tillgängliga strukturerade fallback-utkasten efter de tidigare grupperna granskades mot exakt engelsk text från signerad Debian-release. `amanda-client` var sedan tidigare osäker och ingick inte. Slutlig revision är `DDTP-fallback-structured-reviewed-005-v3.json`.

Femverktygsrapporten för v3 har 10/10 aktuella rader, inga lintfel och en rådgivande falsk metavariabelvarning om det bokstavliga filnamnet `CONFIG.SYS` i `dosbox-x`. Identifierartriage, format och liststruktur passerar. Malin upptäckte att Gwyddions ”arbitrary height fields and images” behövde knytas till höjdfälten och bilderna. Det rättades före v3; hennes oberoende hashbundna rapport `malin-independent-fallback-structured-005-v3.json` bedömer därefter 10/10 som betydelsemässigt likvärdiga.

`ddtp_enqueue_structured.py` lade alla tio i lokal `model_pending` den 2 januari 2027 efter kontroll av signerad källa, aktuell QA, struktur, innehållsomfång och triage. Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
