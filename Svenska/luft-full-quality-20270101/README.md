# Luft – fullständig automatisk kontroll av svenska katalogen

En ny hämtning från Babblebirds publika API omfattade 9 653 poster i 40 områden. catalog.json.gz innehåller källor och mål vid hämtningen. 9 642 poster innehöll text som kunde extraheras för språkverktygen. Övriga poster bestod av referenser eller saknade fristående text.

Fluent-parsern kontrollerade syntax samt mängderna variabel-, term- och meddelandereferenser för samtliga poster. Inga avvikelser hittades. Kontrollen bevisar inte att varje formulering är semantiskt riktig eller att alla pluralgrenar fungerar i körning.

Msgfmt passerade. L10n-lint rapporterade 2 fel och 349 varningar på den extraherade texten. De två felen gällde radbrytningar i CLI-hjälp. Efter normalisering av blanksteg rapporterades 0 fel och 347 varningar. Många varningar uppstår när variabler och attribut separeras eller när pluralalternativ läggs efter varandra i kontrollkopian. De är inte bekräftade språkfel.

Svlang, skrivregler, svengelska och hunspell-sv kördes. Svlang gav 319 träffar på ovanliga ord och 168 naturlighetsträffar i den sammanfogade kontrolltexten. Det globala naturlighetsvärdet är inte meningsfullt för hela denna tekniska katalog. Svengelska gav en träff i en GitHub-adress. Svenska TMX-minnen och FOSS-termbanken genomsöktes och gav 25 483 respektive 1 751 träffar. Dessa är kandidater för kontextuell bedömning.

De dubblerade orden och längdvarningarna granskades i källsammanhang. Bland annat sammanfogar kontrollkopian pluralalternativ och separata attribut. En längre svensk beskrivning av full appåtkomst kontrollerades också mot Lufts källkod på revision 3b5bf614a708499716cf291b80abb906af243d99. Både AppImage- och Flatpak-koden anger att ändringen gäller från nästa start.

Ingen ny översättning skickades i denna kontroll. Tidigare bekräftade ändringar redovisas i sina separata arkiv.
