# Luft och Roof – svensk leveranskontroll

Kontrollerat 2026-12-30. Babblebirds offentliga svenska katalog hade 10 022 översatta poster utan inaktuella poster. Samtliga källor och måltexter matchade Lufts officiella PR 25 och Roofs huvudgren. Lufts PR 25 var öppen och sammanslagningsbar vid kontrollen. PR 22 och Roof PR 1 hade redan slagits samman.

Lufts huvudgren innehöll 7 447 matchande poster, en avvikande måltext och 1 601 saknade poster jämfört med den offentliga katalogen. Roofs huvudgren matchade 973 poster. Se main-delivery.json och official-delivery.json för revisioner och avgränsning.

Fluent kunde tolka alla poster. Variabel- och termmängder överensstämde. msgfmt, svlang consistency, l10n-lint, svlang, svengelska och hunspell kördes. l10n-lint gav noll fel och 988 varningar, varav 973 rörde ordlistan och 15 upprepningar. Upprepningarna i de granskade exemplen kom från separata attribut eller sökord. Ordlisteträffar behöver kontextuell bedömning. FOSS-termbanken och 179 TMX-filer användes för att ta fram kandidater.

Den publicerade startsidan svarade med HTTP 200 och lang=sv. Av 86 enkla texter hittades 76 ordagrant i den hämtade HTML-sidan. Detta kontrollerar inte dynamiska vyer eller andra rutter.

Inga nya PR:er skapades. Leveransen följer Babblebirds befintliga PR.
