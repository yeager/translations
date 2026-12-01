# Calls — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/calls/main/po/sv/>
- Käll-POT: `calls.main.pot`, hämtad 2026-11-24
- Utgångsstatistik: 122 översatta, 0 oöversatta, 0 fuzzy
- Slutstatistik: 122 översatta, 0 oöversatta, 0 fuzzy
- Ändrade befintliga strängar: 3

Hela katalogen är radgranskad. Ett anslutet VoIP-konto visas nu korrekt som
anslutet, och felmeddelanden för ModemManager och DBus är rättade.
`Last-Translator` är uppdaterad till Daniel Nylander
`<gnome@danielnylander.se>`.

`msgfmt --check`, `msgcmp --use-fuzzy` och `l10n-lint` är godkända utan fel
eller varningar. Den svenska Hunspell-ordlistan saknas lokalt. Ingen
GNOME-inskickning har gjorts enligt arbetsmålet.

## Terminologirättelse 2026-11-29 — sv

- 2 befintliga översättningar ändrade till **insticksmodul/insticksmoduler**. Tekniska identifierare, kod, filnamn, platshållare och länkmål är bevarade.
- Sammanlagt 5 katalogposter skiljer sig från arkiverat original. Den här terminologigenomgångens korrigeringar har inte skickats till GNOME.


## Validering inför inskickning — 2026-11-30

- Senaste POT hämtad 2026-11-30 (SHA-256 `0c6475c33722437e0e5b0885407962dc98d68a3fa5494564dfc270151c9e55fd`), 122 strängar. `msgcmp --use-fuzzy` och `msgfmt --check --check-format` godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar.
- `hunspell-sv` kördes på de fem ändrade texterna. Endast produkt-/tekniknamnen `ModemManager` och `DBus` flaggades; de är avsiktliga undantag.
- Aktivitet 1582627 och uppladdad sammanslagen PO verifierar 122/0/0.

- Aktuell sammanfogad fil: [calls.main.sv.merged-1582627.po](calls.main.sv.merged-1582627.po), 122/0/0 och identisk med granskad fil.
