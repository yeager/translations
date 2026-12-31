# Dawarich – svensk radgranskning, del 8

Poster 1500–1699 har jämförts med engelskan. 22 formuleringar ändrades, bland annat texter om import, extrahering och resestatistik. Totalt är 1 783 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990. Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna.

Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Svlang-resultatet innehåller språkflaggor som behöver bedömas i kontext. Hela katalogen är ännu inte manuellt granskad och ingen PR har skickats.
