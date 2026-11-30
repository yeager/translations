# Home Assistant Core – radgranskning, batch 157

Datum: 2026-11-30  |  Lokalise-positioner 19358–19477  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 100 aktiva källmatchningar, 16 referenser och 4 tidigare rapporterade nycklar utan aktuell källväg. Alla 16 referenser matchar sina mål. 12 ändringar sparades och lästes tillbaka via Lokalise API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::peco::config::abort::incompatible_meter | Your meter is not compatible with smart meter checking. | Din mätare är inte kompatibel med kontroll av smarta mätare. | Mätaren är inte kompatibel med kontrollen av smarta elmätare. | Förtydligar att det gäller smarta elmätare, inte kontroll av flera ”smarta mätare”. |
| component::peco::config::progress::verifying_meter | One moment. Verifying that your meter is compatible. This may take a minute or two. | Ett ögonblick. Verifiera att din mätare är kompatibel. Detta kan ta en minut eller två. | Ett ögonblick. Vi kontrollerar att mätaren är kompatibel. Det kan ta en eller två minuter. | Gör statusmeddelandet naturligt i stället för att använda imperativet ”Verifiera”. |
| component::peco::config::step::user::data_description::county | County used for outage number retrieval | Län/County som används för hämtning av avbrottsnummer | Län som används för att hämta avbrottsdata. | Tar bort den oöversatta dubbleringen ”Län/County” och förtydligar vad datan gäller. |
| component::peco::config::step::user::data_description::phone_number | Phone number associated with the PECO account (optional). Adding a phone number adds a binary sensor confirming if your power is out or not, and not an issue with a breaker or an issue on your end. | Telefonnummer kopplat till PECO-kontot (valfritt). Att lägga till ett telefonnummer lägger till en binär sensor som bekräftar om din ström är av eller inte, och inte ett problem med en brytare eller ett problem på din sida. | Telefonnummer som är kopplat till PECO-kontot (valfritt). Om du anger ett nummer läggs en binär sensor till som visar om du har ett elavbrott, i stället för ett problem med en säkring eller något annat i din bostad. | Rättar den svårlästa satsen och skiljer elnätsavbrott från fel i bostadens elanläggning. |
| component::fan::exceptions::not_valid_preset_mode::message | Preset mode {preset_mode} is not valid, valid preset modes are: {preset_modes}. | Förinställt läge {preset_mode} är inte giltigt, giltiga förinställda lägen är: {preset_modes}. | Förinställningen {preset_mode} är ogiltig. Giltiga förinställningar är: {preset_modes}. | Minskar upprepningen och gör felmeddelandet idiomatiskt; platshållarna bevaras. |
| component::faa_delays::entity::binary_sensor::depart_delay::state_attributes::maximum::name | Maximum | Maximalt | Högsta värde | ”Maximum” står som attributnamn; den befintliga adjektivformen ”Maximalt” är ofullständig. |
| component::faa_delays::entity::binary_sensor::depart_delay::state_attributes::minimum::name | Minimum | Minimum | Lägsta värde | Gör attributnamnet parallellt med högsta värde. |
| component::faa_delays::entity::binary_sensor::ground_delay::state_attributes::average::name | Average | Genomsnittlig | Genomsnitt | Rättar den ofullständiga adjektivformen ”Genomsnittlig”. |
| component::faa_delays::entity::binary_sensor::ground_delay::state_attributes::reason::name | Reason | Anledning | Orsak | Naturligare term för förklaringen till markförseningen. |
| component::vicare::entity::water_heater::domestic_hot_water::name | Domestic hot water | Varmvatten för hushållsbruk | Varmvatten | Etablerad, kort svensk benämning; ”för hushållsbruk” tillför inget. |
| component::heos::config::step::user::data_description::host | Host name or IP address of a HEOS-capable product (preferably one connected via wire to the network). | Värdnamn eller IP-adress för en HEOS-kompatibel produkt (helst en ansluten via trådat nätverk). | Värdnamn eller IP-adress för en HEOS-kompatibel produkt (helst en som är ansluten till nätverket med kabel). | Rättar det mindre idiomatiska ”trådat nätverk”. |
| component::kodi::config::step::user::data_description::host | The hostname or IP address of the system hosting your Kodi server. | Värdnamnet eller IP-adressen för det system som är värd för Kodi-servern. | Värdnamnet eller IP-adressen för systemet där Kodi-servern körs. | Naturligare svensk formulering än ”systemet som är värd för”. |

## Verktyg och TM

- `svlang` skrivregler/anglicism: inga fynd. Hunspell utan okända ord efter tillägg av PECO och sammansättningar; 19/19 tester passerade.
- Home Assistant Core-TMX uppdaterad och validerad: 58 912 enheter (57 729 Lokalise-ID, 1 183 äldre källnycklar).
- `is_reviewed` kunde inte sättas med nuvarande API-roll (tidigare HTTP 403); måltexterna är sparade och återlästa.
- Fyra nycklar utan aktuell Core-källväg lämnades oförändrade; de är dokumenterade i tidigare rapporter.
