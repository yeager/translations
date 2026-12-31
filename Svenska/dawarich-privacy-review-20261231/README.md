# Dawarich – granskning av integritet och behörigheter

143 engelska och svenska textpar med ord om integritet, behörigheter, lösenord, delning och radering jämfördes. Fem formuleringar ändrades. De förtydligar geostängsel vid arkivering, delningsinställningar, verifiering av webhook-signaturer och export från Google Maps.

Ändringarna finns i changes.tsv. swedish-localization.patch innehåller hela den lokala svenska leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990, inklusive tidigare ändringar. Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser.

Msgfmt och l10n-lint passerade för de ändrade texterna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Hunspell markerade bland annat tekniska namn och geostängslet. Minnesträffar och termträffar kräver kontextuell bedömning.

Granskningen omfattar ett urval utifrån engelska riskord. Hela katalogen är ännu inte manuellt radgranskad. Rails-gränssnittet har inte körts och ingen PR har skickats.
