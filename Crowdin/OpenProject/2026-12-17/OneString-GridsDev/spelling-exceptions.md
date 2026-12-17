# Stavningsundantag och kvarvarande QA-poster

- `Gantt-schema` i `grids.widgets.project_timeline.gantt_link`: korrekt svensk term för Gantt-diagram i projektplanering. Hunspell sv_SE och Crowdins stavningskontroll saknar termen; den behålls enligt etablerat svenskt språkbruk. [Microsofts svenska dokumentation](https://support.microsoft.com/sv-se/project/work-with-the-gantt-chart-view) använder `Gantt-schema`; svenska akademiska källor använder också termen.
- `Omfattning` i `activerecord.attributes.grids/grid.scope`: korrekt befintlig översättning. Crowdin rapporterar en duplicate-suggestion-kontroll eftersom exakt samma förslag finns två gånger sedan tidigare. Ingen textändring gjordes för att kringgå flaggan.
- Crowdin markerar också flera nya, återanvända ordval som duplicate-suggestions i förhandskontrollen. Dessa är avsiktligt konsekventa svenska termer; den bestående QA-listan efter uppladdningen innehåller endast posterna ovan.
