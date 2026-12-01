# Moserial — master/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/moserial/master/po/sv/>
- Käll-POT: `moserial.master.pot`, hämtad 2026-11-24
- Utgångsstatistik: 152 översatta, 0 oöversatta, 0 fuzzy
- Slutstatistik: 152 översatta, 0 oöversatta, 0 fuzzy
- Ändrade befintliga strängar: 10

Hela katalogen är radgranskad. Terminologi för seriell kommunikation,
dataströmmar och filbeskrivare är förbättrad. `Last-Translator` är uppdaterad
till Daniel Nylander `<gnome@danielnylander.se>`.

`msgfmt --check`, `msgcmp --use-fuzzy` och `l10n-lint` är godkända utan fel
eller varningar. Informationsnotiser från l10n-lint gäller produktnamn och
oförändrade TX/RX-värden. Den svenska Hunspell-ordlistan saknas lokalt. Ingen
GNOME-inskickning har gjorts enligt arbetsmålet.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `moserial.master.live-2026-12-01.pot` (152 poster; SHA-256 `663ddd07e377a62923d0bf79c3c530ea130be8a510835a5c75c4b1d4073a42a7`). Den granskade filen matchar POT exakt.
- 10 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 39 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `moserial`, `Indicator`, `DSR-inmatning`, `Ready`, `DSR`, `Carrier`, `Detect`, `CTS-inmatning`, `Clear`, `To`, `Send`, `CTS`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583114). [Aktivitetssida](https://l10n.gnome.org/vertimus/moserial/master/po/sv/). Den senaste sammanslagna filen `moserial.master.po.merged-1583114.po` visar **152/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
