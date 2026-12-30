# Dawarich – svensk semantisk uppföljning

Utgångspunkt är dev-revision 6473705a4a38d82a216b20874826ab489aa78990 och den tidigare lokala svenska patchen. Den uppdaterade patchen innehåller hela språkregistreringen och de 15 svenska katalogerna.

13 förekomster ändrades i två filer. Obegränsad historik skiljs från oändlig historik, överlappande tid förklaras, en upprepning tas bort, IP-baserad stadsuppskattning förtydligas och importmeddelanden får naturligare svensk meningsbyggnad. changes.json redovisar ersättningarna.

Patchen klarade git apply --cached --check mot en ren indexkopia av revisionen. YAML- och strukturkontrollen gav 4 886 strängar och noll avvikelser. msgfmt och svlangs konsistenskontroll passerade. Hunspell, svlangs språkregler och svengelska, svenska TMX-minnen och FOSS-termbanken kördes som stöd.

L10n-lint rapporterar en printf-varning med felklassning som fel och 134 varningar, precis som före ändringarna. Felet gäller datumformatet %b %-d, %A där fälten avsiktligt byter ordning på svenska. Datumformatet provades med strftime. Inga nya lintfynd tillkom. Automatiska fynd och minnesträffar kräver kontextuell bedömning.

Granskningen omfattar utvalda riskfall. Hela katalogen är inte oberoende manuellt språkgranskad. Rails och webbläsargränssnittet har inte körts. Ingen PR har skickats.
