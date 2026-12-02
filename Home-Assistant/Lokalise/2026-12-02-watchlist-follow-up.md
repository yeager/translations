# HA Core: Huawei LTE-uppföljning

Datum: 2026-12-02. Aktuell Core-källrevision: `868dc22499588e431ccde2abd2a56cd4ae1086f8`.

## `component::huawei_lte::exceptions::serial_number_not_found_unauthenticated::message`

- **Engelsk källtext:** `Could not resolve serial number to use as unique ID for router at {url}. Try setting up credentials for the router for one startup, unauthenticated mode can be enabled after that in integration settings`
- **Äldre TMX-text:** `Kunde inte fastställa serienumret som unikt ID för routern på {url}. Ange autentiseringsuppgifter för en uppstart. Därefter kan oautentiserat läge aktiveras i integreringens inställningar.`
- **Äldre batch 0357-förslag:** `Kunde inte fastställa serienumret som unikt ID för routern på {url}. Ange autentiseringsuppgifter för en uppstart. Därefter kan oautentiserat läge aktiveras i integreringens inställningar.`
- **Aktuell Lokalise-text (behålls):** `Det gick inte att fastställa routerns serienummer på {url} för att använda det som unikt ID. Prova att ange routerns inloggningsuppgifter vid en första start. Därefter kan du aktivera oautentiserat läge i integreringens inställningar.`
- **Motivering:** Den färska Lokalise-texten uttrycker tydligt att serienumret på routern inte gick att fastställa och att routerns autentiseringsuppgifter behövs vid en första start innan oautentiserat läge aktiveras. Den är naturligare än den äldre meningsbyggnaden. `{url}` är bevarad täckande källan; direkt jämförelse visar samma platshållare i båda språken. Koden väljer detta fel när routern saknar lösenord (`homeassistant/components/huawei_lte/__init__.py`, `serial_number_not_found_unauthenticated`).
- **Lokalise-kontroll:** Direkt, cache-bustad API GET av key ID `951142993`; translation ID `9954278300`; `is_unverified=false`; ändrad `2026-12-02 08:06:33 UTC`. Texten fanns redan sparad i Lokalise; ingen ny redigering gjordes i denna uppföljning.
- **TMX:** Den äldre kanoniska posten ersattes med exakt aktuell API-text och metadata uppdaterades till aktuell källrevision. Se `tmx-readback.json`.

## Verktygskontroll

- `svlang natural`: 10/10, mycket naturlig svenska.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer.
- Hunspell flaggade `oautentiserat`, som är en korrekt böjd form i `oautentiserat läge`. `hunspell-sv` saknade dessutom motsvarande neutrumform i det utökade lexikonet. Båda huvud- och utökade ordlistan uppdaterades med `oautentiserad`, `oautentiserat` och `oautentiserade`; regressionsord och antal uppdaterades. Samtliga 22 tester passerade.
- Swedish FOSS Terminology: sökning i den HA-specifika granskade ordlistan på autentiseringsuppgifter, serienummer, router, unauthenticated och unique ID gav inga motsvarande poster; ingen direkt termrekommendation ändrar den verifierade HA-texten.

## Tidigare uppföljningsnoteringar

Hue (`component::hue::exceptions::unload_failed::message`) och iCloud (`component::icloud::...::last_wiped`) är oförändrade i aktuell källrevision och deras befintliga översättningar ligger kvar. Denna rapport ändrar inte dessa värden.
