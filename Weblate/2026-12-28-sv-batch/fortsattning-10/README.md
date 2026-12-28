# Scanopy – svensk lokalisering

Weblate godkände svenska. Efter import och fyra riktade rättningar återlästes samtliga 4 469 lokaliserbara värden och jämfördes exakt med den lokala filen. Weblate rapporterade 4 469 av 4 470 översatta, 0 fuzzy. Den återstående JSON-nyckeln är `$schema`, en teknisk referens som lämnats oförändrad.

Granskningen omfattade format och platshållare, l10n-lint, svlang, hunspell-sv, svensk översättningsminnesmatchning och svensk FOSS-terminologi. Terminologi och stavningsförslag bedömdes i sammanhang. Automatisk lint gav inga fel och sju varningar kring tagggrupp. Weblate rapporterade dessutom 199 strängar med någon misslyckad kontroll efter importen. Dessa kontroller är inte likvärdiga med översättningsfel och behöver fortsatt bedömning. En fullständig oberoende språkgranskning och körning av gränssnittet har inte genomförts.

Källfil, översättningsunderlag, granskningsresultat och skript ingår. Importen använde konfliktläge ignore, med separat kontroll och riktad ersättning för fyra korrigerade värden. Skripten kräver lokal Weblate-behörighet för nätverksanrop. Inga autentiseringsuppgifter ingår.
