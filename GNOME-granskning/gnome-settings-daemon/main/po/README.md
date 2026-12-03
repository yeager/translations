# GNOME Settings Daemon — `main/po` (sv)

- Damned Lies: [svensk aktivitetssida](https://l10n.gnome.org/vertimus/gnome-settings-daemon/main/po/sv/)
- Gren: `main` (GNOME 51)
- Granskad: 2026-12-03
- Aktuell POT och PO hämtade från Damned Lies: 2026-12-03
- Aktivitetssidan visar 536 meddelanden i POT, uppdaterad 2026-12-01 12:05 UTC. POT-filens header har `POT-Creation-Date: 2026-10-13 13:26+0000`; innehållet matchar ändå samtliga 536 poster i aktuell PO och main-källkoden.
- Upstream-källa: `GNOME/gnome-settings-daemon`, `main`, commit `f6c8ac588dbf4555978ac6763486bc5246717845` (2026-12-01).
- Ursprunglig statistik: **536 översatta, 0 luddiga, 0 oöversatta**.
- Slutlig statistik: **536 översatta, 0 luddiga, 0 oöversatta**.
- Granskade poster: **536**.
- Nya översättningar: **0**.
- Rättade befintliga översättningar: **327**.
- Status: **Klar lokalt; inte inskickad till Damned Lies**.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Granskning

Hela katalogen granskades rad för rad mot den aktuella POT-filen och källkoden. Rättningar omfattar bland annat `kortkommandom` → `kortkommandon`, missvisande batterispänningsformuleringar i alla typer av perifera batterivarningar, svensk term för skanner, surfplatta kontra Wacom-ritplatta, nattbelysning, tangentbindningar, skrivarmeddelanden, SIM-fel och GNOME:s insticksmoduler. `RF kill` översattes till den funktion som beskrivs i källan: flygplansläge. Konfigurationsvärden, nycklar, identifierare och formatsträngar lämnades oförändrade.

## Kontroller

- `msgcmp` mot senaste POT: godkänd; alla 536 poster matchar.
- `msgfmt --check --check-format`: godkänd; 536 översatta meddelanden.
- `l10n-lint --language sv --reference <latest.pot>`: 0 fel och 2 varningar. Båda varningarna gäller korrekta, identiska svenska pluralformer (`försök` i singular och plural). Tre informationsnotiser gäller naturligt flyttad platshållare eller svensk parentes-/meningsgräns.
- Hunspell `sv_SE`: 72 unika flaggade ord granskades och dokumenteras i [hunspell-undantag](hunspell-undantag.md); inga svenska stavfel lämnades kvar.
- Egen kontroll: 0 fel i platshållare, pluralformernas antal, markup, radbrytningar och acceleratorunderstreck.
- Ingen översättningspost lämnades fuzzy eller oöversatt.
- Ingen uppladdning har gjorts till GNOME.

## Filer

- [Original PO](gnome-settings-daemon.main.sv.original.po)
- [Granskad PO](gnome-settings-daemon.main.sv.reviewed.po)
- [Unified diff](gnome-settings-daemon.main.sv.review.diff)
- [Senaste POT](gnome-settings-daemon.main.pot)
- [Damned Lies-aktivitetssida vid granskningen](activity.html)
- [Valideringsresultat](validation.json)
- [l10n-lint-resultat](l10n-lint.json)
- [Hunspell-indata](hunspell-input.txt) och [flaggar](hunspell-unknown.txt)
- [Ändringslista](review-changes.json)
