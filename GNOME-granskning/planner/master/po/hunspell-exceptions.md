# Hunspell-SV-undantag: Planner

Kontrollerat med `hunspell -d sv_SE` efter att acceleratorstreck tagits bort. 52 okända förekomster motsvarade 27 unika token. Ingen vanlig svensk UI-text bedömdes vara felstavad.

Godtagbara undantag är produkt- och projektnamn (`Planner`, `Planners`, `Project` i `MS Project`), Gantt-termer (`Gantt`, `Gantt-vyn`, `Gantt-schema`, `Gantt-kolumner`), tekniska identifierare och format (`SQL-URI`, `URI`, `URI:er`, `WBS`, `FS`, `UID`, `EDS-UID`, `BEGIN-kommando`, `--help`), en källidentifierare (`dialog1`), svenska kvartalsförkortningar (`kv`, `Kv`), formatdelen `04d` i `%04d`, samt `Resurs-` som är avsiktligt avstavat över en radbrytning.

Termer som lades till eller rättades i denna granskning inkluderar `Tidsmarginal`, `Textlista`, `avvikande dagar`, `baskalender`, `aktivitetsbegränsning`, `stödlinjer` och `Gantt-schema`.
