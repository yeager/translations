# GNOME Music — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/gnome-music/main/po/sv/>
- Aktuell POT hämtad på nytt via Damned Lies API 2026-12-01: 123 aktiva strängar; `msgcmp` bekräftar att granskningen matchar.
- API före uppladdning: 123 översatta, 0 fuzzy, 0 oöversatta. Ingen tidigare uppladdning finns på aktivitetssidan; ReserveForTranslation och UploadTranslation är tillgängliga.
- Nya översättningar: 0
- Rättade befintliga översättningar: 4

Hela katalogen är radgranskad. Snabbkommandon, navigering och inställningar använder naturlig svenska. Beskrivningen av läget `shuffle` har förtydligats: den säger nu att spellistan spelas i slumpmässig ordning och upprepas. Enumvärden som `none`, `song` och `shuffle` är tekniska värden och förblir oförändrade. `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

`msgfmt --check --check-format`, `msgcmp` och `l10n-lint --language sv` passerar utan fel eller varningar. l10n-lint visar två informationsnotiser om längre men tydliga svenska knappnamn: ”Spela i slumpmässig ordning” och ”Ta bort stjärnmärkning”. Egen kontroll av printf-platshållare, markup, radbrytningar och acceleratorer passerar. `hunspell -d sv_SE -l` flaggar endast enumvärdena `none`, `song` och `shuffle`, som inte ska översättas.

Inskickad 2026-12-01 10:50 UTC med kommentaren ”Granskad och klar” (åtgärd 1582942). Aktivitetssidan visar 123/0/0; den sammanslagna filen matchar alla 123 aktiva översättningar.
