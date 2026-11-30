# Home Assistant Core – radgranskning, batch 153

Datum: 2026-11-30  |  Lokalise-positioner 18878–18997  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 21 aktiva källmatchningar, 4 referenser och 95 historiska nycklar utan aktuell källväg. Alla fyra referenser matchar sina mål; de 95 källfrånvarande nycklarna fanns i tidigare rapporter. Sex ändringar sparades och lästes tillbaka via API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::v2c::entity::sensor::house_power::name | House power | Hus effekt | Husets effekt | Naturlig svensk ordföljd; tydliggör att det är effekten för huset. |
| component::zwave_js::services::set_config_parameter::fields::value_format::description | Format of the value, 0 for signed integer, 1 for unsigned integer, 2 for enumerated, 3 for bitfield. Used in combination with 'Value size' when a config parameter is not defined in your device's configuration file. Cannot be combined with 'Bitmask'. | Format för värdet, 0 för signerat heltal, 1 för osignerat heltal, 2 för enumrerat, 3 för bitfält. Används i kombination med 'Value size' när en konfigurationsparameter inte är definierad i enhetens konfigurationsfil. Kan inte kombineras med 'Bitmask'. | Format för värdet: 0 = signerat heltal, 1 = osignerat heltal, 2 = uppräknat värde, 3 = bitfält. Används tillsammans med Värdestorlek om enhetens konfigurationsfil saknar parametern. Kan inte användas tillsammans med Bitmask. | Rättar stavning och grammatik, och använder de svenska fältnamn som visas i tjänsten. |
| component::zwave_js::services::set_config_parameter::fields::value_format::name | Value format | Värde format | Värdeformat | Sammansatt ord skrivs ihop på svenska. |
| component::zwave_js::services::set_config_parameter::fields::value_size::description | Size of the value, either 1, 2, or 4. Used in combination with 'Value format' when a config parameter is not defined in your device's configuration file. Cannot be combined with 'Bitmask'. | Värdets storlek, antingen 1, 2 eller 4. Används i kombination med 'Value format' när en konfigurationsparameter inte är definierad i enhetens konfigurationsfil. Kan inte kombineras med 'Bitmask'. | Värdets storlek: 1, 2 eller 4. Används tillsammans med Värdeformat om enhetens konfigurationsfil saknar parametern. Kan inte användas tillsammans med Bitmask. | Använder det korrigerade svenska fältnamnet och mer naturlig instruktionstext. |
| component::zwave_js::services::set_config_parameter::fields::value_size::name | Value size | Värde storlek | Värdestorlek | Sammansatt ord skrivs ihop på svenska. |
| component::update::entity_component::_::state_attributes::auto_update::name | Auto update | Uppdatera automatiskt | Automatisk uppdatering | Attributets namn bör vara ett substantiv; befintlig text är en uppmaning. |

## Verktyg och TM

- `svlang` skrivregler och anglicismkontroll: inga fynd. Hunspell standard/utökad: inga okända ord.
- Home Assistant Core-TMX uppdaterades och validerades: 58 465 enheter (57 282 Lokalise-ID, 1 183 äldre källnycklar).
- `is_reviewed` kan inte aktiveras med API-rollen (HTTP 403 tidigare); måltexterna är sparade och återlästa.
- De 95 inaktiva nycklarna lämnades oförändrade och hänvisas till redan arkiverade rapporter.
