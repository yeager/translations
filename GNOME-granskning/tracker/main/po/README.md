# Tracker — main/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/tracker/main/po/sv/>
- Käll-POT: `tracker.main.pot`, hämtad 2026-11-24
- Utgångsstatistik: 105 översatta, 0 oöversatta, 0 fuzzy
- Slutstatistik: 105 översatta, 0 oöversatta, 0 fuzzy
- Ändrade befintliga strängar: 10

Hela katalogen är radgranskad. Kommandoradsargument, felmeddelanden,
databasformuleringar och frågor om klasser är rättade. `Last-Translator` är
uppdaterad till Daniel Nylander `<gnome@danielnylander.se>`.

`msgfmt --check` och `msgcmp --use-fuzzy` är godkända. `l10n-lint` saknar
fel; dess enda varning gäller `the|a|an`, som enligt katalogens
utvecklarkommentar medvetet ska behålla de engelska artiklarna för sortering.
Informationsnotisen gäller avsiktligt skilda citattecken. Den svenska
Hunspell-ordlistan saknas lokalt. Ingen GNOME-inskickning har gjorts enligt
arbetsmålet.

## Korrigering av kommandoradsmetavariabler (2026-11-24)

- 1 befintlig sträng korrigerad: beskrivande kommandoradsargument översatta till svenska.
- Validering: `msgfmt --check`; `l10n-lint`-regeln `metavariable-translation` ger inga kvarvarande träffar i de 295 granskade huvudgrenarnas kataloger.
- Ändringen är lokal och har inte skickats till GNOME.

Livekontroll 2026-12-01: aktuell POT verifierad med `msgcmp`; statistik 105/0/0. Inskickning blockerad eftersom API:t returnerar `available_actions: []`. Ingen uppladdning gjordes.
