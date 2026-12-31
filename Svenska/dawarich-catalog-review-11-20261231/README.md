# Dawarich – svensk radgranskning, del 11

Poster 2100–2299 har jämförts med engelskan. 15 formuleringar ändrades. Totalt är 2 373 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna gäller bland annat kartmeddelanden, affischformat, platssökning och urval. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
