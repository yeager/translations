# Home Assistant Core – granskning av Lokalise-batch 0244

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 798–29 917.

## Omfattning och kontroller

- 120 poster granskades: 92 direkta strängar, 20 referenser och 8 historiska nycklar vars källväg saknas i aktuell Core.
- 11 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 20 referenser verifierades live mot 17 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål, pluralformer eller placeholder-avvikelser i batchen.
- De 8 poster vars källväg saknas står för fortsatt uppföljning och ingår inte som ny aktuell källtext i TMX.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::peblar::entity::sensor::energy_session::name` | Session energi | Energi under sessionen | Korrigerar felaktig nominalfogning. |
| `component::peblar::entity::sensor::energy_total::name` | Livstid energi | Total energi under drifttiden | Korrigerar felaktig nominalfogning. |
| `component::peblar::entity::sensor::charge_current_limit_source::name` | Begränsa källan | Orsak till laddningsbegränsning | Nuvarande text är en uppmaning och ändrar betydelsen. |
| `component::peblar::entity::sensor::charge_current_limit_source::state::group_load_balancing` | Grupp-lastbalansering | Lastbalansering i grupp | Naturlig svensk term. |
| `component::plugwise::config::abort::not_the_same_smile` | Det konfigurerade Smile-ID:t matchar inte Smile-ID på den begärda IP-adressen. | Det konfigurerade Smile-ID:t stämmer inte överens med Smile-ID:t på den angivna IP-adressen. | Rättar bestämd form och gör formuleringen idiomatisk. |
| `component::peblar::entity::number::charge_current_limit::name` | Gräns för laddning | Laddningsgräns | Kortare sammansatt namn. |
| `component::peblar::entity::sensor::cp_state::state::suspended` | Avstängd | Pausad | Suspended beskriver pausat laddningstillstånd, inte avstängt. |
| `component::weheat::entity::binary_sensor::indoor_unit_auxiliary_pump_state::name` | Inomhusenhet extra vattenpump | Inomhusenhetens extra vattenpump | Rättar saknat genitiv-s. |
| `component::weheat::entity::binary_sensor::indoor_unit_dhw_valve_or_pump_state::name` | Inomhusenhet varmvattenventil eller vattenpump | Inomhusenhetens varmvattenventil eller vattenpump | Rättar svensk ordföljd och genitiv. |
| `component::weheat::entity::binary_sensor::indoor_unit_electric_heater_state::name` | Inomhusenhet elektrisk värmare | Inomhusenhetens elvärmare | Rättar svensk ordföljd. |
| `component::weheat::entity::binary_sensor::indoor_unit_gas_boiler_state::name` | Inomhusenhet gaspanna uppvärmning tillåten | Uppvärmning med inomhusenhetens gaspanna tillåten | Rättar ordföljd; detta är en status. |
| `component::weheat::entity::binary_sensor::indoor_unit_water_pump_state::name` | Inomhusenhet vattenpump | Inomhusenhetens vattenpump | Rättar saknat genitiv-s. |
| `component::unifiprotect::services::get_user_keyring_info::fields::device_id::description` | Vilken enhet som helst från den UniFi Protect-instans som du vill hämta nyckelringsinformation från. Detta är användbart för system med flera Protect-instanser. | Välj en enhet från den UniFi Protect-instans som du vill hämta nyckelringsinformation från. Det är användbart om du har flera Protect-instanser. | Any betyder valfri, inte vilken som helst; omformulerar instruktionen idiomatiskt. |
| `component::tplink::config::error::cannot_connect_camera` | Det går inte att komma åt kameraströmmen, verifiera att du har konfigurerat kamerakontot: {error} | Det går inte att komma åt kameraströmmen. Kontrollera att du har konfigurerat kamerakontot: {error} | Rättar kommatering mellan två huvudsatser; platshållaren bevaras. |
| `component::tplink::config::error::invalid_camera_auth` | Autentisering av kameraström misslyckades | Autentiseringen av kameraströmmen misslyckades | Rättar bestämd form. |
| `component::unifiprotect::services::get_user_keyring_info::description` | Hämtar en detaljerad lista över användare med NFC- och fingeravtrycksassociationer för automatiseringar. | Hämtar en detaljerad lista över användare och deras NFC- och fingeravtryckskopplingar för automatiseringar. | Naturligare formulering. |
| `component::weheat::entity::sensor::energy_output::name` | Total energiproduktion | Total energiavgivning | Här avses värmepumpens energiutbyte; energiproduktion är missvisande. |

## Osäkerhet och uppföljning

`chem_now` (ScreenLogic) är ett kompakt sensornamn vars exakta mätstorhet inte framgår av strängen; bevarades ordagrant och bör bedömas med enhetens sammanhang. Åtta historiska nycklar saknar aktuell källväg; se `review.json` och `audit.txt`. Olösta referensmål: 0.

Kanonisk HA-TMX validerad med 63 440 enheter. SHA-256: `bed210888f0cb00bd69d6f3b88fdb7b52ef072279559ddab204375fa7b74ed3c`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 918**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
