# Dawarich – svensk radgranskning, del 3

Poster 500–699 har jämförts med engelskan. Totalt är 818 av 4 886 strängpar markerade som kontextgranskade i ledger.jsonl, inklusive tidigare integritetsgranskning.

18 formuleringar ändrades. changes.tsv redovisar ändringarna. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Rails-gränssnittet har inte körts och ingen PR har skickats.
