# Dawarich – svensk radgranskning, del 5

Poster 900–1099 har jämförts med engelskan. 13 formuleringar ändrades. Två nya statusnycklar och en ändring i Rails-anropet gör att registreringens status översätts. Tidigare skickade anropet engelska enabled eller disabled direkt.

Ruby-syntaxen passerade. I18n 1.15.2 verifierade båda statusvärdena på engelska och svenska. status-check.json innehåller resultaten. Full Rails-körning har inte gjorts.

ledger.jsonl innehåller nu 4 888 par, inklusive de två nya nycklarna. 1 195 par är markerade som kontextgranskade. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

Strukturkontrollen gav 15 filer och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Träffarna kräver kontextuell bedömning.

Hela katalogen är ännu inte manuellt granskad. Ingen PR har skickats.
