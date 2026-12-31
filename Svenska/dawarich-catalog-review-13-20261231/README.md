# Dawarich – svensk radgranskning, del 13

Poster 2500–2699 har jämförts med engelskan. 20 formuleringar ändrades. Totalt är 2 768 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna gäller bland annat e-postämnen, kartkontroller och inställningar för GPS-brus. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
