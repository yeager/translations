# Evolution Data Server — gnome-51/po (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/evolution-data-server/gnome-51/po/sv/>
- Damned Lies API kontrollerat 2026-12-01 21:29 UTC: 88 översatta, 0 fuzzy, 0 oöversatta. POT-filens skapandedatum är 2026-11-27 09:00+0000.
- Alla 88 aktiva källposter, inklusive kontext och pluralformer, matchar den nyligen granskade `master/po`-katalogen. Gnome-51-filen jämfördes radvis mot den granskade master-filen. Tio befintliga svenska översättningar rättades; inga nya översättningar behövdes. Master-versionen användes som stöd, och rättelserna kontrollerades mot den aktuella POT-filen och källschemat.
- `Last-Translator` uppdaterad till Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference …`: 0 fel, 0 varningar. Fyra informationsnotiser om citering och skiljetecken redovisas i JSON-resultatet; de är avsiktliga och påverkar inte betydelsen.
- Jämförelse av nycklar, pluralformer, formatplatshållare, markup och radbrytningar: 0 avvikelser.
- Hunspell-SV (`hunspell -d sv_SE`) kördes på de tio ändrade strängarna. Förväntade flaggningar: `true`, `GNetworkMonitor`, `always-online`, `USER`, `REALNAME`, `HOST`, sammansättningen `skrivbords-` samt de korrekta svenska formerna `slumringstider`, `signeraren` och `krypteraren`.

## Inskickningsstatus

Ingen uppladdning gjordes. Damned Lies-aktivitetssidan visar 100 % (88/0/0), men inga aktuella åtgärder och varnar: en annan gren är aktiv (`master`); det ska bara finnas aktivitet på en gren åt gången för att undvika dubblerat arbete och avvikelser. Jag lämnar därför `gnome-51` lokalt klar och blockerad för inskickning tills master-aktiviteten är avslutad.
