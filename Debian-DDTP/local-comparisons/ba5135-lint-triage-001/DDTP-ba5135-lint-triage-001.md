# Exakt triage av 15 lintvarningar i ba5135

Källbatch: `.ddtp-offline-review/batch-ba5135b54ebff0c4547e.json`; hashbundna radbeslut finns i `DDTP-ba5135-lint-triage-001.json`. Varningarna gällde 11 paket. Tio paket hade verkliga text-, terminologi- eller egennamnsfel. Varningen om duplicerat `stöd` i Redmine var en snäv falsk träff över olika listpunkter; kandidaten innehöll ändå andra verkliga språkfel. Ingen generell lint-exception skapades.

`dpf-plugins-common` och `weechat-plugins` hade redan korrigerats och oberoende granskats i `DDTP-fallback-structured-reviewed-004-v3.json`. Övriga nio fick nya texter i `DDTP-ba5135-corrections-001-v2.json`. De nio klarade femverktygs-QA 9/9 med noll fel och noll varningar, format, liststruktur och identifierartriage. Malins rapport `malin-independent-ba5135-001-v2.json` bedömde 9/9 som betydelsemässigt likvärdiga och band resultaten till exakt källa, kandidat, batch och QA.

Den nya riktade `--replace-qa-held`-grinden i `ddtp_enqueue_structured.py` bytte ut alla 11 gamla `needs_check`-revisioner efter kontroll av tidigare QA-bevis. Varje paket har nu en aktiv lokal `model_pending`-revision och en ersatt gammal revision. Ytterligare modellsemantik och live-förhandskontroller återstår. Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.
