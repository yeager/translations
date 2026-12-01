# grilo-plugins — master/po — svensk granskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/grilo-plugins/master/po/sv/>
- Radgranskad: 2026-11-24; källfil och status kontrollerade på nytt 2026-12-01
- Aktuell POT hämtad via Damned Lies API 2026-12-01: 84 aktiva strängar. POT-huvudet anger skapad 2025-06-19; senaste tillgängliga innehåll hämtat vid dagens kontroll.
- API före uppladdning: 84 översatta, 0 fuzzy, 0 oöversatta; åtgärder ReserveForTranslation och UploadTranslation tillgängliga; aktivitetssidan saknar tidigare uppladdning.
- Nya översättningar: 0
- Rättade befintliga översättningar: 21

Alla 84 aktiva strängar är översatta; 0 oöversatta och 0 fuzzy återstår. `msgcmp` bekräftar att granskningen matchar dagens POT. `msgfmt --check --check-format` passerar. `l10n-lint --language sv` har 0 fel och 0 varningar; en informationsnotis gäller formatsträngen `%s` i Flickr-namnet där svensk ordföljd flyttar platshållaren. Egen kontroll av printf-platshållare, markup, radbrytningar och acceleratorer passerar.

`hunspell -d sv_SE -l` kördes på ändrade svenska texter efter att printf-platshållare, protokollnamn och kodidentifierare filtrerats. Flaggarna `bokmärkesmetadata`, `mediaobjektet` och sammansättningsleden `ramverket`, `servern`, `fel`, `radiokanaler` och `databasen` är granskade: de är giltiga svenska sammansättningar eller böjningar i Grilo-kontext. `Magnatune`, `GStreamer`, `DLNA`, `DAAP`, `DPAP`, `Freebox`, `URI`, `BrowseObjects` och `%lu` är tekniska namn, identifierare eller formatplatshållare och förblir oförändrade.

Inskickad 2026-12-01 10:09:57 UTC med kommentaren ”Granskad och klar” (åtgärd 1582930). Aktivitetssidan visar 84/0/0 och sammanslagen fil med 0 skillnader i aktiva översättningar.
