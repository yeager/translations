# iD Editor `presets` — svensk granskning

Transifex-resurs: `o:openstreetmap:p:id-editor:r:presets` (svenska). Granskningen är pågående.

Vid backupen innehöll resursen 6 225 poster och 0 tomma svenska målvärden. 541 unika poster har radgranskats: 41 poster vars källtext och måltext redan fanns oförändrade i tidigare granskningar, samt 500 nya poster granskade i batch 1–10. 5684 poster återstår. Batch 1–10 ändrade 206 poster.

`current-rows.json` är en fullständig liveavläsning efter uppladdning. `review-*.json` redovisar varje rad; `changes-*.json` redovisar ändringar; `api-receipt-*.json` och `readback-*.json` sparar Transifex-svar och kontroller. En ny full avläsning bekräftade alla 6 225 poster och noll avvikelser bland de 206 ändrade posterna.

Kontrollerna kördes med svlang, hunspell-sv, l10n-lint och `msgfmt`. Batch 3–10 gav inga skrivregelfel, anglicismer eller l10n-lint-fel. Hunspell-sv flaggade några korrekta sammansättningar och facktermer, vilka bedömdes manuellt.

Taggnoteringar: `aerialway:bubble` avser ett genomskinligt, ibland infällbart väderskydd på en sittlift ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Key:aerialway:bubble)); `archaeological_site=crannog` är en historisk konstgjord ö/boplats ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Tag:archaeological_site=crannog)); `archaeological_site=roman_circus` är en romersk utomhusarena för offentliga evenemang ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Tag:archaeological_site=roman_circus)); `backcountry=*` beskriver en avlägsen vildmarksplats ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Key:backcountry)); `basin=detention` och `basin=retention` skiljer sig i om vatten släpps ut eller hålls kvar ([detention](https://wiki.openstreetmap.org/wiki/Tag:basin=detention), [retention](https://wiki.openstreetmap.org/wiki/Tag:basin=retention)); `blind=*` gäller tillgänglighet för personer med synnedsättning ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Key:blind)); `cash_in=*` anger om en bankomat tar emot kontantinsättningar ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Key:cash_in)); `connectivity=*` beskriver hur körfält i två vägsegment ansluter ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Key:connectivity)); `content=crop` anger jordbruksprodukter i en silo ([OSM Wiki](https://wiki.openstreetmap.org/wiki/Tag:content=crop)).

Swedish-TM uppdateras efter att den pågående filsammanslagningen är klar, så i slutresultatet kan projektet ligga i en enda TM-fil.
