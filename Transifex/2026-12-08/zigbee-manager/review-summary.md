# Zigbee Manager – svensk radgranskning

Transifex API-exporten innehöll 31 rader i resursen `zigbee-manager-pot`. Alla 31 källtexter och svenska måltexter granskades rad för rad. Åtta översättningar förbättrades: produktnamnets svenska form, anslutningstillåtelse, Zigbee-nätverkets topologivisning, Python-paketets feltext, strömförsörjning, slutförd enhetsintervju och välkomsttext. Alla 31 poster markerades granskade via API.

Readback bekräftar 31/31 värden exakt, 31/31 markerade granskade och inga tomma översättningar. `msgfmt --check --check-format` passerar. `l10n-lint` rapporterar 0 fel och 0 varningar. `svlang` ger naturlighetspoäng 10/10; dess åtta ovanlighetsfynd är identifierare och produkt-/protokollnamn (Daniel Nylander, IEEE, OTA, requests, Z2M, Zigbee och Zigbee2MQTT) samt facktermen ”datumkod”. Hunspell-utdata finns i `hunspell-unknown.txt` och består av möjliga facktermer/namn för manuell bedömning.

Filer: `before.json` (API-underlag), `review-proposal.json` (ändringar), `readback.json` och `live-final.json` (verifiering), `zigbee-manager-reviewed.sv.po` (full aktuell export).
