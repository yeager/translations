# Dawarich – svensk radgranskning, del 7

Poster 1300–1499 har jämförts med engelskan. 23 formuleringar ändrades. Totalt är 1 584 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

Ändringarna omfattar bland annat inbjudningar, platsdelning, familjeplaner och statistikjämförelser. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och 4 888 strängar utan avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar. Svlang rapporterade en längdflagga och sällsynta namn eller platshållare. Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Full Rails-körning har inte gjorts och ingen PR har skickats.
