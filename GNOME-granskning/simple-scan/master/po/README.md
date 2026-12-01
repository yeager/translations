# simple-scan — master — svenska UI

- GNOME-status före granskning: 220 översatta, 1 fuzzy, 3 oöversatta.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/simple-scan/master/po/sv/>
- Omfattning: samtliga 224 aktiva poster är radgranskade mot aktuell POT-fil.
- Åtgärd: Inställningar för efterbehandling och OCR samt e-postfelrubriken kompletterades. Tydliga fel i skannings- och dokumentterminologi, grammatik, prepositioner och acceleratorer är rättade.
- Validering: `msgcmp`, `msgfmt --check` och `l10n-lint` saknar fel. Skriptnamn, sökväg, flagga, markup, pluraler och acceleratorer är kontrollerade.
- Dokumenterade undantag: `ocrmypdf`, `simple-scan-postprocessing.sh` och `--force-ocr` bevaras som tekniska identifierare.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-23 00:00+0100.
- GNOME-inskick: inget — enligt arbetsinstruktionen.
- Slutlig lokal status: 224 översatta, 0 fuzzy, 0 oöversatta.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `simple-scan.master.live-2026-12-01.pot` (224 poster; SHA-256 `8ef42a66191567bda1a727f869d33f49305033e9c1799b0dfbd7e62e5ae6bc4b`). Den granskade filen matchar POT exakt.
- 12 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 40 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `scan`, `adf`, `skan`, `simple-scan`, `simplescan`, `SANE-enhet`, `-100`, `MIME-typ`, `MIME-typer`, `jpeg`, `png`, `application`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583124). [Aktivitetssida](https://l10n.gnome.org/vertimus/simple-scan/master/po/sv/). Den senaste sammanslagna filen `simple-scan.master.po.merged-1583124.po` visar **224/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (220/1/3); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
