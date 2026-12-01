# tracker-miner-chatlog — master — gränssnitt

- GNOME-modul: https://l10n.gnome.org/module/tracker-miner-chatlog/
- Källa: aktuell POT via API, 2 aktiva strängar.
- Statistik före granskning: 2 översatta, 0 fuzzy, 0 oöversatta.
- Radgranskning: båda strängarna granskade; 1 befintlig översättning rättad, 0 nya, 0 fuzzy och 0 oöversatta. `Chat logs miner` blev `Chattloggsindexerare` för att beskriva processens funktion. `Last-Translator` uppdaterad till Daniel Nylander <gnome@danielnylander.se>.
- Validering: `msgfmt --check --check-format`, `msgcmp` och `l10n-lint` godkända; Hunspell-SV flaggar endast den projektspecifika sammansättningen `Chattloggsindexerare`.
- Inskickning blockerad: Damned Lies API `available_actions` returnerar tom lista (`actions: []`), så uppladdning/kommentar är inte tillgänglig. Katalogen är komplett lokalt men inte inskickad.
- Inskickningsstatus: Damned Lies API returnerade en tom `available_actions`-lista vid kontroll 2026-11-30, så filen kunde inte skickas in. Ingen uppladdning gjordes.

Livekontroll 2026-12-01: aktuell POT verifierad med `msgcmp`; statistik 2/0/0. Inskickning blockerad eftersom API:t returnerar `available_actions: []`. Ingen uppladdning gjordes.
