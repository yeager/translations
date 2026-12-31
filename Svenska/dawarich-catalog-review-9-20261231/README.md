# Dawarich – svensk radgranskning, del 9

Poster 1700–1899 har jämförts med engelskan. 16 formuleringar ändrades. Totalt är 1 981 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna omfattar reseberättelser, årsstatistik och meddelanden om demodata och platsdelning. Månadsetiketten för största månad förtydligades utifrån beräkningen i year_totals_calculator.rb.

swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990. Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
