# F-Droid webbplatsens sidor – svenskt utkast

270 poster i den hämtade engelska PO-filen har svenska värden. Kod och malluttryck har behållits där de utgör innehållet. Utkastet är lokalt och har inte skickats till Weblate. Försöket att skapa svenska för komponenten nekades med HTTP 403.

## Kontroller

- msgfmt --check-format godkänd.
- l10n-lint utan fel och varningar efter korrigering av radslut och interpunktion.
- svlang och svengelska körda på text inklusive HTML, länkar och mallkod. Träffarna behöver bedömas i sammanhang.
- Hunspell körd med sv_SE. Okända ord omfattar även namn och kod.
- Termträffar från Swedish FOSS Terminology finns i term-hints-filen. F-Droids TBX kontrollerades som XML.
- HTML och malluttryck jämfördes mot originalen. Kontextuell eftergranskning och visuell kontroll av den byggda webbplatsen återstår.

Rapporterna är råutdata och utgör ingen garanti för språklig kvalitet. Weblates komponentstatistik kan avvika från den hämtade filens antal poster.
