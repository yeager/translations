# Dawarich – svensk kontextgranskning

Sex texter granskades mot engelska och förtydligades. Ändringarna gäller sammanslagning av platser, GPS-brus, resornas presentation, affischer och tidsberäkning för prestationer. changes.tsv visar före- och eftertext.

swedish-localization.patch innehåller hela den lokala leveransen, inklusive språkregistreringen och tidigare korrigering av interpolationen vid export. Basrevisionen på dev är 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser. För de sex ändrade texterna gav l10n-lint noll fel och varningar. Msgfmt, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes också. Hunspell markerade bland annat polparallellen och platshållaren survivor. Termträffar och minnesförslag är stöd för mänsklig bedömning.

Detta är en riktad granskning. Hela katalogen har ännu inte genomgått en ny manuell radgranskning och Rails-gränssnittet har inte körts. Ingen PR har skickats.
