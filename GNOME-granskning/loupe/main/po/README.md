# loupe — main — svenska UI

- GNOME-status före granskning: 241 översatta, 4 fuzzy, 3 oöversatta.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/loupe/main/po/sv/>
- Granskad rad: `grayscale` → `gråskala`; `DCI (Gamma 2.6)` → `DCI (gamma 2,6)`.
- Åtgärd: Bildmetadata och egenskapsetiketter kompletterades.
- Ändringar: 3 ny(a) översättning(ar), 4 rättad(e) befintlig(a) sträng(ar).
- Validering: `msgfmt --check`; Rust-escape och sammankopplingsskiljetecken kontrollerade.
- Dokumenterade undantag: CMYK, sRGB och DCI är standardiserade färgrymdsbeteckningar.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-22 00:00+0100.
- GNOME-inskick: inskickad 2026-11-23 via Damned Lies API med kommentaren `Granskad och klar`; uppladdningen och den sammanslagna filen är bekräftade i aktivitetsvyn (248/0/0).
- Slutlig lokal status: 248 översatta, 0 fuzzy, 0 oöversatta.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `loupe.main.live-2026-12-01.pot` (248 poster; SHA-256 `d34e18c8c58a628143b3764df49004975e28314b659ac49a934add4b0fc47bec`). Den granskade filen matchar POT exakt.
- 9 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 23 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Loupe`, `redigeringsvy`, `Davis`, `CMYK`, `202F`, `sRGB`, `DCI`, `Rec.2020`, `ICtCp`, `PQ`, `Åte`, `sparningsåtgärd`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583111). [Aktivitetssida](https://l10n.gnome.org/vertimus/loupe/main/po/sv/). Den senaste sammanslagna filen `loupe.main.po.merged-1583111.po` visar **248/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (241/4/3); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
