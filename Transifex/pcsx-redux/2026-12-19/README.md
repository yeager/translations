# PCSX-Redux — svensk radgranskning

Granskad 2026-12-19 mot aktuell Transifex-API för `i18n/pcsx-redux.pot (main)`.

- Aktuell katalog: **1 277** rader; alla 1 277 har svensk måltext och ingen är tom. Den äldre inventeringens 194 tomma rader är inaktuell.
- Den äldre PO-snapshoten innehöll 1 081 poster. I det här arbetet radgranskades 207 aktuella källsträngar som saknades i snapshoten, 300 befintliga rader där aktuell svenska skilde sig från PO-versionen och 3 extra felsökningsmeddelanden. Totalt: **510** nya radgranskningar. En separat kontroll rättade även den tidigare granskade termen `Dithering` som felaktigt stod kvar på engelska i API:t.
- Tidigare backup dokumenterar 168 aktuella radgranskningar. Sammanlagt är 678 av 1 277 rader dokumenterat radgranskade; **599 återstår**. Projektet är inte färdiggranskat.
- 67 ändringar skickades till Transifex och lästes tillbaka via API. De korrigerar teknisk betydelse, felsökningsloggarnas dåtid, kartläggningsbeteende, GPU-dumpterminologi, kontrollernamn, MIPS-överflöden och svensk terminologi för ljuspistoler.
- Källkoden visar att brytpunkterna utlöses vid åtkomst som inte tidigare kartlagts; strängarna beskriver därför åtkomst **utanför kartan**. GPU-dumparnas filåtgärder använder nu samma svenska term som menyn.
- Transifex visar en officiellt granskad rad. Granskningsflaggan sattes inte via API; endast översättningsändringar som kontots behörighet tillåter uppdaterades.

## Kvalitetskontroller

`msgfmt --check` passerade för granskade PO-filer. `l10n-lint --terminology` rapporterade inga fel eller varningar. `svlang svengelska` hittade inga anglicismer. Skrivregelkontrollen godkände 150-radersomgångarna; 207-radersomgången bevarar avsiktliga kolumnmellanslag i GPU-statistik. Hunspell-träffar granskades som produktnamn, formatkoder, identifierare eller facktermer. Swedish FOSS Terminology, aktuell källkod och PCSX-Redux-TMX användes som stöd.

I grafikdialogen betyder dithering ett finkornigt mönster av bildpunkter; därför används **gitter** i denna kontext.

## TMX

Den kanoniska filen är `projekt/sv-pcsx-redux.tmx`. De granskade käll-/målparen fanns redan där som poster utan ID eller med etablerade ID. De återanvändes i stället för att dupliceras; ID tilldelades där de saknades och 23 målsegment uppdaterades. XML parsades och unika ID verifierades.

## Underlag

`live-rows-reviewed.json` innehåller aktuell API-återläsning av hela resursen. Granskningsraderna finns i `line-review-new-207.json`, `line-review-catalog-50.json`, `review-batch-051-100.json`, `review-batch-101-150.json`, `review-batch-151-200.json`, `review-batch-201-250.json`, `review-batch-251-300.json`, `review-batch-151-200.json` och rättelsefilerna. `api-write-readback.json`, QA-resultat och `tmx-update.json` innehåller verifieringsunderlag.
