# webkit — main — svenska UI

- GNOME-status före granskning: 516 översatta, 1 fuzzy, 0 oöversatta.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/webkit/main/po/sv/>
- Granskad rad: `Favicon database not initialized yet` → `Favicon-databasen är inte initierad än`.
- Åtgärd: Favicon-databasens felmeddelande uppdaterades.
- Ändringar: 0 ny(a) översättning(ar), 1 rättad(e) befintlig(a) sträng(ar).
- Validering: `msgfmt --check`; teknisk sammansättning kontrollerad.
- Dokumenterade undantag: Favicon är etablerad teknisk term.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-22 00:00+0100.
- GNOME-inskick: inskickad 2026-11-23 via Damned Lies API med kommentaren `Granskad och klar`; API:t returnerade `{"result":"OK"}`.
- Slutlig lokal status: 517 översatta, 0 fuzzy, 0 oöversatta.


## Upstream status check — 2026-11-29

Fetched the current POT and activity page again. The archived reviewed PO is semantically identical to action 1581386 and matches the current 517-string POT; action 1581386 is dated 2026-11-23 and has the comment “Granskad och klar”. Current activity merge is 517/0/0. The public statistics API still reports 516/1/0, so the report uses the verified merged-file counts. The earlier line review is less than 14 days old; no strings were re-reviewed.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `webkit.main.live-2026-12-01.pot` (517 poster; SHA-256 `9033eb72b62067662b616937ec92775791a5b55065e6482630c775282228e4d0`). Den granskade filen matchar POT exakt.
- 3 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 89 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `ress`, `ra`, `Kop`, `iera`, `Kopier`, `mediakontroller`, `loopuppspelning`, `LRM`, `Left-to-right`, `RLM`, `Right-to-left`, `LRE`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583128). [Aktivitetssida](https://l10n.gnome.org/vertimus/webkit/main/po/sv/). Den senaste sammanslagna filen `webkit.main.po.merged-1583128.po` visar **517/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (516/1/0); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
