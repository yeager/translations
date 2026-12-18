# iD Editor `presets` — svensk granskning

Resurs på Transifex: `o:openstreetmap:p:id-editor:r:presets` (svenska).

Granskningen är pågående, inte färdig. Den aktuella resursen innehåller 6 225 översättningsposter och 0 tomma målvärden. Vid säkerhetskopieringen hade 191 unika poster radgranskats: 41 poster vars källtext och svenska översättning var oförändrade jämfört med en tidigare backup, samt 150 nya poster granskade i batch 1–3. 6 034 poster återstår.

`current-rows.json` är en fullständig liveavläsning efter uppladdning. `review-*.json` redovisar varje granskad rad; `changes-*.json` redovisar de ändrade översättningarna; `api-receipt-*.json` och `readback-*.json` sparar Transifex-svar och kontroller. Batch 1–3 uppdaterade sammanlagt 78 poster. Fullständig avläsning bekräftade att alla 78 fortfarande har förväntat värde och att inga målposter är tomma.

Kvalitetskontroller kördes med svlang, hunspell-sv, l10n-lint och `msgfmt`. Batch 3 gav inga skrivregelfel, inga upptäckta anglicismer, noll l10n-lint-fel och giltig PO-syntax. Hunspell flaggade enbart `crannog`, en specialiserad historisk term som behölls i parentes efter den svenska förklaringen.

Termnoteringar: `aerialway:bubble` avser ett genomskinligt, ibland infällbart väderskydd på en sittlift, inte en kabin ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Key:aerialway:bubble)); `archaeological_site=crannog` är en historisk konstgjord ö/boplats ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Tag:archaeological_site=crannog)).

Swedish-TM uppdateras efter att den pågående sammanslagningen är klar, så att projektet kan lagras i en enda TM-fil.
