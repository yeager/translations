# iD Editor `presets` — svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:presets`, svenska. Granskningen är pågående.

Senaste fullständiga API-avläsning visar 6,225 av 6,225 poster med svensk översättning och 0 tomma mål. Rad 1–5,200 har granskats i 104 block om 50 rader. 41 poster fanns i tidigare granskningsbackup; 29 överlappar de nya blocken. Totalt är 5,212 unika poster granskade och 1,013 återstår. Av 2467 ändrade poster har 2467 lästs tillbaka från API utan avvikelse; avvikelser: 0.

`review-*.json` redovisar varje rad, `changes-*.json` dokumenterar ändringar och `api-receipt-*.json` sparar skrivning och API-avläsning. `current-rows.json` är aktuell full export. Kontroller körs med svlang, Hunspell svenska, l10n-lint och `msgfmt`; verktygsflaggor bedöms manuellt i kontext. Transifex-flaggorna för granskad/slutgranskad kunde inte sättas med tillgänglig API-roll.

Tidigare granskade poster ligger i `previously-reviewed-history.json`; `previously-reviewed-overlap.json` visar vilka av dessa som sammanföll med de nya blocken.

OSM-källor för specialtermer som kontrollerats under arbetet: [skidpistens svårighetsgrad](https://wiki.openstreetmap.org/wiki/Key:piste:difficulty), [spårpreparering](https://wiki.openstreetmap.org/wiki/Key:piste:grooming), [pisttyp](https://wiki.openstreetmap.org/wiki/Key:piste:type), [parkering på körbanan](https://wiki.openstreetmap.org/wiki/Tag:parking%3Dlane), [kraftverksproduktion](https://wiki.openstreetmap.org/wiki/Key:plant:output), [järnvägsposition](https://wiki.openstreetmap.org/wiki/Key:railway:position), [lokalt manövrerade järnvägsobjekt](https://wiki.openstreetmap.org/wiki/Key:railway:local_operated), [spårplanställverk](https://wiki.openstreetmap.org/wiki/Tag:railway%3Asignal_box%3Dtrack_diagram), [lekplatsutrustning](https://wiki.openstreetmap.org/wiki/Playground_equipment), [jordbruksprodukter](https://wiki.openstreetmap.org/wiki/Key:produce), [kolonilotter](https://wiki.openstreetmap.org/wiki/Key:plots), [återvinningsmaterial](https://wiki.openstreetmap.org/wiki/Key:recycling:*), [järnvägspositionering](https://wiki.openstreetmap.org/wiki/Key:railway:position), [biosalonger](https://wiki.openstreetmap.org/wiki/Key:screen), och [provtagning](https://wiki.openstreetmap.org/wiki/Tag:healthcare%3Dsample_collection).

`swedish-tm` uppdateras efter att den pågående filsammanslagningen är klar, så i slutresultatet kan projektet finnas i en enda TM-fil.
