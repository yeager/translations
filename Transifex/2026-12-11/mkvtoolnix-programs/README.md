# MKVToolNix programs – svensk radgranskning

Granskat 2026-12-11 med Transifex REST API och nedladdad fullständig PO-katalog.

## Omfattning och resultat

- Resurs: `o:moritz-bunkus:p:mkvtoolnix:r:programs`; språkkod `sv`.
- Full aktuell resurs: 3 139 strängar. `man-pages`: 1 041 strängar. Live API-statistik efter ändringarna visar 0 tomma mål i båda resurserna.
- Radgranskning är påbörjad: 69 unika `programs`-strängar har nu dokumenterade granskningsbeslut av 3 139. Batch 1 omfattar 9 poster (13 november); batch 2 omfattar ytterligare 60 poster, i visningsordning 9–68 exklusive ID:n från batch 1.
- Batch 2 innehåller 14 korrigeringar. Oberoende API-readback bekräftade samtliga exakt. Övriga 46 mål i batchen behölls efter kontroll.
- Fullständiga svenska PO-filer för både `programs` och `man-pages` laddades ned efter ändringarna. Båda har `PO-Revision-Date: 2026-12-11 20:01+0100`.
- Kontot har översättarroll; Transifex `reviewed`- och `proofread`-flaggorna förblir avstängda. Det ersätter inte de lokala radbesluten och API-kvittona.

## Viktiga rättelser

- `Cue sheet parser` syftar här på en ljud-CD:s CUE-indexfil. Det felaktiga `Parser för kölappar` rättades till `CUE-filtolkaren`.
- `Charset` gäller teckenkodning, inte teckensnitt.
- `Increase verbosity` beskriver hur mycket information kommandoradsverktyget skriver ut och blev `Öka detaljnivån`.
- `Flushes all cached data` beskriver att buffrad data skrivs till lagring, inte att den flyttas.
- `bytes to swap` uttrycks med korrekt svensk byteform och byteordning.
- `phono filter (Columbia LP)` synkades med det befintliga termbanksförslaget `phonofilter`.

## QA

- `msgfmt --check --check-format`: godkänt för båda fullständiga PO-filerna och batch-2-PO:n.
- Batch-2 `l10n-lint --language sv --terminology`: 0 fel och 0 varningar efter att källans avslutande radbrytningar bevarats.
- `svlang`: naturlighet 10/10, inga anglicismer och inga skrivregelfel.
- Formatplatshållare `{0}`, `{1}`, `{2}`, `<NUM:2>` och avslutande `\n` verifierades mot källtexten.
- Hunspell-träffar i batchen är tekniska identifierare, CUE-/Matroska-termer eller namn. `phonofilter` verifierades mot den befintliga exakta termen i Swedish FOSS Terminology.

## Arkivfiler

`programs.sv.po` och `man-pages.sv.po` är kompletta nedladdningar från Transifex efter uppdateringen. `programs-live.json` innehåller aktuell radmetadata och måltext. Batchfilerna innehåller de 60 radbesluten, 14 före/efter-ändringar, preflight, API-svar, oberoende readback och QA. TMX-filen har 60 ID-märkta käll-/målpar. Batch 1-underlaget från 13 november bevaras för täckningsspårning.

Den gemensamma FOSS-termbanken ändrade de generella CLI-termerna `Increase verbosity.` och `Increase verbosity (can be repeated)` från `ordrikedom`/`detaljnivå` till den kontextpassande `detaljnivån`; granskningsloggen och de genererade exporterna är uppdaterade.
