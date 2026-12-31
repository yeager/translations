# Dawarich – svensk radgranskning

ledger.jsonl innehåller samtliga 4 886 engelska och svenska strängpar mot dev 6473705a4a38d82a216b20874826ab489aa78990. Fältet review anger vilka par som granskats i kontext och vilka som återstår. 339 par har granskats genom genomgången av prestationskortens första 200 poster och det tidigare urvalet om integritet och behörigheter. Överlapp räknas en gång.

17 formuleringar i den här omgången ändrades. changes.tsv visar dem. swedish-localization.patch innehåller hela den lokala leveransen med tidigare ändringar. build.py återskapar patchen från föregående granskning och ledger.jsonl. Den kräver en lokal Git-kopia av Dawarich med basrevisionen.

Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser. Msgfmt och l10n-lint passerade för de ändrade texterna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Träffar i minnen och termbanker är förslag.

Återstående poster är markerade pending. Rails-gränssnittet har inte körts och ingen PR har skickats.
