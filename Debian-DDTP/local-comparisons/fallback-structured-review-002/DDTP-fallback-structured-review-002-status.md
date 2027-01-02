# Strukturerad fallback, nästa tio paketen

Tio ytterligare Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release och fick svenska textkorrigeringar med bevarad liststruktur. Slutlig revision är `DDTP-fallback-structured-reviewed-002-v4.json`. Tidigare revisioner är ersatta.

Femverktygsrapporten för v4 har 10/10 aktuella rader, inga lintfel och inga lintvarningar. Identifierartriage, formatvalidering och käll-/liststrukturkontroll passerar. Malins oberoende rapport `malin-independent-fallback-structured-002-v4.json` bedömer 10/10 som betydelsemässigt likvärdiga och binder varje beslut till exakt käll- och kandidathash samt batch- och QA-SHA-256. Efter hennes kontroll återställdes ordet ”alla” i libgnutls28-dev och hon verifierade den nya v4-hashen.

`ddtp_enqueue_structured.py` lade alla tio i lokal `model_pending` den 2 januari 2027. En samtidig förberedelsearbetare höll först låset; köläggning lyckades efter att den hade slutfört sin körning. Den befintliga grinden kontrollerade åter signerad källa, struktur, aktuell QA, innehållsomfång och triage. Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
