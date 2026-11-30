# gnome-network-displays — master/po — svensk granskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-network-displays/master/po/sv/>
- Granskad: 2026-11-23
- Aktuell POT: 35 aktiva strängar
- Nya översättningar: 0
- Korrigerade befintliga översättningar: 4

## Ändringar och validering

Granskningen rättar korta anslutnings- och installationsmeddelanden utan att
ändra produktnamn, protokoll, kodektermer eller C-formatet `%s`. PO-rubriken
anger Daniel Nylander som senaste översättare.

`msgfmt --check`, `msgcmp --use-fuzzy` och `l10n-lint` är godkända utan fel
eller varningar. Den granskade filen är komplett och fuzzy-fri.

- GNOME-inskick: 2026-11-26 via Damned Lies API; kommentaren `Granskad och klar` och aktivitetssidan verifierade; statistik 35/0/0.

## Eftergranskning av kodektermer — 2026-11-29

De två strängarna för codec-insticksmoduler har rättats till **”En av följande insticksmoduler för kodekar krävs …”**. Den inskickade versionen från 2026-11-26 använder den äldre formuleringen; rättelsen är endast lokal och har inte skickats till Damned Lies.

Aktuell POT hämtad 2026-11-29: 35 strängar, SHA-256 `dbceebae72a59c2c851d1357eec6c6059e08b6ef78c7b793dea270548ee51dcc`. Katalogen är 35/0/0 (översatta/fuzzy/oöversatta). Två befintliga översättningar korrigerades; inga nya strängar tillkom. `msgcmp --use-fuzzy`, `msgfmt --check --check-format` och `l10n-lint` passerar; lint har 0 fel och 0 varningar. Formatsträngar och radbrytningar är oförändrade. Hunspell flaggade inga av de nya orden; övriga okända ord är tekniska produktnamn, protokoll och sammansättningar listade i `network-hunspell-unknown.txt`.
