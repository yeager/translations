# iD Editor `presets` — svensk granskning

Transifex-resurs: `o:openstreetmap:p:id-editor:r:presets` (svenska). Granskningen är pågående.

Vid backupen innehöll resursen 6 225 poster och 0 tomma svenska målvärden. 241 unika poster har radgranskats: 41 poster vars källtext och måltext redan fanns oförändrade i tidigare granskningar, samt 200 nya poster granskade i batch 1–4. 5 984 poster återstår. Batch 1–4 ändrade 91 poster.

`current-rows.json` är en fullständig liveavläsning efter uppladdning. `review-*.json` redovisar varje rad; `changes-*.json` redovisar ändringar; `api-receipt-*.json` och `readback-*.json` sparar Transifex-svar och kontroller. En ny full avläsning bekräftade alla 6 225 poster, inga tomma mål och noll avvikelser bland de 91 ändrade posterna.

Kontrollerna kördes med svlang, hunspell-sv, l10n-lint och `msgfmt`. Batch 3–4 gav inga skrivregelfel, anglicismer eller l10n-lint-fel. Hunspell flaggade enbart `crannog`, som behålls inom parentes efter en svensk betydelseförklaring.

Taggnoteringar: `aerialway:bubble` avser ett genomskinligt, ibland infällbart väderskydd på en sittlift ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Key:aerialway:bubble)); `archaeological_site=crannog` är en historisk konstgjord ö/boplats ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Tag:archaeological_site=crannog)); `archaeological_site=roman_circus` är en romersk utomhusarena för offentliga evenemang ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Tag:archaeological_site=roman_circus)).

Swedish-TM uppdateras efter att den pågående filsammanslagningen är klar, så i slutresultatet kan projektet ligga i en enda TM-fil.
