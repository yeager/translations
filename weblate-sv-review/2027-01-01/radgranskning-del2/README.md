# Svensk radgranskning, del 2

Kopian innehåller granskningsloggar, ändringar, verktygsrapporter och komponentfiler. Arbetet är delvis genomfört. STATUS.md och review-status.json visar dokumenterad täckning per projekt och komponent. Radlogg är skild från verifierad publicering. Arbetsfiler ska inte betraktas som färdiga översättningar.

Verktygsrapporterna använder svlang, l10n-lint, hunspell-sv, swedish-tm och swedish-foss-terminology. Maskinella träffar behöver bedömas i sitt sammanhang. Rapporterna har olika tidpunkter och underlag. De ursprungliga rapporterna avser ögonblicksbilder, medan kompletterande rapporter omfattar granskade förslag eller senare värden.

Ändringsloggarna skiljer verifierade ändringar från redan befintliga värden och blockerade förslag. Weblate-lås och skrivskydd respekteras. Aktuella värden kan ändras efter kontrollen. Filer med skrivskyddade identifierare kan innehålla tomma mål för dessa poster.

partial-review-ledgers.tar.gz innehåller dokumenterade radbeslut och ändringsloggar. partial-tool-reports.tar.gz innehåller kompletterande kontroller. reconciled-live-history.jsonl dokumenterar utvalda skillnader mellan tidigare förslag och aktuella värden. Triliums separata reparationsloggar dokumenterar felaktiga tillfälliga mål och återställningar.

browser-upload-results.json redovisar bekräftade och misslyckade webbläsaruppladdningar. Komponentfiler i exporten har kontrollerats mot Weblate vid exporttillfället. För övriga projekt återstår radgranskning, publicering eller verifiering enligt statusfilerna.
