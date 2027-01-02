# Strukturerad fallback, första tio paketen

Tio Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release och fick svenska textkorrigeringar samt samma liststruktur. Slutlig revision är `DDTP-fallback-structured-reviewed-001-v4.json`. Tidigare v1–v3 är ersatta.

Femverktygsrapporten för v4 har 10/10 aktuella rader, inga lintfel och fem rådgivande interpunktionsvarningar på två paket. Engelska källan har dubbelt sluttecken för `xfce4-power-manager`; `libmad0` har ovanlig slutinterpunktion. Inga ord eller listpunkter saknas på grund av dessa varningar. Rådgivande identifierartriage gav inga kvarvarande frågor.

Malins oberoende rapport `malin-independent-fallback-structured-001-v4.json` bedömer 10/10 som betydelsemässigt likvärdiga och binder varje beslut till exakt käll- och kandidathash, samt till batch- och femverktygsrapportens SHA-256. Hasharna verifierades lokalt före köläggning.

`ddtp_enqueue_structured.py` lade alla tio i lokal `model_pending` den 2 januari 2027. Den befintliga grinden kontrollerade åter signerad källa, struktur, aktuell QA, innehållsomfång och triage. Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
