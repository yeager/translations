# F-Droid – teknisk granskning av byggdokumentationen

Fem poster i byggmetadata och reproducerbara byggen rättades. Bland annat förtydligades nativ kod, resursminskning och en mening om Android SDK. Gradle-uppgiften skrevs `assemble<flavors>Release`. Den engelska källtexten har stavningen `assembel`, som ser ut att vara ett skrivfel. [Androids dokumentation](https://developer.android.com/build/building-cmdline) visar motsvarande `assembleDemoDebug`. Källans stavning har dokumenterats i changes.json.

Alla 2 039 källnycklar matchar aktuell engelsk Weblate-export. Markdown-länkmål bevarades. En befintlig webbadress har dessutom formaterats som en länk i en annan post.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes. L10n-lint gav 0 fel och 0 varningar för de fem ändrade posterna. Den manuella kontrollen avsåg dessa poster.

Svenska saknas fortfarande för Website Docs i Weblate enligt den tidigare behörighetskontrollen. Katalogen är lokal och har inte laddats upp.
