# Polari — main — svenska UI

- GNOME-status före granskning: 205 översatta, 0 fuzzy, 0 oöversatta.
- Aktuell POT hämtad från Damned Lies: 205 meddelanden. POT-huvudet är daterat 2026-05-31 15:27 UTC; aktivitetssidan visar mallen uppdaterad 10 november 2026.
- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/polari/main/po/sv/>
- Granskning: samtliga 205 aktiva meddelanden radgranskade. 77 befintliga översättningar rättade; 0 nya. Förbättringar omfattar IRC-terminologi, inställningar för NickServ/Identify, rum och kanaler, användarstatusar, offentliga delningstjänster, kommandohjälp och datumformat.
- Slutlig lokal status: 205 översatta, 0 fuzzy, 0 oöversatta.
- Validering: `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` rapporterar 0 fel och 0 varningar; endast informationsnotiser om acceleratorer som flyttats till en naturligare svensk bokstav. Egen kontroll av `%`-platshållare, pluralformer, kommandometavariabler inom vinkelparenteser, radbrytningar och acceleratorantal godkänd. Inga aktiva nordiska acceleratorer.
- Hunspell-svenska: inga stavfel identifierade. Rimliga undantag: produktnamnet `Polari`, tekniska namn `Telepathy`, `Identify` och parametern `username`, samt acceleratorfragmentet `ndra` i `Ä_ndra`. `Avtysta` är korrekt i Polaris sammanhang: menyalternativet tar bort tystningen av en användare, inte ljuddämpning.
- Terminologi för rum/kanal, smeknamn, tysta/avtysta och offentlig delningstjänst finns i GNOME:s terminologilista.
- Översättarmetadata: `Daniel Nylander <gnome@danielnylander.se>`, 2026-11-26.
- GNOME-inskick: inget — enligt arbetsinstruktionen.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `polari.main.live-2026-12-01.pot` (205 poster; SHA-256 `58127a855bd9a420c8885b004a5c7d7120c4b3292d1e34898a40f26abe810afc`). Den granskade filen matchar POT exakt.
- 77 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 18 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Polari`, `Müllner`, `Identify`, `Identify-kommando`, `Identify-användarnamn`, `Identify-kommandot`, `username`, `erveradress`, `sä`, `ker`, `erkställ`, `Polari-konfiguration`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583120). [Aktivitetssida](https://l10n.gnome.org/vertimus/polari/main/po/sv/). Den senaste sammanslagna filen `polari.main.po.merged-1583120.po` visar **205/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
