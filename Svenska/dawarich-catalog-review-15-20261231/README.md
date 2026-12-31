# Dawarich – svensk radgranskning, del 15

Poster 2900–3099 har jämförts med engelskan. 22 formuleringar ändrades. Totalt är 3 160 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna gäller bland annat platsradering, sammanslagning, tidslinje och kartstudion. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
