# Home Assistant Core – granskning 0253-position-30878-30997

Datum 2026-12-01. Lokalise-råindex 30 878–30 997 (position är inte kvar-räkning).

## Omfattning och tidigare arbete

- 120 poster hämtades och jämfördes med källkod, aktuell Lokalise-data och tidigare rapporter. 99 nycklar fanns i den radvisa granskningen 25 november (position 30 857–30 976). De granskades inte om från början: dagens källtext jämfördes med snapshot och svensk text med den tidigare texten. Engelska källor oförändrade.
- Fem av de 99 hade ändrad svensk text sedan föregående snapshot. Alla jämfördes mot sammanhanget och bedömdes korrekt; lämnade orörda.
- 21 nycklar saknades i äldre snapshot och radgranskades nu. 3 fel rättades, sparades i Lokalise och verifierades med API GET-readback.
- 89 aktiva direkta strängar, 25 referensposter, 6 äldre källvägar utan aktuell Core-nod. Samtliga saknade vägar finns i tidigare dokumentation och uteslöts ur TM.
- Tomma: 0. Pluralposter: 0. Platshållarmismatchar: 0. Alla 25 referenskanter kontrollerades mot 23 live-ägare, mismatchar: 0.
- `svlang natural`: stickprov 10/10. Hunspell expanded flaggade endast produkt-/protokollnamn `MCP`, `SSE` och kodexemplet `admin`. FOSS-termbasen saknar särskilda MCP/Youless-termer; inga verktygsfiler ändrades.
- Youless `delivery` kontrollerades mot [Home Assistant-dokumentationen](https://www.home-assistant.io/integrations/youless/), som anger att mätvärdet gäller solel.
- TMX XML-validerad, utan dubbla translation-ID:n: 64256 poster, SHA-256 `8e97ed6fb7f2ae3e1ac31a90c4b235894ce3f031494bc86dc8830616ef802514`. Ny live-verifierad manifestbatch: 114 poster.

## Ändringar sparade

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| `component::mcp::config::abort::missing_capabilities` | MCP-servern har inte stöd för en nödvändig funktion (Tools) | MCP-servern har inte stöd för en nödvändig funktion (verktyg) | MCP-specifikationen och Home Assistant-källan använder “Tools” som funktionstyp; svensk term är “verktyg”. |
| `component::mcp::config::step::user::data_description::url` | URL till MCP-fjärrserver för SSE-slutpunkten, till exempel {example_url} | URL till MCP-fjärrserverns SSE-slutpunkt, till exempel {example_url} | Rättar den oidiomatiska sammansättningen och gör det tydligt att URL:en går till MCP-serverns SSE-slutpunkt. Platshållaren bevaras. |
| `component::youless::device::delivery::name` | Mätare för energileverans | Mätare för inmatad energi | Home Assistant-dokumentationen beskriver delivery-mätaren som mätvärdet för solel; på svenska avser det inmatad/exporterad energi. |

## Nytillkomna nycklar, granskade utan ändring

| Fullständig nyckel | Engelsk källa | Svensk text |
|---|---|---|
| `component::reolink::config::step::privacy::title` | Permission to disable Reolink privacy mode | Behörighet att inaktivera Reolinks sekretessläge |
| `component::ring::config::step::2fa::data_description::2fa` | Account verification code via the method selected in your Ring account settings. | Kontoverifieringskod via den metod som valts i inställningarna för ditt Ring-konto. |
| `component::ring::config::step::reauth_confirm::data_description::password` | Your Ring account password. | Lösenordet för ditt Ring-konto. |
| `component::ring::config::step::reconfigure::data_description::password` | Your Ring account password. | Lösenordet för ditt Ring-konto. |
| `component::ring::config::step::user::data_description::password` | Your Ring account password. | Lösenordet för ditt Ring-konto. |
| `component::ring::config::step::user::data_description::username` | Your Ring account username. | Användarnamnet för ditt Ring-konto. |
| `component::mcp::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad |
| `component::mcp::config::abort::invalid_auth` | Invalid authentication | Ogiltig autentisering |
| `component::mcp::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta |
| `component::mcp::config::error::invalid_url` | Must be a valid MCP server URL | Måste vara en giltig URL till en MCP-server |
| `component::mcp::config::error::timeout_connect` | Timeout while establishing a connection | Tidsgränsen överskreds när anslutningen upprättades. |
| `component::mcp::config::error::unknown` | Unexpected error | Oväntat fel |
| `component::mcp::config::step::user::data::url` | URL | URL |
| `component::tplink::exceptions::invalid_alarm_duration::message` | Invalid duration {duration} available: 1-{duration_max}s | Ogiltig varaktighet: {duration}. Tillåtet intervall: 1–{duration_max} s. |
| `component::youless::device::extra::name` | S0 meter | S0-mätare |
| `component::youless::device::gas::name` | Gas meter | Gasmätare |
| `component::youless::device::power::name` | Power meter | Elmätare |
| `component::youless::device::water::name` | Water meter | Vattenmätare |

## Fem tidigare granskade måltexter som ändrats sedan snapshot

- `component::incomfort::config::step::dhcp_auth::data_description::username`: tidigare **Användarnamnet för att logga in på gatewayen. I de flesta fall är detta `admin`.**, nu **Användarnamnet för att logga in på gatewayen. I de flesta fall är det `admin`.**. Källkontexten granskades; nuvarande lydelse är korrekt och lämnades orörd.
- `component::webostv::options::error::error_pairing`: tidigare **Parkopplingen misslyckades, se till att acceptera parkopplingsbegäran på TV:n och försök igen.**, nu **Parkopplingen misslyckades. Acceptera parkopplingsbegäran på TV:n och försök igen.**. Källkontexten granskades; nuvarande lydelse är korrekt och lämnades orörd.
- `component::incomfort::exceptions::timeout_error::message`: tidigare **Timeout vid anslutning till gatewayen.**, nu **Tidsgränsen för anslutningen till gatewayen överskreds.**. Källkontexten granskades; nuvarande lydelse är korrekt och lämnades orörd.
- `component::synology_dsm::config::step::backup_share::data_description::backup_path`: tidigare **Definiera sökvägen under den valda delade mappen (skapas automatiskt om den inte finns).**, nu **Ange sökvägen i den valda delade mappen. Den skapas automatiskt om den saknas.**. Källkontexten granskades; nuvarande lydelse är korrekt och lämnades orörd.
- `component::synology_dsm::config::step::backup_share::data_description::backup_share`: tidigare **Välj den delade mapp där de automatiska Home Assistant-säkerhetskopiorna ska lagras.**, nu **Välj den delade mapp där den automatiska Home Assistant-säkerhetskopian ska lagras.**. Källkontexten granskades; nuvarande lydelse är korrekt och lämnades orörd.

## Äldre nycklar utan aktiv källnod

- `component::switchbot::config::step::user::data_description::address` — `The Bluetooth MAC address of your SwitchBot device` → `Bluetooth MAC-adressen för din SwitchBot-enhet`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.
- `component::overseerr::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.
- `component::overseerr::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.
- `component::airgradient::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.
- `component::webostv::options::error::error_pairing` — `Pairing failed, make sure to accept the pairing request on the TV and try again.` → `Parkopplingen misslyckades. Acceptera parkopplingsbegäran på TV:n och försök igen.`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.
- `component::webostv::exceptions::unknown_trigger_platform::message` — `Unknown trigger platform: {platform}` → `Okänd utlösarplattform: {platform}`; historiskt dokumenterad, aktuell källväg saknas, utelämnad ur verifierad TM.

## Uppföljning

- Youless `delivery`-mätaren beskrivs i HA-dokumentationen som mätvärdet för solel. `Mätare för inmatad energi` avser inmatning till nätet; bekräfta riktningen mot enheten om modellen rapporterar den på annat sätt.
