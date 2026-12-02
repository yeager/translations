# Gitte — main — gränssnitt

- GNOME-status: [aktivitetssida](https://l10n.gnome.org/vertimus/gitte/main/po/sv/)
- Uppströmskälla: `https://codeberg.org/ckruse/Gitte`, gren `main`, hämtad 2026-11-22.
- Ursprunglig Damned Lies-katalog: 1 062 översatta, 2 fuzzy och 13 oöversatta efter synkronisering mot aktuell POT.
- Granskad katalog: 1 077 översatta, 0 fuzzy och 0 oöversatta.

13 verkligt oöversatta gränssnittstexter fylldes i och två fuzzy-poster granskades. Befintlig svenska rättades även där lint hittade verkliga problem i skiljetecken, typografiska citattecken, plural, tekniska globmönster och formuleringar.

Validering: `msgfmt --check`, plats- och formatkontroll mot aktuell POT samt `l10n-lint --language sv` gav 0 fel och 0 varningar. `hunspell-sv` har granskats; dess återstående träffar är produktnamn, Git-/CLI-syntax, protokoll, kod och tekniska sammansättningar.

Den svenska katalogen har därefter synkroniserats mot Damned Lies senaste POT: 1 133 aktiva strängar, 0 fuzzy och 0 oöversatta. Den uppdaterade granskningen innehåller nio faktiska svenska ändringar och klarar åter `msgfmt --check` samt `l10n-lint --check --language sv`. Den skickades 2026-11-23 via Damned Lies API med kommentaren `Granskad och klar`; API:t returnerade `{"result":"OK"}`.

## Statuskontroll 2026-12-01

Aktuell POT och uppladdning 1581410 omfattar 1 133 poster; uppladdningens sammanslagna fil har 1 133/0/0. GNOME-listans 0/0/1 133 är inaktuell. Den lokala granskade filen är komplett mot aktuell POT men skiljer sig från den inskickade filen i fyra URL-exempel: lokala översättningar använder `exempel.se` där uppladdningen fortfarande har `example.com`. Dessa lokala korrigeringar är inte inskickade. Ingen ny radgranskning eller uppladdning har gjorts i statuskontrollen.

## Aktuell status 2026-12-02

Damned Lies har publicerat en ny POT med 1 133 poster. Den lokala granskningen är från 2026-11-23 och ska inte göras om före 2026-12-07 enligt 14-dagarsregeln. API:t visar 0/0/1 133 och erbjuder inte `UploadTranslation`. Ingen uppladdning görs nu.
