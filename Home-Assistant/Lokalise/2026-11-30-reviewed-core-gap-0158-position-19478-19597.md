# Home Assistant Core – radgranskning, batch 158

Datum: 2026-11-30  |  Lokalise-positioner 19478–19597  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 85 aktiva källmatchningar, 26 referenser och 9 tidigare rapporterade nycklar utan aktuell källväg. Alla 26 referenser matchar sina mål. 6 ändringar sparades och lästes tillbaka via Lokalise API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::blink::exceptions::no_path::message | Can't write to directory {target}, no access to path! | Kan inte skriva till katalogen {target}, ingen åtkomst till sökvägen! | Kan inte skriva till katalogen {target}: ingen åtkomst till sökvägen. | Rättar den oidiomatiska satskopplingen och skiljer felorsaken tydligt åt. |
| component::ping::config::step::user::data_description::host | The hostname or IP address of the device you want to ping. | Värdnamn eller IP-adress för den enhet som du vill pinga. | Värdnamnet eller IP-adressen till den enhet som du vill kontrollera med ping. | Undviker direkt engelskpåverkad verbbildning och gör syftet begripligt. |
| component::sfr_box::config::step::user::data_description::host | The hostname, IP address, or full URL of your SFR device. e.g.: `{sample_ip}` or `{sample_url}` | Värdnamn, IP-adress eller full URL för din SFR-enhet. T.ex. `{sample_ip}` eller `{sample_url}` | Värdnamn, IP-adress eller fullständig URL för din SFR-enhet. Till exempel `{sample_ip}` eller `{sample_url}`. | Rättar ”full URL” till naturlig svenska; platshållarna bevaras. |
| component::melcloud::config::step::reauth_confirm::description | The MELCloud integration needs to re-authenticate your connection details | MELCloud-integrationen måste autentisera dina anslutningsuppgifter på nytt | Du behöver autentisera MELCloud-anslutningen på nytt. | Anslutningsuppgifter autentiseras inte i sig; den aktuella texten blir felaktig. |
| component::wyoming::config::abort::no_port | No port for endpoint | Ingen port för slutpunkt | Slutpunkten saknar port. | Naturligare svensk formulering. |
| component::wyoming::config::step::zeroconf_confirm::title | Discovered Wyoming service | Wyoming-tjänst har upptäckts | En Wyoming-tjänst har upptäckts | Lägger till den artikel som saknas i den svenska meningen. |

## Verktyg och TM

- `svlang` skrivregler/anglicism: inga fynd. Hunspell utan okända ord efter tillägg av SFR-former; 19/19 tester passerade.
- Home Assistant Core-TMX uppdaterad och validerad: 59 013 enheter (57 830 Lokalise-ID, 1 183 äldre källnycklar).
- `is_reviewed` kunde inte sättas med API-rollen (tidigare HTTP 403); måltexterna är sparade och återlästa.
- Nio nycklar utan aktuell Core-källväg lämnades oförändrade och hänvisas till tidigare rapporter.
