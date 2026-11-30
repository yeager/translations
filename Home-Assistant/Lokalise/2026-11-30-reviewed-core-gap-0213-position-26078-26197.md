# Home Assistant Core, batch 213

Granskad omfattning: Lokalise-position 26 078–26 197 (120 nycklar), av totalt 77 854. Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Alla 120 nycklar fick ett granskningsbeslut. 36 översättningar sparades i Lokalise och API-lästes tillbaka. Granskningsflaggorna ändrades inte.

## Kontrollomfattning

- 88 poster matchar aktuell källtext; 84 var tidigare orapporterade.
- Alla 21 referenskanter matchar live på engelska och svenska, över 15 ägare.
- 11 historiska källvägar saknas i aktuell Core. Tio har exakt aktuell källtext och verifierade live-motsvarigheter. En WeHeat-nyckel (`no_devices_found`) saknar exakt aktuell motsvarighet och kräver uppföljning.
- Platshållarmismatchar: 0; tomma mål: 0; pluralnycklar: 0.
- `svlang` hittade inga skrivregelavvikelser eller anglicismer. Hunspell-fynden gällde giltiga fackord och varumärkesformer; de lades till med regressionstest. Hunspell-SV-testsviten: 22/22 godkända.
- Alla 36 rättelser stämmer med API-återläsningen. TMX-avstämningsmanifestet innehöll 65 poster, samtliga live-verifierade mot Lokalise. TMX formatvaliderad: 64 516 enheter. SHA-256: `e0a4ba5c28a5db67d1556767d3f3e4b6a1fb500b9aaaf133fd938772da804f9f`.

## Ändringar sparade i Lokalise

| Position | Fullständig nyckel | Befintlig svenska | Sparad svenska | Motivering |
|---:|---|---|---|---|
| 26086 | `component::lg_thinq::entity::binary_sensor::remote_control_enabled_for_location::name` | {location} fjärrstart | Fjärrstart för {location} | Förtydligar att fjärrstarten hör till den angivna platsen. |
| 26087 | `component::smlight::entity::button::core_restart::name` | Omstart av core | Starta om Core | Gör knappåtgärden tydlig och återger Core med korrekt kapitalisering. |
| 26088 | `component::smlight::entity::button::zigbee_flash_mode::name` | Zigbee flash-läge | Zigbee-flashläge | Rättar svensk sammansättning med ett protokollnamn. |
| 26089 | `component::smlight::entity::button::zigbee_restart::name` | Zigbee omstart | Starta om Zigbee | Gör knappåtgärden tydlig och rättar ordföljden. |
| 26090 | `component::sonos::exceptions::invalid_content_type::message` | Sonos stöder inte medieinnehållstyp: {media_type} | Sonos stöder inte medieinnehållstypen {media_type}. | Lägger till bestämd form och avslutande punkt. |
| 26091 | `component::sonos::exceptions::invalid_media::message` | Kunde inte hitta media i biblioteket: {media_id} | Det gick inte att hitta mediet {media_id} i biblioteket. | Gör mediaobjektet och felmeddelandet idiomatiska. |
| 26095 | `component::vicare::entity::number::dhw_hysteresis_switch_off::name` | Varmvatten hysteres avstängning | Varmvattenhysteres för frånslag | Rättar sammansättningen och återger frånslagsgränsen. |
| 26096 | `component::vicare::entity::number::dhw_hysteresis_switch_on::name` | Varmvatten hysteres påslagning | Varmvattenhysteres för tillslag | Rättar sammansättningen och återger tillslagsgränsen. |
| 26097 | `component::seventeentrack::services::archive_package::description` | Arkiverar ett paket med 17track API. | Arkiverar ett paket med 17TRACK-API:t. | Sätter ut bindestreck i sammansättningen med API och följer integrationens varumärkesskrivning 17TRACK. |
| 26108 | `component::smlight::config::step::reauth_confirm::description` | Ange rätt användarnamn och lösenord | Ange rätt användarnamn och lösenord. | Lägger till avslutande punkt. |
| 26110 | `component::squeezebox::entity::binary_sensor::needsrestart::name` | Behöver startas om | Omstart krävs | Använder en kort statusetikett. |
| 26111 | `component::squeezebox::entity::binary_sensor::rescan::name` | Genomsök biblioteket igen | Ny genomsökning av biblioteket | Gör en åtgärdsform till en statusetikett. |
| 26121 | `component::sensoterra::config::step::user::description` | Ange autentiseringsuppgifter för att få en token | Ange inloggningsuppgifterna för att hämta en åtkomsttoken. | Förtydligar att token är en åtkomsttoken. |
| 26122 | `component::sensoterra::entity::sensor::si_at_cm::name` | SI @ {depth} cm | SI vid {depth} cm | Ersätter det engelska @ med svensk preposition. |
| 26123 | `component::sensoterra::entity::sensor::soil_moisture_at_cm::name` | Jordfuktighet @ {depth} cm | Jordfuktighet vid {depth} cm | Ersätter det engelska @ med svensk preposition. |
| 26155 | `component::weheat::entity::sensor::power_output::name` | Utgångseffekt | Avgiven effekt | Återger avgiven värmeeffekt idiomatiskt. |
| 26159 | `component::xiaomi_miio::entity::binary_sensor::is_water_box_attached::name` | Moppen monterad | Mopp monterad | Kort statusetikett utan obehövlig bestämd form. |
| 26162 | `component::xiaomi_miio::entity::binary_sensor::no_water::name` | Vattentank tom | Vattentanken är tom | Gör binär status till en tydlig fras. |
| 26163 | `component::xiaomi_miio::entity::binary_sensor::powersupply_attached::name` | Strömförsörjning | Strömförsörjning ansluten | Anger vad den binära sensorn visar. |
| 26165 | `component::xiaomi_miio::entity::binary_sensor::water_tank_detached::name` | Vattentank | Vattentank ansluten | Anger anslutningsstatusen som sensorn mäter. |
| 26166 | `component::xiaomi_miio::entity::button::reset_dust_filter::name` | Nollställ dammfilter | Nollställ dammfiltrets livslängd | Knappen nollställer förbrukningsräknaren, inte filtret. |
| 26167 | `component::xiaomi_miio::entity::button::reset_upper_filter::name` | Nollställ övre filter | Nollställ det övre filtrets livslängd | Knappen nollställer förbrukningsräknaren, inte filtret. |
| 26168 | `component::xiaomi_miio::entity::button::reset_vacuum_filter::name` | Nollställ filter | Nollställ filtrets livslängd | Knappen nollställer förbrukningsräknaren, inte filtret. |
| 26169 | `component::xiaomi_miio::entity::button::reset_vacuum_main_brush::name` | Nollställ huvudborste | Nollställ huvudborstens livslängd | Knappen nollställer förbrukningsräknaren, inte borsten. |
| 26170 | `component::xiaomi_miio::entity::button::reset_vacuum_sensor_dirty::name` | Återställ sensor smutsig | Nollställ sensorns rengöringstimer | Återger att tiden till sensorrengöring nollställs. |
| 26171 | `component::xiaomi_miio::entity::button::reset_vacuum_side_brush::name` | Nollställ sidoborste | Nollställ sidoborstens livslängd | Knappen nollställer förbrukningsräknaren, inte borsten. |
| 26173 | `component::xiaomi_miio::entity::number::delay_off_countdown::name` | Nedräkning för fördröjd avstängning | Nedräkning till fördröjd avstängning | Gör det tydligt vad nedräkningen leder fram till. |
| 26176 | `component::xiaomi_miio::entity::number::favorite_rpm::name` | Favoritmotorhastighet | Motorvarvtal för favoritläget | Rättar en svårtolkad sammansättning. |
| 26181 | `component::xiaomi_miio::entity::sensor::actual_speed::name` | Faktisk hastighet | Aktuell hastighet | Återger aktuell, uppmätt hastighet. |
| 26184 | `component::xiaomi_miio::entity::sensor::area::name` | Senast rengjort område | Yta som rengjordes senast | Gör klart att det gäller den senaste städningen. |
| 26185 | `component::xiaomi_miio::entity::sensor::clean_area::name` | Nuvarande rengjort område | Yta som rengörs nu | Rättar grammatiken och anger pågående städning. |
| 26186 | `component::xiaomi_miio::entity::sensor::clean_time::name` | Aktuell städtid | Varaktighet för pågående städning | Skiljer pågående städning från senaste städning. |
| 26189 | `component::xiaomi_miio::entity::sensor::dnd_end::name` | Slut för Stör ej | Sluttid för Stör ej | Anger att sensorn visar sluttiden. |
| 26190 | `component::xiaomi_miio::entity::sensor::dnd_start::name` | Start för Stör ej | Starttid för Stör ej | Anger att sensorn visar starttiden. |
| 26191 | `component::xiaomi_miio::entity::sensor::duration::name` | Senaste städtid | Varaktighet för senaste städningen | Skiljer varaktighet från klockslag. |
| 26194 | `component::xiaomi_miio::entity::sensor::dust_filter_life_remaining_days::name` | Återstående dagar av dammfiltrets livslängd | Dagar kvar av dammfiltrets livslängd | Gör etiketten kortare och idiomatisk. |

## Uppföljning

- Position 26105, `component::smlight::config::abort::reauth_successful`: aktiv motsvarighet verifierad live via `common::config_flow::abort::reauth_successful`; historisk källväg saknas i aktuell Core.
- Position 26137, `component::weheat::config::abort::already_in_progress`: aktiv motsvarighet verifierad live via `common::config_flow::abort::already_in_progress`; historisk källväg saknas i aktuell Core.
- Position 26138, `component::weheat::config::abort::authorize_url_timeout`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_authorize_url_timeout`; historisk källväg saknas i aktuell Core.
- Position 26140, `component::weheat::config::abort::no_devices_found`: ingen exakt aktuell källtext eller verifierad motsvarighet hittades; texten ändrades inte.
- Position 26141, `component::weheat::config::abort::no_url_available`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_no_url_available`; historisk källväg saknas i aktuell Core.
- Position 26142, `component::weheat::config::abort::oauth_error`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_error`; historisk källväg saknas i aktuell Core.
- Position 26143, `component::weheat::config::abort::oauth_failed`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_failed`; historisk källväg saknas i aktuell Core.
- Position 26144, `component::weheat::config::abort::oauth_timeout`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_timeout`; historisk källväg saknas i aktuell Core.
- Position 26145, `component::weheat::config::abort::oauth_unauthorized`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_unauthorized`; historisk källväg saknas i aktuell Core.
- Position 26146, `component::weheat::config::abort::reauth_successful`: aktiv motsvarighet verifierad live via `common::config_flow::abort::reauth_successful`; historisk källväg saknas i aktuell Core.
- Position 26147, `component::weheat::config::abort::user_rejected_authorize`: aktiv motsvarighet verifierad live via `common::config_flow::abort::oauth2_user_rejected_authorize`; historisk källväg saknas i aktuell Core.

## TMX-avstämning

TMX-kopian i `yeager/translations` hade 64 467 enheter; swedish-tm:s kopia hade 60 539. De hade 70 enheter med olika svensk text. Samtliga 70 kontrollerades mot live-Lokalise: 62 stämde med translations-kopian och 8 med swedish-tm-kopian. TMX byggdes från den större translations-kopian, lades till med 21 verifierade aktuella Lokalise-nycklar som saknades där, korrigerades med de 8 live-texterna och uppdaterades med batch 213. 37 gamla swedish-tm-enheter hade samma källnyckel som redan fanns i translations-kopian; deras gamla TUID:er duplicerades inte. En manifestkontroll verifierade live nyckelidentitet och text för samtliga 65 tillagda eller uppdaterade segment.
