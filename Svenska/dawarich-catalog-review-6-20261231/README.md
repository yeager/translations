# Dawarich – svensk radgranskning, del 6

Poster 1100–1299 har jämförts med engelskan. Tio formuleringar ändrades, bland annat beskrivningen av familjens platsdelning. Totalt är 1 392 av 4 888 par markerade som kontextgranskade i ledger.jsonl.

swedish-localization.patch innehåller hela den lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990, inklusive tidigare statusfix. Strukturkontrollen gav 15 filer och noll avvikelser. Ruby 3.3.8 och I18n 1.15.2 verifierade 4 251 direkta uppslag och 316 pluraluppslag utan fel. Full Rails-körning har inte gjorts.

Msgfmt och l10n-lint passerade för ändringarna. Svlang kördes med --file på den sammanlagda ändringstexten, inklusive tidigare omgångar. Tidigare omgångars svlang-anrop saknade --file och deras tomma rapporter ska inte användas som bevis. cumulative-rapporterna ersätter dessa kontroller. Hunspell, svenska TMX-minnen och FOSS-termbanken kördes också. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Ingen PR har skickats.
