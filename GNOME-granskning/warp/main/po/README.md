# Warp — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/warp/main/po/sv/>
- Käll-POT: `warp.main.pot`, hämtad 2026-11-24
- Utgångsstatistik: 194 översatta, 0 oöversatta, 0 fuzzy
- Slutstatistik: 194 översatta, 0 oöversatta, 0 fuzzy
- Ändrade befintliga strängar: 10

Hela katalogen är radgranskad. Krypteringsterm, kopieringsmeddelanden,
serverinställningar och svenska meningskonstruktioner är rättade.
`Last-Translator` är uppdaterad till Daniel Nylander
`<gnome@danielnylander.se>`.

`msgfmt --check` och `msgcmp --use-fuzzy` är godkända. `l10n-lint` saknar
fel; dess enda varning gäller `försök`, som har samma svenska singular och
plural. Informationsnotiser gäller avsiktliga acceleratorer. Den svenska
Hunspell-ordlistan saknas lokalt. Ingen GNOME-inskickning har gjorts enligt
arbetsmålet.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `warp.main.live-2026-12-01.pot` (194 poster; SHA-256 `dc72f19246da5f556d4c147079a7b849ef8cf001636be5ce73b8d331b370dedd`). Den granskade filen matchar POT exakt.
- 9 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 1 varningar. l10n-lint flaggar identiska pluralformer för ”försök”; svenskans substantivform är densamma.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 30 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `Warp`, `Gnome`, `GTK`, `Wormhole`, `Magic-Wormhole`, `Wilke`, `peer-to-peer`, `p2p`, `e2ee`, `Magic`, `-protokollet`, `QR-kodstöd`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583125). [Aktivitetssida](https://l10n.gnome.org/vertimus/warp/main/po/sv/). Den senaste sammanslagna filen `warp.main.po.merged-1583125.po` visar **194/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
