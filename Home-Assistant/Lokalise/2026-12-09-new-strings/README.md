# Home Assistant Core – nya svenska strängar på Lokalise

Datum: 2026-12-09

Fullständig Lokalise-hämtning omfattade 78 724 aktiva nycklar med engelska och svenska. Filtret för oöversatta poster visade först 89 rader. Av dessa saknade 24 engelsk källtext och lämnades orörda. De övriga 65 posterna hade faktisk engelsk källa och kompletterades: SNMP (4), Matter (1), YoLink (17) och ZoneMinder (43).

Alla 65 ändringar skickades till Lokalise API och lästes tillbaka en och en med exakt matchning. Äldre granskade översättningar ändrades inte. Efter uppladdningen återstår 24 filterträffar; samtliga saknar engelsk källtext.

Källtexterna kontrollerades mot Home Assistant Core `dev`, commit `0e369f541c454837ca1b8fb9cf08022423ee422a`. PO-katalogen kompilerades med `msgfmt`: 65 översatta meddelanden. `l10n-lint`: 0 fel och 0 varningar. `svlang svengelska`: inga anglicismer. `svlang skrivregler`: inga skrivregelfel. Hunspell-listan innehåller endast produktnamn, API-/protokolltermer, kodvärden och platshållare. Samtliga 65 rader bevarar alla källans `{...}`-platshållare.

`home-assistant-core-en-sv-full.json` (78 724 nycklar) laddades ned till den lokala arbetskatalogen `/tmp/ha-core-lokalise-2026-12-09/`; dess SHA-256 finns i `source-snapshot.json`. Den stora rådumpen ligger inte i detta arkiv.
