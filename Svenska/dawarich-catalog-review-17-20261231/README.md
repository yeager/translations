# Dawarich – svensk radgranskning, del 17

Poster 3300–3499 har jämförts med engelskan. 31 formuleringar ändrades. Totalt är 3 548 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna gäller bland annat importfel, PhotoPrism, bakgrundsjobb och inställningar för omidentifiering. Den samlade patchen utgår från dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt passerade. L10n-lint gav noll fel och en varning om ett kortkommando. Den engelska källan innehåller beteckningen Q&A för frågor och svar, vilket utlöser en falsk träff. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
