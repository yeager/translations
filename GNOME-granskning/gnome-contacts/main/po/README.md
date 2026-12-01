# GNOME Contacts — main/po

- Aktivitet: https://l10n.gnome.org/vertimus/gnome-contacts/main/po/sv/
- Senaste Damned Lies-POT: `gnome-contacts.main.pot`, 215 meddelanden (DL-sidan daterar katalogen 2026-11-10; POT-huvudet är 2026-10-16).
- Kontrollerad Git-källa: GNOME Contacts `main/po/sv.po`, arkiverad separat. Git-katalogen och DL-POT har samma källmeddelanden (`msgcmp` godkänd).
- Katalogstatistik före granskning: 215 aktiva poster, 0 fuzzy, 0 oöversatta. Pluralformerna var ifyllda.
- Katalogstatistik efter granskning: 215 aktiva poster, 0 fuzzy, 0 oöversatta.
- Nya översättningar: 0. Rättade befintliga katalogposter: 31.
- Granskade rad för rad: alla 215 aktiva poster, inklusive sex pluralposter.
- Validering: `msgfmt --check --statistics` godkänd (215 översatta meddelanden); `msgcmp` mot senaste DL-POT godkänd; `l10n-lint --language sv` 0 fel och 0 varningar; jämförelse av platshållare, markering, radbrytningar och acceleratorer utan fel.
- Hunspell-SV: endast `Inc` (företagsförkortning i copyrighttext) och `true` (avsiktligt booleskt kodvärde) återstår som rimliga undantag. Inga vanliga svenska ord flaggades.
- Inga ändringar har skickats till GNOME.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gnome-contacts.main.live-2026-12-01.pot` (215 poster; SHA-256 `0e06902ae422ddd566cc3846b76c360b94006bcbe708ba0731000f72944a8192`). Den granskade filen matchar POT exakt.
- 31 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 31 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Konfigurationsvy`, `Redigeringsvy`, `vsluta`, `Inc.`, `vCard-filer`, `ppna`, `AOL`, `Instant`, `Messenger`, `Gadu-Gadu`, `Groupwise`, `ICQ`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583101). [Aktivitetssida](https://l10n.gnome.org/vertimus/gnome-contacts/main/po/sv/). Den senaste sammanslagna filen `gnome-contacts.main.po.merged-1583101.po` visar **215/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
