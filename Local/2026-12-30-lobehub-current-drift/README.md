# LobeHub – granskning av PR 25853

Jämförelsen gäller PR-huvudet och canary-revisionen i respektive textfil. drift.tsv listar saknade svenska nycklar, ändrade engelska texter och borttagna nycklar. summary.json innehåller antal. En ändrad engelsk text räknas här endast när den svenska nyckeln finns.

PR:n är öppen som utkast och går att sammanfoga enligt GitHub. Projektets aktuella AGENTS.md anger att svenska och övriga genererade språk ska hanteras av den dagliga auto-i18n-arbetsgången. Den kräver projektets OpenAI-konfiguration. Jag har därför lämnat PR-grenen oförändrad. De tidigare noterade språkliga felen behöver hanteras i projektets genererings- eller granskningsflöde.

Jämförelsen testar nycklar och vissa formatmarkörer. Den visar inte att alla matchande svenska texter är semantiskt korrekta.
