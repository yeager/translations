# PCSX-Redux — svensk radgranskning

Granskad 2026-12-19 mot aktuell Transifex-API för `i18n/pcsx-redux.pot (main)`.

- Aktuell katalog: **1277** rader; alla 1 277 har svensk måltext och ingen är tom. Den äldre inventeringens 194 tomma rader är inaktuell.
- Den tidigare fullständiga PO-snapshoten innehöll 1 081 poster. Jämförelse med den visade 207 aktuella källsträngar som inte fanns i snapshoten; samtliga 207 radgranskades i detta arbete.
- Av de äldre, individuellt dokumenterade granskningarna finns 168 källsträngar kvar i den aktuella katalogen. I detta arbete granskades dessutom 50 befintliga rader där den aktuella översättningen skiljer sig från äldre PO-underlag. Sammanlagt finns nu dokumenterad radgranskning för 425 av 1 277 aktuella rader; **852 återstår**. Projektet är alltså inte färdiggranskat.
- Av de 257 rader som granskades i detta arbete var 207 nytillkomna sedan PO-snapshoten och 50 redan översatta. Fyra korrigeringar skickades till Transifex och lästes tillbaka via API. De gällde GPU-profilerarens radbrytningar, sökdialogens formulering, exporterat antal byte och översättningen av `underflow` till `stackunderflöde`.
- Transifex visar en officiellt granskad rad. Granskningens flagga sattes inte via API; endast översättningsändringar som kunde skickas med kontots behörighet uppdaterades.

## Kvalitetskontroller

`msgfmt --check` godkändes. `l10n-lint --terminology` rapporterade inga fel eller varningar för de två granskade omgångarna. `svlang svengelska` hittade inga anglicismer; skrivreglerna godkändes för omgången med 50 rader och flaggade endast källbevarade justeringsmellanslag i omgången med 207 rader. `svlang skrivregler` flaggade enbart avsiktliga dubbla blanksteg som bevarar indragning respektive kolumnjustering från källan. Hunspell-träffarna granskades mot filformat, kod, produktnamn och teknisk terminologi. Swedish FOSS Terminology och befintligt PCSX-Redux TMX användes som stöd.

## TMX

Den kanoniska filen är `projekt/sv-pcsx-redux.tmx`. De 207 granskade paren fanns redan där, till största delen som poster utan `tuid`; posterna återanvändes och fick identifierare i stället för att dupliceras. Fem målsegment korrigerades. XML parsades och unika identifierare verifierades.

## Underlag

`live-rows-reviewed.json` innehåller aktuell API-återläsning av hela resursen. `line-review-new-207.json` dokumenterar raderna från granskningen. `api-write-readback.json`, QA-resultat och `tmx-update.json` innehåller verifieringsunderlag.
