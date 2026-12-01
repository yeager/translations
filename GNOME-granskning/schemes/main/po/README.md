# Schemes — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/schemes/main/po/sv/>
- POT hämtad på nytt via Damned Lies API 2026-12-01: 111 aktiva strängar. `msgcmp` bekräftar att granskningen matchar den senaste tillgängliga POT-filen.
- API före uppladdning: 111 översatta, 0 fuzzy, 0 oöversatta. Ingen tidigare uppladdning finns på aktivitetssidan; ReserveForTranslation och UploadTranslation är tillgängliga.
- Nya översättningar: 0
- Rättade befintliga översättningar: 6

Hela katalogen är radgranskad. Stilnamn, användarupplevelse, färgpalett och hjälptester är granskade. Den användarsynliga termen `hex` har rättats till ”hexadecimalt format”; funktionsanropen `<tt>rgb()</tt>` och `<tt>rgba()</tt>` är bevarade exakt. Acceleratortangenter och markup har jämförts mot källan. `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

`msgfmt --check --check-format`, `msgcmp` och `l10n-lint --language sv` passerar utan fel eller varningar. Egen kontroll av printf-platshållare, markup, radbrytningar och acceleratorer passerar. Den enda newline-avvikelsen gäller `translator-credits`, där översättarlistan avsiktligt består av flera rader. `hunspell -d sv_SE -l` flaggar endast formatdelarna `tt`, `rgb` och `rgba`; de är avsiktliga markup-/kodidentifierare.

Inskickad 2026-12-01 10:30 UTC med kommentaren ”Granskad och klar” (åtgärd 1582934). Aktivitetssidan visar 111/0/0; den sammanslagna filen matchar alla 111 aktiva översättningar.
