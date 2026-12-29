# Rotorflight – gränssnittstext

31 riktade rättelser i den befintliga svenska arbetskopian. De omfattar bland annat versionsinformation, dokumentation och etiketter. Ändringarna är noterade i changes.json.

Sex källposter saknar engelsk text och lämnas tomma i den ursprungliga JSON-filen. De uteslöts ur lintkontrollen. Fullständig betydelsegranskning och gränssnittstestning återstår. Weblate nekade aktivering med HTTP 403. Ingen import gjordes.

msgfmt kontrollerade ändringarna. l10n-lint, svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Varningar och termträffar behöver kontextbedömning.

Hela katalogen har dessutom format- och språkkontrollerats. Se full-checks.json och full-lint.out. Fullständig semantisk granskning återstår.

Ett HTML-fel i lint är en falsk positiv träff. Källan har två öppnande strong-taggar medan svenskan har ett korrekt avslutande element. Källfelet har inte kopierats.
