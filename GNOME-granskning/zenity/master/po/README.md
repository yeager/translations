# Zenity — master/po

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/zenity/master/po/sv/>
- Granskad: 2026-11-26
- Aktuell POT: 203 aktiva strängar; 203 översatta, 0 fuzzy och 0 oöversatta. POT skapad 2026-11-25 21:43 UTC.
- Damned Lies markerar modulen som inaktiv och visar inga aktuella åtgärder. Den senaste POT-filen och svenska PO-filen är tillgängliga.
- Nya översättningar: 0
- Rättade befintliga översättningar: 63
- `Last-Translator` uppdaterad till Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgfmt --check --statistics`: godkänd, 203 översatta meddelanden.
- `msgcmp --use-fuzzy` mot senaste POT: godkänd.
- `l10n-lint --language sv --reference zenity.master.po.pot`: 0 fel och 3 varningar. Samtliga tre gäller engelsk källmetadata med formen `(Since: 4.x)`, naturligt återgiven på svenska som `(från version 4.x)` utan kolon. Informationsnotiser gäller svensk procentplacering, acceleratorn för `_Cancel` och svensk formulering runt en kryssruteetikett.
- Egna kontroller: samtliga 203 nycklar matchar; C-platshållare, XML/HTML-markup, radbrytningar och antal acceleratorer matchar källan.
- `hunspell-sv` kördes på ändrade texter. Undantag: `Ikonfilen` (böjd form av den korrekta sammansättningen *ikonfil*) och `Zenity` (produktnamn). Se `hunspell-sv-undantag.txt`.

Ingen GNOME-inskickning har gjorts.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `zenity.master.live-2026-12-01.pot` (203 poster; SHA-256 `740ef245c4d1255970345352be7296c921f8ab865ab57b23418d1e9a9a15532d`). Den granskade filen matchar POT exakt.
- 63 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 3 varningar. l10n-lint flaggar borttagen kolon i versionsmetadata av formen ”Since: 4.4”; den svenska formuleringen anger versionsgränsen naturligt utan kolon.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 38 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Zenity`, `skalskript`, `--extra-button`, `--file-selection`, `utfasad`, `Zenity.`, `zenity`, `--help`, `stdin`, `UTFASAD`, `--icon`, `IKONNAMN`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583126). [Aktivitetssida](https://l10n.gnome.org/vertimus/zenity/master/po/sv/). Den senaste sammanslagna filen `zenity.master.po.merged-1583126.po` visar **203/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
