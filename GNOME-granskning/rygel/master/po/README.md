# rygel — master — svenska UI

- GNOME-status före granskning: 276 översatta, 3 fuzzy, 0 oöversatta.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/rygel/master/po/sv/>
- Granskad rad: `No configuration file found, using defaults` → `Ingen konfigurationsfil hittades, använder standardvärden`.
- Åtgärd: Konfigurationsmeddelanden och den uppdaterade medieetiketten granskades mot aktuell källa.
- Ändringar: 0 nya översättningar och 5 rättade befintliga strängar jämfört med arkiverat original. Tre ingick i uppladdningen 2026-11-23; två lintfynd rättades lokalt 2026-11-27.
- Validering efter uppföljningsrättningarna: `msgcmp` mot aktuell POT och `msgfmt --check --check-format` godkända. `l10n-lint` ger 0 fel och 0 varningar; kvarvarande notiser gäller markupgränser. `hunspell-sv`-wrappen saknas i miljön, så den tillgängliga Hunspell-installationen kördes med `sv_SE`: 67 okända token granskades. Undantagen är produkt- och protokollnamn (Rygel, GStreamer, UPnP, DLNA, MPRIS), API- och kodidentifierare samt tekniska svenska sammansättningar som `mediaserver`, `mediaobjekt`, `mediamotor`, `omindexering` och `insticksmodulsalternativ`.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-22 00:00+0100.
- GNOME-inskick: den tidigare versionen laddades upp till Damned Lies 2026-11-23 efter reservation, med kommentaren `Granskad och klar` (`{"result":"OK"}`). Aktivitet 1581374 visar sammanslagning 279/0/0. De två efterföljande lint-rättningarna är inte inskickade.
- Slutlig lokal status mot POT 2026-11-27: 279 översatta, 0 fuzzy, 0 oöversatta. POT-hash: `97ac32b7818919cc6173a9b0fc595df43b776ff128da119192be197759a394ba`.
- Uppföljning 2026-11-27: extra blanksteg före kolon togs bort och `ill-formed response string` ändrades från `otydlig svarssträng` till `felaktigt formaterad svarssträng`. Ändringarna är lokala och väntar på inskickning.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `rygel.master.live-2026-12-01.pot` (279 poster; SHA-256 `97ac32b7818919cc6173a9b0fc595df43b776ff128da119192be197759a394ba`). Den granskade filen matchar POT exakt.
- 5 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 67 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Rygel`, `UPnP`, `DLNA-tjänster`, `mediaserver`, `DLNA`, `rygel`, `insticksmodulstitlar`, `insticksmodulsalternativ`, `enabled`, `title`, `entry`, `point`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583122). [Aktivitetssida](https://l10n.gnome.org/vertimus/rygel/master/po/sv/). Den senaste sammanslagna filen `rygel.master.po.merged-1583122.po` visar **279/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (276/3/0); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
