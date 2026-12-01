# GHex — master — svenska UI

- GNOME-status före granskning: 260 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT hämtad från Damned Lies: 260 meddelanden; POT-huvudets datum är 2026-10-14 18:41 UTC. Aktivitetssidan visar mallens senaste datum 10 november 2026.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/ghex/master/po/sv/>
- Källkontext: `src/preferences.ui` och hjälptexten för utskriftsinställningen bekräftar att “Span across lines” anger antalet rader som skuggas.
- Granskning: alla 260 aktiva strängar radgranskade. 60 befintliga översättningar rättade; 0 nya översättningar. Bland rättningarna finns ett Brasero-fel i licenstexten, felaktiga “flytande” taltyper, stavfelet “Klista”, terminologi för hexadecimalredigering och naturligare felmeddelanden.
- Slutlig lokal status: 260 översatta, 0 fuzzy, 0 oöversatta.
- Validering: `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` rapporterar 0 fel och 1 varning: bindestrecket i det oförändrade amerikanska ZIP+4-postnumret `02110-1301` i Free Software Foundation-adressen. Informationsnotiser gäller godkända flyttade acceleratorer och oförändrat ASCII. Egen kontroll av platshållare, markup, radbrytningar och acceleratorantal godkänd; inga aktiva `_ä`, `_å` eller `_ö`.
- Hunspell-svenska: inga stavfel hittades. Dokumenterade undantag bland ändrade strängar: produktnamnet `GHex`; tekniska termer `ASCII`, `Quadword`, `little-endian`, `0x`, `fd`; samt korrekta sammansättningar som `hexdata`, `hexsiffra`, `byteintervall`, `byteposition` och `hexvyn`. Acceleratorn `_` delar upp `Å_ngra` och `Å_terställ` i ordfragment.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-26.
- GNOME-inskick: inget — enligt arbetsinstruktionen.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `ghex.master.live-2026-12-01.pot` (260 poster; SHA-256 `2a78cc919d1c9d0454433f03003393ce733ccf3f9f0fa3c07f2c54e99edc6ff6`). Den granskade filen matchar POT exakt.
- 60 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 1 varningar. l10n-lintens tankstrecksnotis gäller postnumret `02110-1301` i Free Software Foundations adress (ZIP+4), som ska återges exakt.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 53 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `GHex`, `hexadecimalredigering.`, `ASCII-representationen`, `Logan`, `Rathbone`, `ASCII`, `License`, `Free`, `Foundation`, `GHex.`, `Inc.`, `Fifth`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583099). [Aktivitetssida](https://l10n.gnome.org/vertimus/ghex/master/po/sv/). Den senaste sammanslagna filen `ghex.master.po.merged-1583099.po` visar **260/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
