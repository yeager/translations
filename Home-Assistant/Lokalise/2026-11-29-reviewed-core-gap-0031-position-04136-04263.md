# Home Assistant Core – dokumentationslucka 31

Radgranskad 2026-11-29 mot Core-revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Urvalet omfattar 120 poster i indexpositionerna 4136–4263. 114 har aktuell källväg: 47 direkta källmatchningar och 67 referensnycklar. 6 historiska poster saknar aktuell källväg; alla fanns redan i äldre källhistorikrapporter.

**4 textkorrigeringar** sparades och lästes tillbaka från Lokalise. 110 aktuella mål verifierades och behölls. Referensägare: 67/67 matchar live; platshållare 120/120; pluralnycklar 0.

## Rad-för-rad-granskning

| Position | Fullständig nyckel | Engelska | Svenska före | Svenska efter | Kommentar / status |
|---:|---|---|---|---|---|
| 4136 | `component::venstar::config::step::user::data::pin` | PIN code | PIN-kod | PIN-kod | Referensägare liveverifierad.  |
| 4137 | `component::venstar::config::step::user::data::ssl` | Uses an SSL certificate | Använder ett SSL-certifikat | Använder ett SSL-certifikat | Referensägare liveverifierad.  |
| 4138 | `component::venstar::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4139 | `component::watttime::options::step::init::data::show_on_map` | Show monitored location on the map | Visa övervakad plats på kartan | Visa övervakad plats på kartan | Radgranskad; befintlig översättning behålls.  |
| 4140 | `component::watttime::options::step::init::title` | Configure WattTime | Konfigurera WattTime | Konfigurera WattTime | Radgranskad; befintlig översättning behålls.  |
| 4141 | `component::aurora_abb_powerone::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4142 | `component::aurora_abb_powerone::config::abort::no_serial_ports` | No com ports found. The integration needs a valid RS485 device to communicate. | Inga COM-portar hittades. Integrationen kräver en giltig RS485-enhet för att kommunicera. | Inga COM-portar hittades. Integrationen kräver en giltig RS485-enhet för att kommunicera. | Radgranskad; befintlig översättning behålls.  |
| 4143 | `component::aurora_abb_powerone::config::error::cannot_connect` | Unable to connect, please check serial port, address, electrical connection and that inverter is on (in daylight) | Det går inte att ansluta. Kontrollera den seriella porten, adressen, den elektriska anslutningen och att växelriktaren är påslagen (i dagsljus). | Det går inte att ansluta. Kontrollera den seriella porten, adressen, den elektriska anslutningen och att växelriktaren är påslagen (i dagsljus). | Radgranskad; befintlig översättning behålls.  |
| 4144 | `component::aurora_abb_powerone::config::error::cannot_open_serial_port` | Cannot open serial port, please check and try again | Det går inte att öppna den seriella porten. Kontrollera den och försök igen. | Det går inte att öppna den seriella porten. Kontrollera den och försök igen. | Radgranskad; befintlig översättning behålls.  |
| 4145 | `component::aurora_abb_powerone::config::error::invalid_serial_port` | Serial port is not a valid device or could not be opened | Den seriella porten är inte en giltig enhet eller kunde inte öppnas. | Den seriella porten är inte en giltig enhet eller kunde inte öppnas. | Radgranskad; befintlig översättning behålls.  |
| 4146 | `component::aurora_abb_powerone::config::step::user::data::address` | Inverter address | Växelriktarens adress | Växelriktarens adress | Radgranskad; befintlig översättning behålls.  |
| 4147 | `component::aurora_abb_powerone::config::step::user::data::port` | RS485 or USB-RS485 adaptor port | RS485- eller USB-RS485-adapterport | RS485- eller USB-RS485-adapterport | Radgranskad; befintlig översättning behålls.  |
| 4148 | `component::aurora_abb_powerone::config::step::user::description` | The inverter must be connected via an RS485 adaptor, please select serial port and the inverter's address as configured on the LCD panel | Växelriktaren måste anslutas via en RS485-adapter. Välj den seriella porten och växelriktarens adress enligt konfigurationen på LCD-panelen. | Växelriktaren måste anslutas via en RS485-adapter. Välj den seriella porten och växelriktarens adress enligt konfigurationen på LCD-panelen. | Radgranskad; befintlig översättning behålls.  |
| 4149 | `component::netatmo::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Referensägare liveverifierad.  |
| 4150 | `component::netatmo::config::step::reauth_confirm::description` | The Netatmo integration needs to re-authenticate your account | Netatmo-integrationen måste autentisera ditt konto igen | Netatmo-integrationen måste autentisera ditt konto igen | Radgranskad; befintlig översättning behålls.  |
| 4151 | `component::netatmo::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 4153 | `component::devolo_home_network::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4154 | `component::devolo_home_network::config::abort::home_control` | The devolo Home Control Central Unit does not work with this integration. | Devolo Home Control Central Unit fungerar inte med denna integration. | Devolo Home Control Central Unit fungerar inte med denna integration. | Radgranskad; befintlig översättning behålls.  |
| 4155 | `component::devolo_home_network::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4156 | `component::devolo_home_network::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4157 | `component::devolo_home_network::config::flow_title` | {product} ({name}) | {product} ({name}) | {product} ({name}) | Radgranskad; befintlig översättning behålls.  |
| 4158 | `component::devolo_home_network::config::step::user::data::ip_address` | IP address | IP-adress | IP-adress | Referensägare liveverifierad.  |
| 4160 | `component::devolo_home_network::config::step::zeroconf_confirm::description` | Do you want to add the devolo Home Network device with the hostname `{host_name}` to Home Assistant? | Vill du lägga till devolo Home Network-enheten med värdnamnet `{host_name}` till Home Assistant? | Vill du lägga till devolo Home Network-enheten med värdnamnet `{host_name}` till Home Assistant? | Radgranskad; befintlig översättning behålls.  |
| 4161 | `component::devolo_home_network::config::step::zeroconf_confirm::title` | Discovered devolo Home Network device | Upptäckte devolo Home Network-enhet | Devolo Home Network-enhet hittades | Ersätter den onaturliga rubrikformen ”Upptäckte …” med en begriplig hittad-enhet-status. Sparad och API-återläst. |
| 4162 | `component::motioneye::options::step::init::data::stream_url_template` | Stream URL template | Mall för strömnings-URL | Mall för strömnings-URL | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4163 | `component::ridwell::config::abort::already_configured` | Account is already configured | Kontot är redan konfigurerat | Kontot är redan konfigurerat | Referensägare liveverifierad.  |
| 4164 | `component::ridwell::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Referensägare liveverifierad.  |
| 4165 | `component::ridwell::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 4166 | `component::ridwell::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4167 | `component::ridwell::config::step::reauth_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4168 | `component::ridwell::config::step::reauth_confirm::description` | Please re-enter the password for {username}: | Ange lösenordet för {username} på nytt: | Ange lösenordet för {username} på nytt: | Radgranskad; befintlig översättning behålls.  |
| 4169 | `component::ridwell::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 4170 | `component::ridwell::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4171 | `component::ridwell::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4172 | `component::ridwell::config::step::user::description` | Input your username and password: | Ange ditt användarnamn och lösenord: | Ange ditt användarnamn och lösenord: | Radgranskad; befintlig översättning behålls.  |
| 4173 | `component::button::device_automation::action_type::press` | Press {entity_name} button | Tryck på knappen {entity_name} | Tryck på knappen {entity_name} | Radgranskad; befintlig översättning behålls.  |
| 4174 | `component::button::device_automation::trigger_type::pressed` | {entity_name} has been pressed | {entity_name} har tryckts | {entity_name} har tryckts | Radgranskad; befintlig översättning behålls.  |
| 4175 | `component::button::title` | Button | Knapp | Knapp | Radgranskad; befintlig översättning behålls.  |
| 4176 | `component::rdw::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4177 | `component::rdw::config::error::unknown_license_plate` | Unknown license plate | Okänd registreringsskylt | Okänd registreringsskylt | Radgranskad; befintlig översättning behålls.  |
| 4178 | `component::rdw::config::step::user::data::license_plate` | License plate | Registreringsskylt | Registreringsskylt | Radgranskad; befintlig översättning behålls.  |
| 4182 | `component::jellyfin::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4183 | `component::jellyfin::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 4184 | `component::jellyfin::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4185 | `component::jellyfin::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4186 | `component::jellyfin::config::step::user::data::url` | URL | URL | URL | Referensägare liveverifierad.  |
| 4187 | `component::jellyfin::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4188 | `component::sensor::device_automation::condition_type::is_frequency` | Current {entity_name} frequency | Aktuell frekvens för {entity_name} | Aktuell frekvens för {entity_name} | Radgranskad; befintlig översättning behålls.  |
| 4189 | `component::sensor::device_automation::trigger_type::frequency` | {entity_name} frequency changes | Frekvensen för {entity_name} ändras | Frekvensen för {entity_name} ändras | Radgranskad; befintlig översättning behålls.  |
| 4190 | `component::wallbox::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4191 | `component::wallbox::config::error::reauth_invalid` | Re-authentication failed; serial number does not match original | Återautentiseringen misslyckades. Serienumret stämmer inte överens med det ursprungliga. | Återautentiseringen misslyckades. Serienumret stämmer inte överens med det ursprungliga. | Radgranskad; befintlig översättning behålls.  |
| 4192 | `component::wallbox::config::step::reauth_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4193 | `component::wallbox::config::step::reauth_confirm::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4194 | `component::totalconnect::config::abort::no_locations` | No locations are available for this user, check Total Connect settings | Inga platser är tillgängliga för den här användaren, kontrollera Total Connect-inställningarna | Inga platser är tillgängliga för den här användaren. Kontrollera inställningarna för Total Connect. | Delar upp källans sammanfogade fel och instruktion i två tydliga meningar. Sparad och API-återläst. |
| 4195 | `component::hue::device_automation::trigger_subtype::1` | First button | Första knappen | Första knappen | Referensägare liveverifierad.  |
| 4196 | `component::hue::device_automation::trigger_subtype::2` | Second button | Andra knappen | Andra knappen | Referensägare liveverifierad.  |
| 4197 | `component::hue::device_automation::trigger_subtype::3` | Third button | Tredje knappen | Tredje knappen | Referensägare liveverifierad.  |
| 4198 | `component::hue::device_automation::trigger_subtype::4` | Fourth button | Fjärde knappen | Fjärde knappen | Referensägare liveverifierad.  |
| 4199 | `component::hue::device_automation::trigger_type::double_short_release` | Both "{subtype}" released | Båda knapparna ”{subtype}” släpptes | Båda knapparna ”{subtype}” släpptes | Referensägare liveverifierad.  |
| 4200 | `component::hue::device_automation::trigger_type::initial_press` | "{subtype}" pressed initially | {subtype} trycktes först ned | ”{subtype}” trycktes ned första gången | Återger initial press tydligt och bevarar den citerade subtype-etiketten. Sparad och API-återläst. |
| 4201 | `component::hue::device_automation::trigger_type::long_release` | "{subtype}" released after long press | ”{subtype}” släpptes efter ett långt tryck | ”{subtype}” släpptes efter ett långt tryck | Referensägare liveverifierad.  |
| 4202 | `component::hue::device_automation::trigger_type::repeat` | "{subtype}" held down | {subtype} hålls nedtryckt | {subtype} hålls nedtryckt | Radgranskad; befintlig översättning behålls.  |
| 4203 | `component::hue::device_automation::trigger_type::short_release` | "{subtype}" released after short press | {subtype} släpptes efter ett kort tryck | {subtype} släpptes efter ett kort tryck | Radgranskad; befintlig översättning behålls.  |
| 4204 | `component::hue::options::step::init::data::allow_hue_scenes` | Allow Hue scenes | Tillåt Hue-scener | Tillåt Hue-scener | Radgranskad; befintlig översättning behålls.  |
| 4205 | `component::nam::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4206 | `component::nam::config::abort::reauth_unsuccessful` | Re-authentication was unsuccessful, please remove the integration and set it up again. | Återautentiseringen misslyckades. Ta bort integrationen och konfigurera den igen. | Återautentiseringen misslyckades. Ta bort integrationen och konfigurera den igen. | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4207 | `component::nam::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 4208 | `component::nam::config::step::credentials::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4209 | `component::nam::config::step::credentials::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4210 | `component::nam::config::step::credentials::description` | Please enter the username and password. | Ange användarnamn och lösenord. | Ange användarnamn och lösenord. | Radgranskad; befintlig översättning behålls.  |
| 4211 | `component::nam::config::step::reauth_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4212 | `component::nam::config::step::reauth_confirm::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4213 | `component::nam::config::step::reauth_confirm::description` | Please enter the correct username and password for host: {host} | Ange rätt användarnamn och lösenord för värdadressen {host}. | Ange rätt användarnamn och lösenord för värdadressen {host}. | Radgranskad; befintlig översättning behålls.  |
| 4214 | `component::brunt::config::abort::already_configured` | Account is already configured | Kontot är redan konfigurerat | Kontot är redan konfigurerat | Referensägare liveverifierad.  |
| 4216 | `component::brunt::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4217 | `component::brunt::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Referensägare liveverifierad.  |
| 4218 | `component::brunt::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4219 | `component::brunt::config::step::reauth_confirm::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4220 | `component::brunt::config::step::reauth_confirm::description` | Please reenter the password for: {username} | Ange lösenordet för {username} på nytt. | Ange lösenordet för {username} på nytt. | Radgranskad; befintlig översättning behålls.  |
| 4221 | `component::brunt::config::step::reauth_confirm::title` | Authentication expired for {name} | Autentiseringen har upphört att gälla för {name} | Autentiseringen har upphört att gälla för {name} | Referensägare liveverifierad.  |
| 4222 | `component::brunt::config::step::user::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4223 | `component::brunt::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4224 | `component::brunt::config::step::user::title` | Set up your Brunt integration | Konfigurera din Brunt-integration | Konfigurera din Brunt-integration | Radgranskad; befintlig översättning behålls.  |
| 4225 | `component::mill::config::step::cloud::data::password` | Password | Lösenord | Lösenord | Referensägare liveverifierad.  |
| 4226 | `component::mill::config::step::cloud::data::username` | Username | Användarnamn | Användarnamn | Referensägare liveverifierad.  |
| 4227 | `component::mill::config::step::local::data::ip_address` | IP address | IP-adress | IP-adress | Referensägare liveverifierad.  |
| 4228 | `component::mill::config::step::local::description` | Local IP address of the device. | Lokal IP-adress för enheten. | Lokal IP-adress för enheten. | Radgranskad; befintlig översättning behålls.  |
| 4229 | `component::mill::config::step::user::data::connection_type` | Select connection type | Välj anslutningstyp | Välj anslutningstyp | Radgranskad; befintlig översättning behålls.  |
| 4230 | `component::mill::config::step::user::description` | Select connection type. Local requires generation 3 heaters | Välj anslutningstyp. Den lokala anslutningen kräver värmare av generation 3. | Välj anslutningstyp. Den lokala anslutningen kräver värmare av generation 3. | Radgranskad; befintlig översättning behålls.  |
| 4231 | `component::knx::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4232 | `component::knx::config::step::manual_tunnel::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 4233 | `component::knx::config::step::manual_tunnel::data::port` | Port | Port | Port | Referensägare liveverifierad.  |
| 4234 | `component::knx::config::step::manual_tunnel::description` | Please enter the connection information of your tunneling device.<br><br>Keys for KNX Data Secure can be added later with 'Import KNX keyring file' in the connection settings. | Ange anslutningsinformationen för din tunnelenhet. | Ange anslutningsinformationen för din tunnelenhet.<br><br>Nycklar för KNX Data Secure kan läggas till senare via ”Importera KNX-nyckelringsfil” i anslutningsinställningarna. | Den befintliga svenska texten saknar hela källans andra stycke; återställer instruktionen och använder termbankens nyckelringsfil. Sparad och API-återläst. |
| 4235 | `component::knx::config::step::routing::data::individual_address` | Individual address | Individuell adress | Individuell adress | Radgranskad; befintlig översättning behålls.  |
| 4236 | `component::knx::config::step::routing::data::multicast_group` | Multicast group | Multicast-grupp | Multicast-grupp | Radgranskad; befintlig översättning behålls.  |
| 4237 | `component::knx::config::step::routing::data::multicast_port` | Multicast port | Multicast-port | Multicast-port | Radgranskad; befintlig översättning behålls.  |
| 4238 | `component::knx::config::step::routing::description` | Please configure the routing options. | Konfigurera routningsalternativen. | Konfigurera routningsalternativen. | Radgranskad; befintlig översättning behålls.  |
| 4239 | `component::knx::config::step::tunnel::data::gateway` | Please select a gateway from the list. | Välj en gateway från listan. | Välj en gateway från listan. | Radgranskad; befintlig översättning behålls.  |
| 4240 | `component::knx::config::step::tunnel::description` | Keys for KNX Data Secure can be added later with 'Import KNX keyring file' in the connection settings. | Nycklar för KNX Data Secure kan läggas till senare med funktionen ”Importera KNX-nyckelringfil” i anslutningsinställningarna. | Nycklar för KNX Data Secure kan läggas till senare med funktionen ”Importera KNX-nyckelringfil” i anslutningsinställningarna. | Radgranskad; befintlig översättning behålls.  |
| 4241 | `component::fronius::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4242 | `component::fronius::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4243 | `component::fronius::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4244 | `component::fronius::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 4245 | `component::fronius::config::step::user::description` | Configure your Fronius SolarAPI device. | Konfigurera din Fronius SolarAPI-enhet. | Konfigurera din Fronius SolarAPI-enhet. | Radgranskad; befintlig översättning behålls.  |
| 4246 | `component::fronius::config::step::user::title` | Fronius SolarNet | Fronius SolarNet | Fronius SolarNet | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4247 | `component::konnected::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Historisk nyckel utan aktuell Core-källväg, redan dokumenterad i tidigare källhistorikrapport; följs upp utan omgranskning.  |
| 4248 | `component::tolo::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4249 | `component::tolo::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4250 | `component::tolo::config::flow_title` | {name} | {name} | {name} | Radgranskad; befintlig översättning behålls.  |
| 4251 | `component::tolo::config::step::confirm::description` | Do you want to start setup? | Vill du starta installationen? | Vill du starta installationen? | Referensägare liveverifierad.  |
| 4252 | `component::tolo::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 4253 | `component::tolo::config::step::user::description` | Enter the hostname or IP address of your TOLO Sauna device. | Ange värdnamnet eller IP-adressen för din TOLO Sauna-enhet. | Ange värdnamnet eller IP-adressen för din TOLO Sauna-enhet. | Radgranskad; befintlig översättning behålls.  |
| 4254 | `component::balboa::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4255 | `component::balboa::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4256 | `component::balboa::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |
| 4257 | `component::balboa::config::step::user::data::host` | Host | Värd | Värd | Referensägare liveverifierad.  |
| 4258 | `component::balboa::options::step::init::data::sync_time` | Keep your Balboa spa's time synchronized with Home Assistant | Håll tiden på ditt Balboa-spa synkroniserad med Home Assistant. | Håll tiden på ditt Balboa-spa synkroniserad med Home Assistant. | Radgranskad; befintlig översättning behålls.  |
| 4261 | `component::tesla_wall_connector::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Referensägare liveverifierad.  |
| 4262 | `component::tesla_wall_connector::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Referensägare liveverifierad.  |
| 4263 | `component::tesla_wall_connector::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Referensägare liveverifierad.  |

## Osäkerheter och verktyg

- 6 historiska nycklar utan aktuell källväg är redan rapporterade i äldre historik och lämnas för källvägsuppföljning.
- Waze `vignette` återges som vägmärke i betydelsen vägavgiftsmärke. Lokalise-rättelsen ändrar inte literalens URL:er eller format.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell-SV flaggar endast namn/platshållare och tekniska produkttermer i dessa förslag.
