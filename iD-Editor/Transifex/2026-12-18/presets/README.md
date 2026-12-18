# iD Editor `presets` — svensk granskning

Transifex-resurs `o:openstreetmap:p:id-editor:r:presets`, svenska. Granskningen är pågående.

Full live-avläsning efter uppladdning visar 6 225 av 6 225 svenska poster och inga tomma mål. Rad 1–1 000 har granskats. 41 poster fanns i tidigare granskningsbackup; 14 av dem ligger inom de här radblocken. Totalt är därför 1 027 unika poster granskade och 5 198 återstår. 339 ändrade poster har lästs tillbaka från API utan avvikelser.

`review-*.json` redovisar varje rad, `changes-*.json` och `batch-*.sv.po` dokumenterar ändringar, och `api-receipt-*.json` sparar skrivning och API-avläsning. `current-rows.json` är aktuell full export. Kontroller körs med svlang, Hunspell svenska, l10n-lint och `msgfmt`; verktygsflaggor bedöms manuellt i kontext. Transifex-flaggorna för granskad/slutgranskad kunde inte sättas med tillgänglig API-roll.

Tidigare exakta matchningar ligger i `previously-reviewed-history.json`; `previously-reviewed-overlap.json` visar vilka av dessa som råkade sammanfalla med de nya blocken.

Taggkontext som verifierats i OpenStreetMap Wiki: cuisine-etiketterna [Oriental](https://wiki.openstreetmap.org/wiki/Cuisine) och [Pastry](https://wiki.openstreetmap.org/wiki/Tag:cuisine%3Dpastry); [denomination](https://wiki.openstreetmap.org/wiki/Key:denomination) och [denotation](https://wiki.openstreetmap.org/wiki/Key:denotation); [trolley:deposit](https://wiki.openstreetmap.org/wiki/Key:trolley:deposit); [dock:height](https://wiki.openstreetmap.org/wiki/Key:dock%3Aheight); [dispensing](https://wiki.openstreetmap.org/wiki/Key:dispensing); [fireplace](https://wiki.openstreetmap.org/wiki/Key:fireplace); [fishing](https://wiki.openstreetmap.org/wiki/Key:fishing); [flag:type](https://wiki.openstreetmap.org/wiki/Key:flag%3Atype); [flashing_lights](https://wiki.openstreetmap.org/wiki/Key:flashing_lights); [fire_mains](https://wiki.openstreetmap.org/wiki/Key:fire_mains); [fire_sprinkler](https://wiki.openstreetmap.org/wiki/Key:fire_sprinkler).

`swedish-tm` uppdateras efter att den pågående filsammanslagningen är klar, så i slutresultatet kan projektet finnas i en enda TM-fil.
