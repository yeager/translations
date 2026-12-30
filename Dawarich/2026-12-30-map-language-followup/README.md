# Dawarich – svensk kart- och geokodningstext

Tre texter har förtydligats. Det framgår nu att Automatiskt är ett alternativ för kartmatchningsleverantören, varför äldre inställningar inte följde med och vad statistiken över omvänd geokodning avser. changes.tsv visar engelska original samt före- och eftertext.

swedish-localization.patch innehåller hela den lokala svenska leveransen och gäller revision 6473705a4a38d82a216b20874826ab489aa78990. Bygget använder källfiler från just den revisionen. Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser.

Msgfmt och l10n-lint passerade för de tre ändrade texterna. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Minnesträffar är förslag och verktygen ersätter inte språkgranskning.

Rails-gränssnittet har inte körts. Leveransen är lokal och har inte skickats till upstream.
