# Dawarich – svensk radgranskning, fortsättning

Poster 200–499 i ledger.jsonl har jämförts med engelskan. Tillsammans med tidigare granskning är 626 av 4 886 strängpar markerade som kontextgranskade. Övriga är pending.

25 formuleringar ändrades i omgången. changes.tsv visar källfiler, nycklar och före- och eftertext. swedish-localization.patch innehåller hela den samlade lokaliseringen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser. Msgfmt och l10n-lint passerade för ändringarna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Rails-gränssnittet har inte körts och ingen PR har skickats.
