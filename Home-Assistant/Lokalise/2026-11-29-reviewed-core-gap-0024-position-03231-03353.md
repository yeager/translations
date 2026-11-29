# Home Assistant Core – dokumentationslucka 24

Radgranskad 2026-11-29 mot Core-revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Urvalet omfattar 120 poster i indexpositionerna 3231–3353. 115 har aktuell källväg: 50 direkta källmatchningar och 65 referensnycklar. Fem historiska poster saknar aktuell källväg; alla fanns redan i äldre källhistorikrapporter.

**8 textkorrigeringar** sparades och lästes tillbaka från Lokalise. 107 aktuella mål verifierades och behölls. Referensägare: 65/65 matchar live; platshållare 120/120; pluralnycklar 0.

## Rad-för-rad-granskning

| Position | Fullständig nyckel | Engelska | Svenska före | Svenska efter | Kommentar / status |
|---:|---|---|---|---|---|
| 3231 | `component::waze_travel_time::config::step::user::data::destination` | Destination | Destination | Slutpunkt | Harmoniserar destinationsetiketten med den befintliga översättningen Origin → Startpunkt. Sparad och API-återläst. |
| 3232 | `component::waze_travel_time::config::step::user::data::origin` | Origin | Startpunkt | Startpunkt | Radgranskad; befintlig översättning behålls.  |
| 3233 | `component::waze_travel_time::config::step::user::data::region` | Region | Region | Region | Radgranskad; befintlig översättning behålls.  |
| 3234 | `component::waze_travel_time::config::step::user::description` | For Origin and Destination, enter the address or the GPS coordinates of the location (GPS coordinates has to be separated by a comma). You can also enter an entity ID which provides this information in its state, an entity ID with latitude and longitude attributes, or zone friendly name. | För startpunkt och destination anger du adressen eller GPS-koordinaterna för platsen (GPS-koordinaterna måste avgränsas med kommatecken). Du kan också ange ett entitets-ID som tillhandahåller den här informationen i sitt tillstånd, ett entitets-ID med attribut för latitud och longitud eller en zons visningsnamn. | För startpunkt och destination anger du adressen eller platsens GPS-koordinater (koordinaterna måste skiljas åt med ett kommatecken). Du kan också ange ett entitets-ID som innehåller uppgifterna i sitt tillstånd, ett entitets-ID med attribut för latitud och longitud eller en zons visningsnamn. | Gör koordinatkravet tydligt (ett kommatecken mellan latitud och longitud) och förenklar den tunga formuleringen. Sparad och API-återläst. |
| 3235 | `component::waze_travel_time::options::step::init::data::avoid_ferries` | Avoid ferries? | Undvik färjor? | Undvik färjor? | Radgranskad; befintlig översättning behålls.  |
| 3236 | `component::waze_travel_time::options::step::init::data::avoid_subscription_roads` | Avoid roads needing a vignette / subscription? | Undvik vägar som kräver vinjett eller prenumeration? | Undvik vägar som kräver vägmärke eller abonnemang? | Vinjett är en falsk vän här; vägmärke beskriver vägavgiftsmärket som krävs i vissa länder. Sparad och API-återläst. |
| 3237 | `component::waze_travel_time::options::step::init::data::avoid_toll_roads` | Avoid toll roads? | Undvik avgiftsbelagda vägar? | Undvik avgiftsbelagda vägar? | Radgranskad; befintlig översättning behålls.  |
| 3238 | `component::waze_travel_time::options::step::init::data::excl_filter` | Exact street name which must NOT be part of the selected route | Exakt gatunamn som INTE får vara en del av den valda rutten | Exakt gatunamn som INTE får vara en del av den valda rutten | Radgranskad; befintlig översättning behålls.  |
| 3239 | `component::waze_travel_time::options::step::init::data::incl_filter` | Exact street name which must be part of the selected route | Exakt gatunamn som måste vara en del av den valda rutten | Exakt gatunamn som måste vara en del av den valda rutten | Radgranskad; befintlig översättning behålls.  |
| 3240 | `component::waze_travel_time::options::step::init::data::realtime` | Realtime travel time? | Restid i realtid? | Restid i realtid? | Radgranskad; befintlig översättning behålls.  |
| 3241 | `component::waze_travel_time::options::step::init::data::units` | Units | Enheter | Enheter | Radgranskad; befintlig översättning behålls.  |
| 3242 | `component::waze_travel_time::options::step::init::data::vehicle_type` | Vehicle type | Fordonstyp | Fordonstyp | Radgranskad; befintlig översättning behålls.  |
| 3243 | `component::waze_travel_time::options::step::init::description` | Some options will allow you to force the integration to use a particular route or avoid a particular route in its time travel calculation. | Med vissa alternativ kan du tvinga integrationen att använda eller undvika en viss rutt i sin restidsberäkning. | Med vissa alternativ kan du tvinga integrationen att välja eller undvika en viss rutt när restiden beräknas. | Rättar engelskans felskrivna time travel och undviker det mindre naturliga 'i sin beräkning'. Sparad och API-återläst. |
| 3244 | `component::waze_travel_time::title` | Waze Travel Time | Waze restid | Restid med Waze | Naturligare svensk ordföljd för integrationstiteln. Sparad och API-återläst. |
| 3245 | `component::nuki::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Referensägare liveverifierad.  |
| 3246 | `component::nuki::config::step::reauth_confirm::data::token` | Access token | Åtkomsttoken | Åtkomsttoken | Referensägare liveverifierad.  |
| 3247 | `component::nuki::config::step::reauth_confirm::description` | The Nuki integration needs to re-authenticate with your bridge. | Nuki-integrationen behöver autentisera sig på nytt med din brygga. | Nuki-integrationen behöver autentisera sig på nytt med din brygga. | Radgranskad; befintlig översättning behålls.  |
| 3248 | `component::nuki::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 3249 | `component::kostal_plenticore::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3250 | `component::kostal_plenticore::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3251 | `component::kostal_plenticore::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3252 | `component::kostal_plenticore::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3253 | `component::kostal_plenticore::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 3254 | `component::kostal_plenticore::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3255 | `component::met::config::abort::no_home` | No home coordinates are set in the Home Assistant configuration | Inga hemkoordinater är inställda i Home Assistant-konfigurationen | Inga hemkoordinater är inställda i Home Assistant-konfigurationen | Radgranskad; befintlig översättning behålls.  |
| 3256 | `component::ezviz::config::abort::already_configured_account` | Account is already configured | Kontot är redan konfigurerat | Kontot är redan konfigurerat | Referensägare liveverifierad.  |
| 3257 | `component::ezviz::config::abort::ezviz_cloud_account_missing` | EZVIZ cloud account missing. Please reconfigure EZVIZ cloud account | EZVIZ-molnkonto saknas. Konfigurera om ditt EZVIZ-molnkonto. | EZVIZ-molnkonto saknas. Konfigurera om ditt EZVIZ-molnkonto. | Radgranskad; befintlig översättning behålls.  |
| 3258 | `component::ezviz::config::abort::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3259 | `component::ezviz::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3260 | `component::ezviz::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3261 | `component::ezviz::config::error::invalid_host` | Invalid hostname or IP address | Värdadressen är ogiltig. | Värdadressen är ogiltig. | Referensägare liveverifierad.  |
| 3262 | `component::ezviz::config::flow_title` | {serial} | {serial} | {serial} | Radgranskad; befintlig översättning behålls.  |
| 3263 | `component::ezviz::config::step::confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3264 | `component::ezviz::config::step::confirm::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3265 | `component::ezviz::config::step::confirm::description` | Enter RTSP credentials for EZVIZ camera {serial} with IP {ip_address} | Ange RTSP-uppgifter för EZVIZ-kamera {serial} med IP-adress {ip_address} | Ange RTSP-uppgifter för EZVIZ-kamera {serial} med IP-adress {ip_address} | Radgranskad; befintlig översättning behålls.  |
| 3266 | `component::ezviz::config::step::confirm::title` | Discovered EZVIZ Camera | Upptäckte EZVIZ-kamera | EZVIZ-kamera hittades | Upptäckte är en onaturlig imperfektform för ett upptäcktsresultat i UI:t. Sparad och API-återläst. |
| 3267 | `component::ezviz::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3268 | `component::ezviz::config::step::user::data::url` | URL | URL | URL | Referensägare liveverifierad.  |
| 3269 | `component::ezviz::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3270 | `component::ezviz::config::step::user::title` | Connect to EZVIZ Cloud | Anslut till EZVIZ-molnet | Anslut till EZVIZ-molnet | Radgranskad; befintlig översättning behålls.  |
| 3271 | `component::ezviz::config::step::user_custom_url::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3272 | `component::ezviz::config::step::user_custom_url::data::url` | URL | URL | URL | Referensägare liveverifierad.  |
| 3273 | `component::ezviz::config::step::user_custom_url::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3274 | `component::ezviz::config::step::user_custom_url::description` | Manually specify your region URL | Ange URL:en för din region manuellt | Ange URL:en för din region manuellt | Radgranskad; befintlig översättning behålls.  |
| 3275 | `component::ezviz::config::step::user_custom_url::title` | Connect to custom EZVIZ URL | Anslut till en anpassad EZVIZ-URL | Anslut till en anpassad EZVIZ-URL | Radgranskad; befintlig översättning behålls.  |
| 3276 | `component::ezviz::options::step::init::data::ffmpeg_arguments` | Arguments passed to FFmpeg for cameras | Argument som skickas till FFmpeg för kameror | Argument som skickas till FFmpeg för kameror | Radgranskad; befintlig översättning behålls.  |
| 3277 | `component::ezviz::options::step::init::data::timeout` | Request timeout (seconds) | Tidsgräns för begäran (sekunder) | Tidsgräns för begäran (sekunder) | Radgranskad; befintlig översättning behålls.  |
| 3278 | `component::ialarm::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3279 | `component::ialarm::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3280 | `component::ialarm::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3281 | `component::ialarm::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 3282 | `component::ialarm::config::step::user::data::port` | Port | Port | Port | Referensägare liveverifierad.  |
| 3283 | `component::sma::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3284 | `component::sma::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 3285 | `component::sma::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3286 | `component::sma::config::error::cannot_retrieve_device_info` | Successfully connected, but unable to retrieve the device information | Anslutningen lyckades, men det går inte att hämta enhetsinformationen. | Anslutningen lyckades, men det går inte att hämta enhetsinformationen. | Radgranskad; befintlig översättning behålls.  |
| 3287 | `component::sma::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3288 | `component::sma::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3289 | `component::sma::config::step::user::data::group` | Group | Grupp | Grupp | Radgranskad; befintlig översättning behålls.  |
| 3290 | `component::sma::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 3291 | `component::sma::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3292 | `component::sma::config::step::user::data::ssl` | Uses an SSL certificate | Använder ett SSL-certifikat | Använder ett SSL-certifikat | Referensägare liveverifierad.  |
| 3293 | `component::sma::config::step::user::data::verify_ssl` | Verify SSL certificate | Verifiera SSL-certifikat | Verifiera SSL-certifikat | Referensägare liveverifierad.  |
| 3294 | `component::sma::config::step::user::description` | Enter your SMA device information. | Ange information om din SMA-enhet. | Ange information om din SMA-enhet. | Radgranskad; befintlig översättning behålls.  |
| 3295 | `component::sma::config::step::user::title` | Set up SMA Solar | Konfigurera SMA Solar | Konfigurera SMA Solar | Radgranskad; befintlig översättning behålls.  |
| 3296 | `component::enphase_envoy::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Referensägare liveverifierad.  |
| 3297 | `component::adguard::config::abort::already_configured` | Service is already configured | Tjänsten är redan konfigurerad | Tjänsten är redan konfigurerad | Referensägare liveverifierad.  |
| 3299 | `component::lyric::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Referensägare liveverifierad.  |
| 3300 | `component::lyric::config::step::reauth_confirm::description` | The Lyric integration needs to re-authenticate your account. | Lyric-integrationen behöver autentisera ditt konto på nytt. | Lyric-integrationen behöver autentisera ditt konto på nytt. | Radgranskad; befintlig översättning behålls.  |
| 3301 | `component::lyric::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 3302 | `component::huawei_lte::options::step::init::data::track_wired_clients` | Track wired network clients | Spåra trådbundna nätverksklienter | Spåra trådbundna nätverksklienter | Radgranskad; befintlig översättning behålls.  |
| 3303 | `component::denonavr::options::step::init::data::update_audyssey` | Update Audyssey settings | Uppdatera Audyssey-inställningarna | Uppdatera Audyssey-inställningarna | Radgranskad; befintlig översättning behålls.  |
| 3304 | `component::picnic::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3305 | `component::picnic::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3306 | `component::picnic::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3307 | `component::picnic::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3308 | `component::picnic::config::step::user::data::country_code` | Country code | Landskod | Landskod | Radgranskad; befintlig översättning behålls.  |
| 3309 | `component::picnic::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3310 | `component::picnic::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3312 | `component::smarttub::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 3313 | `component::devolo_home_control::config::step::zeroconf_confirm::data::mydevolo_url` | mydevolo URL | mydevolo-URL | mydevolo-URL | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 3314 | `component::devolo_home_control::config::step::zeroconf_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3315 | `component::devolo_home_control::config::step::zeroconf_confirm::data::username` | Email / devolo ID | E-postadress/Devolo-ID | E-postadress/Devolo-ID | Referensägare liveverifierad.  |
| 3316 | `component::motioneye::config::abort::already_configured` | Service is already configured | Tjänsten är redan konfigurerad | Tjänsten är redan konfigurerad | Referensägare liveverifierad.  |
| 3317 | `component::motioneye::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 3318 | `component::motioneye::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3319 | `component::motioneye::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3320 | `component::motioneye::config::error::invalid_url` | Invalid URL | Ogiltig URL | Ogiltig URL | Radgranskad; befintlig översättning behålls.  |
| 3321 | `component::motioneye::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3322 | `component::motioneye::config::step::user::data::admin_password` | Admin password | Administratörslösenord | Administratörslösenord | Radgranskad; befintlig översättning behålls.  |
| 3323 | `component::motioneye::config::step::user::data::admin_username` | Admin username | Administratörsanvändarnamn | Administratörsanvändarnamn | Radgranskad; befintlig översättning behålls.  |
| 3324 | `component::motioneye::config::step::user::data::surveillance_password` | Surveillance password | Lösenord för övervakning | Lösenord för övervakning | Radgranskad; befintlig översättning behålls.  |
| 3325 | `component::motioneye::config::step::user::data::surveillance_username` | Surveillance username | Användarnamn för övervakning | Användarnamn för övervakning | Radgranskad; befintlig översättning behålls.  |
| 3326 | `component::motioneye::config::step::user::data::url` | URL | URL | URL | Referensägare liveverifierad.  |
| 3327 | `component::fritz::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3329 | `component::fritz::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 3330 | `component::fritz::config::error::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 3331 | `component::fritz::config::error::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Referensägare liveverifierad.  |
| 3332 | `component::fritz::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 3333 | `component::fritz::config::flow_title` | {name} | {name} | {name} | Radgranskad; befintlig översättning behålls.  |
| 3334 | `component::fritz::config::step::confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3335 | `component::fritz::config::step::confirm::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3336 | `component::fritz::config::step::confirm::description` | Discovered FRITZ!Box: {name}<br><br>Set up FRITZ!Box Tools to control your {name} | Upptäckte FRITZ!Box: {name}<br><br>Konfigurera FRITZ!Box Tools för att styra {name}. | FRITZ!Box hittades: {name}<br><br>Konfigurera FRITZ!Box Tools för att styra {name}. | Byter den felaktiga svenska formen 'Upptäckte' mot en naturlig statusform; bibehåller radbrytning och platshållare. Sparad och API-återläst. |
| 3337 | `component::fritz::config::step::confirm::title` | Set up FRITZ!Box Tools | Konfigurera FRITZ!Box Tools | Konfigurera FRITZ!Box Tools | Radgranskad; befintlig översättning behålls.  |
| 3338 | `component::fritz::config::step::reauth_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 3339 | `component::fritz::config::step::reauth_confirm::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 3340 | `component::fritz::config::step::reauth_confirm::description` | Update FRITZ!Box Tools credentials for: {host}.<br><br>FRITZ!Box Tools is unable to log in to your FRITZ!Box. To find out which user and permissions to use, see the [Credentials]({credential_docs_url}) section of the integration documentation. | Uppdatera inloggningsuppgifterna för FRITZ!Box Tools för: {host}.<br><br>FRITZ!Box Tools kan inte logga in på din FRITZ!Box. För att ta reda på vilken användare och vilka behörigheter som ska användas, se avsnittet [Inloggningsuppgifter]({credential_docs_url}) i integrationsdokumentationen. | Uppdatera inloggningsuppgifterna för FRITZ!Box Tools för: {host}.<br><br>FRITZ!Box Tools kan inte logga in på din FRITZ!Box. För att ta reda på vilken användare och vilka behörigheter som ska användas, se avsnittet [Inloggningsuppgifter]({credential_docs_url}) i integrationsdokumentationen. | Radgranskad; befintlig översättning behålls.  |
| 3341 | `component::fritz::config::step::reauth_confirm::title` | FRITZ!Box Tools - Update credentials | FRITZ!Box Tools – uppdatera autentiseringsuppgifter | FRITZ!Box Tools – uppdatera autentiseringsuppgifter | Radgranskad; befintlig översättning behålls.  |
| 3342 | `component::mutesync::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 3343 | `component::mutesync::config::error::invalid_auth` | Enable authentication in mütesync Preferences > Authentication | Aktivera autentisering i mütesync-inställningar > Autentisering | Aktivera autentisering i mütesync under Inställningar > Autentisering. | Speglar den engelska menyvägen tydligt och gör mütesync-namnet grammatiskt avgränsat. Sparad och API-återläst. |
| 3344 | `component::mutesync::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 3345 | `component::mutesync::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 3346 | `component::waze_travel_time::config::step::user::data::name` | Name | Namn | Namn | Referensägare liveverifierad.  |
| 3347 | `component::omnilogic::options::step::init::data::ph_offset` | pH offset (positive or negative) | pH-förskjutning (positiv eller negativ) | pH-förskjutning (positiv eller negativ) | Radgranskad; befintlig översättning behålls.  |
| 3348 | `component::google_travel_time::config::step::user::data::name` | Name | Namn | Namn | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 3349 | `component::zha::config_panel::zha_alarm_options::alarm_arm_requires_code` | Code required for arming actions | Kod krävs för att aktivera larmet | Kod krävs för att aktivera larmet | Radgranskad; befintlig översättning behålls.  |
| 3350 | `component::zha::config_panel::zha_alarm_options::alarm_failed_tries` | The number of consecutive failed code entries to trigger an alarm | Antalet misslyckade kodinmatningar i följd för att utlösa ett larm. | Antalet misslyckade kodinmatningar i följd för att utlösa ett larm. | Radgranskad; befintlig översättning behålls.  |
| 3351 | `component::zha::config_panel::zha_alarm_options::alarm_master_code` | Master code for the alarm control panel(s) | Huvudkod för larmkontrollpanelerna. | Huvudkod för larmkontrollpanelerna. | Radgranskad; befintlig översättning behålls.  |
| 3352 | `component::zha::config_panel::zha_alarm_options::title` | Alarm control panel options | Larmkontrollpanelens alternativ | Larmkontrollpanelens alternativ | Radgranskad; befintlig översättning behålls.  |
| 3353 | `component::zha::config_panel::zha_options::default_light_transition` | Default light transition time (seconds) | Standardövergångstid för belysning (sekunder) | Standardövergångstid för belysning (sekunder) | Radgranskad; befintlig översättning behålls.  |

## Osäkerheter och verktyg

- Fem historiska nycklar utan aktuell källväg är redan rapporterade i äldre historik och lämnas för källvägsuppföljning.
- Waze `vignette` återges som vägmärke i betydelsen vägavgiftsmärke. Lokalise-rättelsen ändrar inte literalens URL:er eller format.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell-SV flaggar endast namn/platshållare och tekniska produkttermer i dessa förslag.
