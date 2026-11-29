# Home Assistant Core: granskningslucka 78

Datum: 2026-11-29
Lokalise-positioner: **9998–10117** (120 rader)
Core-källrevision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`

## Omfattning och kontroll

Alla 120 strängar granskades rad för rad med tidigare rapporter, aktuell Core-källa, Lokalise-livevärden, svenska terminologibeslut, platshållare och eventuella referensägare. Samtliga positioner fanns redan i historiska rapportsidor 500–506; den här kontrollen kompletterar dessa rapporter där gamla slutsatser var fel eller källvägar nu är inaktuella.

Av raderna har 73 aktiv direkt källtext och 45 referenser. Alla 45 referenser expanderades och jämfördes med 25 unika liveägare. **45/45 källtexter och översättningar matchar** efter att två menyreferenser rättats. Inga tomma översättningar, pluralrader eller platshållaravvikelser.

Åtta värden sparades via Lokalise API och GET-lästes tillbaka. TMX:en innehöll 14 av 120 nycklar före den här batchen; två av dessa hade äldre värden och rättades i minnet. De övriga 106 granskade nycklarna läggs till med källrevision och granskningsstatus.

## Ändrade strängar

| Fullständig nyckel | Befintlig svenska | Föreslagen och sparad svenska | Motivering |
|---|---|---|---|
| `component::roborock::entity::sensor::status::state::spot_cleaning` | `Punktrengörning` | `Punktstädning` | Stavfelet rättades; Roborock använder spot cleaning för en avgränsad yta. |
| `component::yale_smart_alarm::entity::binary_sensor::jam::name` | `Fastnat` | `Radiosignalstörning` | Yale-sensorn detekterar radiosignalstörning, inte att något har fastnat. |
| `component::group::selector::type::options::max` | `Maximalt` | `Maximum` | Substantivform som följer parallellt med `Minimum`. |
| `component::group::selector::type::options::range` | `Statistiskt intervall` | `Variationsbredd` | Group-källkoden räknar skillnaden mellan max och min: variationsbredd. |
| `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::addon_menu::menu_options::reconfigure_addon` | `Omkonfigurera stöd för multiprotokoll på IEEE 802.15.4-radio` | `Konfigurera om stöd för multiprotokoll på IEEE 802.15.4-radion` | Synkroniserad med den verifierade titelreferensen. |
| `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::addon_menu::menu_options::uninstall_addon` | `Ta bort stöd för multiprotokoll på IEEE 802.15.4-radio.` | `Ta bort stöd för multiprotokoll på IEEE 802.15.4-radion` | Synkroniserad med titelreferensen; felaktig punkt borttagen. |
| `component::youtube::config::step::reauth_confirm::description` | `YouTube-integrationen behöver återautentisiera ditt konto` | `YouTube-integrationen behöver autentisera ditt konto på nytt` | Ersätter direktöversatt verb med idiomatisk svenska. |
| `component::homeassistant::issues::platform_only::description` | `Integrationen {domain} stöder inte konfiguration under sin egen nyckel, den måste konfigureras under de plattformar som stöds.

För att lösa detta:

1. Ta bort `{domain}:` från din YAML-konfigurationsfil.

2. Starta om Home Assistant.` | `Integrationen {domain} stöder inte konfiguration under sin egen nyckel. Den måste konfigureras via någon av plattformarna som stöds. /  / Så här löser du problemet: /  / 1. Ta bort `{domain}:` från YAML-konfigurationsfilen. /  / 2. Starta om Home Assistant.` | Korrigerar satsfogning, behåller båda `{domain}`-platshållarna och alla instruktioner. |

## Källuppföljningar

| Nyckel | Status | Nästa kontroll |
|---|---|---|
| `component::discovergy::config::abort::reauth_successful` | Den specifika Discovergy-nyckeln saknas i aktuell Core-källa. Den gemensamma källan `common::config_flow::abort::reauth_successful` finns och har samma engelska text samt `Återautentisering lyckades`. | Kontrollera om den gamla integrationsnyckeln ska tas bort eller länkas om i Lokalise/Core-exporten. Nuvarande rad finns kvar som historisk post. |
| `component::airq::entity::sensor::absolute_humidity::name` | Saknas i aktuell AirQ `strings.json` och sensorlista. | Kontrollera om sensorn har tagits bort eller om källkatalogen saknar den; översättningen har inte klassats som aktivt källverifierad. |

## Verktyg och verifiering

- `svlang skrivregler`: inga skrivregelfel.
- Hunspell efter den nya ordlistegrenen: kvarvarande signaler är platshållare, kod- och varumärkesnamn samt `IEEE`; `arsin` är nu godkänt.
- `Arsin` är belagt som svensk kemiterm av [NE](https://www.ne.se/uppslagsverk/skola/avancerad/arsin) och [ILO:s kemikaliekort](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0222&p_lang=sv&p_version=1). Ordet lades till i Hunspell båda ordlistor och regressionstest; 19 tester passerade. Verktygsgren: `codex/ha-arsin-20261129`, commit `633bac0`. Ingen ny paketrelease skapades.
- Yale använder uttrycket radio signal jamming detection; se [Yale Alarm support](https://yalehome.co.uk/support/product-support/apps/yale-alarm-app/everyday-use/). Roborocks [manual](https://support.roborock.com/hc/en-us/article_attachments/900001170566) beskriver spot cleaning som riktad rengöring av en liten yta.
- TMX validerar med 50 490 poster (50 257 Lokalise-ID och 233 äldre källnyckel-ID); 106 poster lades till och 14 uppdaterades. Full API-återläsning och referensbevis finns i intilliggande JSON-filer.

Nästa Lokalise-position: **10118**. Core-granskningen fortsätter.
