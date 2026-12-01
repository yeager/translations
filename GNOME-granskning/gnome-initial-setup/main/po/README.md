# GNOME Initial Setup — main/po

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-initial-setup/main/po/sv/>
- Aktuell POT: 145 aktiva poster. Den hämtade svenska katalogen hade 1 oöversatt och 1 fuzzy-post; den granskade filen har 0 oöversatta och 0 fuzzy.
- Granskning: hela katalogen är radgranskad. En ny översättning har tillkommit och 20 befintliga poster har rättats för idiomatik, grammatisk precision och konsekvent GNOME-terminologi.
- Acceleratorer: inga `_ä`, `_å` eller `_ö`; den tidigare nordiska acceleratorn i ”Hoppa över” är ändrad till `_Hoppa över`.
- Validering: `msgfmt --check` och `l10n-lint --language sv` utan fel. Aktuell POT och granskad katalog har samma 145 aktiva nycklar.
- Hunspell: tekniska och domänspecifika termer, exempelvis `GNOME`, `Wi-Fi`, `OEM`, `realm`, `UTC` och platshållaren `${NAME}`, kontrolleras manuellt.
- GNOME-inskick: uppladdad till Damned Lies 2026-11-23 efter reservation, med kommentaren `Granskad och klar` (`{"result":"OK"}).

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gnome-initial-setup.main.live-2026-12-01.pot` (145 poster; SHA-256 `fbd08557fcb645dafa511827dc574f3e6f563653eb588ac4184d558820e2eb0b`). Den granskade filen matchar POT exakt.
- 21 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 11 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `nvändarnamn`, `realm`, `ortsätt`, `etagsinloggning`, `abcd.`, `UTC`, `:::z`, `NAME`, `installeraren`, `installeraren.`, `PRETTY`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583106). [Aktivitetssida](https://l10n.gnome.org/vertimus/gnome-initial-setup/main/po/sv/). Den senaste sammanslagna filen `gnome-initial-setup.main.po.merged-1583106.po` visar **145/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (143/1/1); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
