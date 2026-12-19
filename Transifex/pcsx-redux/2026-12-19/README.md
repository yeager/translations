# PCSX-Redux — svensk radgranskning

Granskad 2026-12-19 mot aktuell Transifex-API för `i18n/pcsx-redux.pot (main)`.

- Aktuell katalog: **1 277** rader; alla 1 277 har svensk måltext och ingen är tom. Den äldre inventeringens 194 tomma rader är inaktuell.
- Den äldre PO-snapshoten innehöll 1 081 poster. I det här arbetet granskades 207 aktuella källsträngar som saknades i snapshoten, 100 befintliga rader där översättningen skilde sig från PO-versionen och ytterligare 3 felsökningsmeddelanden. Totalt: **310** radgranskade rader.
- Tidigare backup dokumenterar 168 aktuella radgranskningar. Tillsammans är 478 av 1 277 rader dokumenterat radgranskade; **799 återstår**. Projektet är inte färdiggranskat.
- Nio rättelser skickades till Transifex och lästes tillbaka via API. De korrigerar teknisk betydelse, meningsbyggnad eller loggarnas dåtid.
- Transifex visar en officiellt granskad rad. Granskningsflaggan sattes inte via API; endast översättningsändringar som kontots behörighet tillåter uppdaterades.

## Kvalitetskontroller

`msgfmt --check` passerade för granskade PO-filer. `l10n-lint --terminology` rapporterade inga fel eller varningar. `svlang svengelska` hittade inga anglicismer. Skrivregelkontrollen godkände 100-radersomgångarna; de fyra dubbelmellanslagen i 207-radersomgången bevarar avsiktlig kolumnjustering från källans GPU-statistik. Hunspell-träffar granskades som produktnamn, formatkoder, identifierare eller facktermer. Swedish FOSS Terminology och PCSX-Redux-TMX användes som stöd.

I grafikdialogen betyder dithering ett finkornigt mönster av bildpunkter; därför används **gitter** i denna kontext, inte generell färgutjämning.

## TMX

Den kanoniska filen är `projekt/sv-pcsx-redux.tmx`. De granskade käll-/målparen fanns redan där som poster utan ID eller med etablerade ID. De återanvändes i stället för att dupliceras; ID tilldelades där de saknades och fem målsegment uppdaterades. XML parsades och unika ID verifierades.

## Underlag

`live-rows-reviewed.json` innehåller aktuell API-återläsning av hela resursen. `line-review-new-207.json`, `line-review-catalog-50.json`, `review-batch-051-100.json` och `line-review-corrections-3.json` dokumenterar radgranskningarna. `api-write-readback.json`, QA-resultat och `tmx-update.json` innehåller verifieringsunderlag.
