# Home Assistant Core – granskning 0259-position-31598-31717

Datum 2026-12-01. Lokalise-råindex 31 598–31 717 (inte kvar-räkning).

## Omfattning och tidigare arbete

- Alla 120 poster jämfördes mot aktuell Core-källa, live-Lokalise och historiska rapporter. Samtliga hade tidigare radgranskats. Engelska källor oförändrade. 41 svenska måltexter hade ändrats sedan föregående snapshots och kontrollerades på nytt.
- 110 aktiva direkta strängar, 2 referenser och 8 äldre källvägar utan aktuell Core-nod. Samtliga 8 saknade poster finns i tidigare dokumentation och uteslöts ur verifierad TM.
- Tre fel i intensivlägesvalen för Home Connect-köksfläktar rättades, sparades i Lokalise och verifierades via API GET-readback. 0 tomma mål, 0 pluralposter och 0 platshållarmismatchar.
- Alla 2 referenser matchade sina 2 live-ägare.
- `svlang natural`: samtliga 7 stickprov 10/10. Hunspell flaggade inga av de nya målen.
- TMX XML-validerad och utan duplicerade translation-ID:n: 64256 poster, SHA-256 `1c2628a00ce07046e3ab8e9e9a698adcac62d66a2b8fbef881b12599c0faf59c`; 112 aktuella poster i manifestet.

## Ändringar sparade i Lokalise

| Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---|---|---|---|
| `component::home_connect::selector::intensive_level::options::cooking_hood_enum_type_intensive_stage_intensive_stage1` | Intensiv fas 1 | Intensivläge 1 | Värdet är ett val av intensivläge för köksfläkten; ”fas” är en missvisande direktöversättning av stage i denna UI-kontext. |
| `component::home_connect::selector::intensive_level::options::cooking_hood_enum_type_intensive_stage_intensive_stage2` | Intensiv fas 2 | Intensivläge 2 | Värdet är ett val av intensivläge för köksfläkten; ”fas” är en missvisande direktöversättning av stage i denna UI-kontext. |
| `component::home_connect::selector::intensive_level::options::cooking_hood_enum_type_intensive_stage_intensive_stage_off` | Intensiv fas av | Intensivläge av | Värdet är ett val av intensivläge för köksfläkten; ”fas” är en missvisande direktöversättning av stage i denna UI-kontext. |

## 41 måltexter som ändrats sedan snapshots

| Fullständig nyckel | Tidigare text | Aktuell granskad text | Beslut/motivering |
|---|---|---|---|
| `component::media_player::services::browse_media::fields::media_content_type::description` | Typen av innehåll att bläddra bland, t.ex. bild, musik, tv-program, video, avsnitt, kanal eller spellista. | Typ av innehåll du vill bläddra bland, till exempel bild, musik, tv-program, video, avsnitt, kanal eller spellista. | Terminologi och idiomatiskt språk i medietjänstens beskrivning kontrollerades. |
| `component::media_player::services::browse_media::name` | Bläddra bland media | Bläddra bland medier | Terminologi och idiomatiskt språk i medietjänstens beskrivning kontrollerades. |
| `component::ohme::entity::sensor::status::state::finished` | Färdigladdad | Laddningen klar | Laddningsstatus uttrycks idiomatiskt och bevarar betydelsen att laddningen är klar. |
| `component::onedrive::entity::sensor::drive_state::name` | Drive status | Lagringstillstånd | Drive avser OneDrive-lagringsutrymmet, inte en fysisk enhet; formuleringen speglar sammanhanget. |
| `component::onedrive::exceptions::update_failed::message` | Det gick inte att uppdatera tillstånd för Drive | Det gick inte att uppdatera lagringstillståndet | Drive avser OneDrive-lagringsutrymmet, inte en fysisk enhet; formuleringen speglar sammanhanget. |
| `component::home_connect::exceptions::required_program_or_one_option_at_least::message` | Ett program eller åtminstone ett av de möjliga alternativen för ett program ska anges | Ange ett program eller minst ett av programmets möjliga alternativ. | Formuleringen kontrollerades mot aktuell Home Connect-program-/apparatkontext; ändringen behålls. |
| `component::home_connect::issues::deprecated_set_program_and_option_actions::fix_flow::step::confirm::description` | Åtgärderna `start_program`, `select_program`, `set_option_active` och `set_option_selected` är föråldrade och kommer att tas bort i versionen {remove_release}. Använd åtgärden `{new_action_key}` istället. För den utförda åtgärden:<br>{deprecated_action_yaml}<br>kan du göra följande omvandling med hjälp av de erkända alternativen:<br> {new_action_yaml}<br>Om alternativet inte finns med i de erkända alternativen, skicka in en fråga eller en begäran om att lägga till alternativet på {repo_link}. | Åtgärderna `start_program`, `select_program`, `set_option_active` och `set_option_selected` är föråldrade och tas bort i version {remove_release}. Använd i stället åtgärden `{new_action_key}`. Den körda åtgärden är:<br>{deprecated_action_yaml}<br>Du kan omvandla den så här med hjälp av de alternativ som stöds:<br>  {new_action_yaml}<br>Om alternativet inte stöds kan du skapa ett ärende eller skicka in en pull request för att be om att alternativet läggs till: {repo_link}. | Formuleringen kontrollerades mot aktuell Home Connect-program-/apparatkontext; ändringen behålls. |
| `component::home_connect::selector::cleaning_mode::options::consumer_products_cleaning_robot_enum_type_cleaning_modes_power` | Kraft | Kraftfull | Formuleringen kontrollerades mot aktuell Home Connect-program-/apparatkontext; ändringen behålls. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_88_c` | 88 ºC | 88 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_90_c` | 90 ºC | 90 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_92_c` | 92 ºC | 92 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_94_c` | 94 ºC | 94 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_95_c` | 95 ºC | 95 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::coffee_temperature::options::consumer_products_coffee_maker_enum_type_coffee_temperature_96_c` | 96 ºC | 96 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_122_f` | 122 ºF | 122 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_131_f` | 131 ºF | 131 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_140_f` | 140 ºF | 140 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_149_f` | 149 ºF | 149 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_158_f` | 158 ºF | 158 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_167_f` | 167 ºF | 167 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_176_f` | 176 ºF | 176 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_185_f` | 185 ºF | 185 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_194_f` | 194 ºF | 194 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_203_f` | 203 ºF | 203 °F | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_50_c` | 50 ºC | 50 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_55_c` | 55 ºC | 55 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_60_c` | 60 ºC | 60 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_65_c` | 65 ºC | 65 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_70_c` | 70 ºC | 70 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_75_c` | 75 ºC | 75 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_80_c` | 80 ºC | 80 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_85_c` | 85 ºC | 85 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_90_c` | 90 ºC | 90 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_95_c` | 95 ºC | 95 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::hot_water_temperature::options::consumer_products_coffee_maker_enum_type_hot_water_temperature_97_c` | 97 ºC | 97 °C | Enhetsskrivningen korrigerades till tal, mellanslag och gradtecken enligt svensk typografi. |
| `component::home_connect::selector::programs::options::consumer_products_cleaning_robot_program_cleaning_clean_map` | Städa karta | Rengör kartan | Formuleringen kontrollerades mot aktuell Home Connect-program-/apparatkontext; ändringen behålls. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_beverage_hot_water` | Hetvatten | Varmt vatten | Kaffe-/dryckesnamnet kontrollerades; aktuell skrivning är idiomatisk eller etablerad produktbenämning. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_beverage_x_l_coffee` | XL Kaffe | XL-kaffe | Kaffe-/dryckesnamnet kontrollerades; aktuell skrivning är idiomatisk eller etablerad produktbenämning. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_black_eye` | Black eye | Black Eye | Kaffe-/dryckesnamnet kontrollerades; aktuell skrivning är idiomatisk eller etablerad produktbenämning. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_cafe_con_leche` | Café con Leche | Café con leche | Kaffe-/dryckesnamnet kontrollerades; aktuell skrivning är idiomatisk eller etablerad produktbenämning. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_cafe_cortado` | Café Cortado | Café cortado | Kaffe-/dryckesnamnet kontrollerades; aktuell skrivning är idiomatisk eller etablerad produktbenämning. |

## Äldre nycklar utan aktuell källnod

- `component::home_connect::issues::deprecated_set_program_and_option_actions::fix_flow::step::confirm::description` — ``start_program`, `select_program`, `set_option_active`, and `set_option_selected` actions are deprecated and will be removed in the {remove_release} release, please use the `{new_action_key}` action instead. For the executed action:
{deprecated_action_yaml}
you can do the following transformation using the recognized options:
  {new_action_yaml}
If the option is not in the recognized options, please submit an issue or a pull request requesting the addition of the option at {repo_link}.` → `Åtgärderna `start_program`, `select_program`, `set_option_active` och `set_option_selected` är föråldrade och tas bort i version {remove_release}. Använd i stället åtgärden `{new_action_key}`. Den körda åtgärden är:
{deprecated_action_yaml}
Du kan omvandla den så här med hjälp av de alternativ som stöds:
  {new_action_yaml}
Om alternativet inte stöds kan du skapa ett ärende eller skicka in en pull request för att be om att alternativet läggs till: {repo_link}.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::issues::deprecated_set_program_and_option_actions::fix_flow::step::confirm::title` — `The executed action is deprecated` → `Den utförda åtgärden är utfasad`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::issues::deprecated_set_program_and_option_actions::title` — `The executed action is deprecated` → `Den utförda åtgärden är utfasad`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::selector::available_maps::options::consumer_products_cleaning_robot_enum_type_available_maps_map1` — `Map 1` → `Karta 1`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::selector::available_maps::options::consumer_products_cleaning_robot_enum_type_available_maps_map2` — `Map 2` → `Karta 2`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::selector::available_maps::options::consumer_products_cleaning_robot_enum_type_available_maps_map3` — `Map 3` → `Karta 3`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::selector::intensive_level::options::cooking_hood_enum_type_intensive_stage_intensive_stage1` — `Intensive stage 1` → `Intensiv fas 1`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::selector::intensive_level::options::cooking_hood_enum_type_intensive_stage_intensive_stage2` — `Intensive stage 2` → `Intensiv fas 2`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.

## Osäker uppföljning

- `component::home_connect::selector::programs::options::consumer_products_cleaning_robot_program_cleaning_clean_map`: ”Rengör kartan” kan avse rengöring med en vald karta snarare än att rengöra själva kartan. Källan ger inte mer förklaring; nuvarande måltext behålls tills apparaten bekräftar betydelsen.

## Radspårning

Fullständiga nycklar, livevärden, historikmatchning, referensägare och readbacks finns i snapshot, precheck, review-JSON och TMX-manifest bredvid rapporten.
