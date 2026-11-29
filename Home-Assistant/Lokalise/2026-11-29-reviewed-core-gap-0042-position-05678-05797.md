# Home Assistant Core – granskning, lucka 42

Datum: 2026-11-29  |  Lokalise-positioner: 5678–5797  |  Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`

## Resultat

Alla 120 poster radgranskades mot aktuell Core-källa, granskningshistorik och Lokalise API. 44 matchar direkt aktuell källtext och 47 använder referenser; alla 47 ägartexter matchade vid live-kontroll. Ytterligare 21 äldre nycklar mappades till 16 aktiva Core-nycklar och deras engelska och svenska värden matchade. De återstående åtta är daterade, borttagna integrationers avvecklings-/migrationsmeddelanden; de har behållits som historiska poster i TMX och markeras för källvägsuppföljning.

Platshållare matchar 120/120. Sex rader hade tidigare granskningsspår och återverifierades.

## Ändringar

27 valda Lokalise-rader korrigerades och lästes tillbaka. Fem förbättringar för HomeKit Controller Thread överfördes dessutom till aktiva nycklar. En Verisure-referens synkades med sin ändrade ägartext. Totalt uppdaterades 33 Lokalise-värden.

- `component::withings::config::step::reauth_confirm::description`: Withings-integrationen måste autentisera ditt konto igen → **Du måste autentisera ditt konto hos Withings igen.**
- `component::verisure::config::error::unknown_mfa`: Ett okänt fel har inträffat under konfiguration av MFA → **Ett okänt fel inträffade vid konfigurationen av MFA.**
- `component::verisure::config::step::mfa::data::description`: Ditt konto har 2-stegsverifiering aktiverad. Skriv in verifieringskoden som Verisure skickar till dig. → **Tvåstegsverifiering är aktiverad för ditt konto. Ange verifieringskoden som Verisure skickar till dig.**
- `component::lifx::config::step::user::description`: Fyll i värdadressen, serienumret eller båda. Om du lämnar båda tomma används automatisk upptäckt för att hitta enheter. → **Ange värdadress, serienummer eller båda. Om du lämnar båda fälten tomma söker Home Assistant automatiskt efter enheter.**
- `component::plugwise::config::abort::anna_with_adam`: Både Anna och Adam upptäcktes. Lägg till din Adam istället för din Anna → **Både Anna och Adam upptäcktes. Lägg till Adam i stället för Anna.**
- `component::zha::config_panel::zha_options::enhanced_light_transition`: Aktivera förbättrad ljusfärg/temperaturövergång från ett avstängt läge → **Aktivera förbättrad övergång för ljusfärg och färgtemperatur från släckt läge.**
- `component::xiaomi_ble::config::step::get_encryption_key_4_5::description`: De sensordata som sänds av sensorn är krypterade. För att dekryptera dem behöver vi en hexadecimal bindningsnyckel med 32 tecken. → **De data som sensorn sänder är krypterade. För att dekryptera dem behöver vi en 32 tecken lång hexadecimal bindningsnyckel.**
- `component::xiaomi_ble::config::step::get_encryption_key_legacy::description`: De sensordata som sänds av sensorn är krypterade. För att dekryptera dem behöver vi en hexadecimal bindningsnyckel med 24 tecken. → **De data som sensorn sänder är krypterade. För att dekryptera dem behöver vi en 24 tecken lång hexadecimal bindningsnyckel.**
- `component::zha::config_panel::zha_options::light_transitioning_flag`: Aktivera förbättrad ljusstyrka vid ljusövergång → **Aktivera ett förbättrat reglage för ljusstyrka under ljusövergångar.**
- `component::xiaomi_ble::config::error::decryption_failed`: Den tillhandahållna bindningsnyckeln fungerade inte, sensordata kunde inte dekrypteras. Kontrollera den och försök igen. → **Den angivna bindningsnyckeln fungerade inte, så sensordata kunde inte dekrypteras. Kontrollera nyckeln och försök igen.**
- `component::xiaomi_ble::config::error::expected_24_characters`: En hexadecimal bindningsnyckel med 24 tecken förväntas. → **En hexadecimal bindningsnyckel med 24 tecken krävs.**
- `component::xiaomi_ble::config::error::expected_32_characters`: En hexadecimal bindningsnyckel med 32 tecken förväntas. → **En hexadecimal bindningsnyckel med 32 tecken krävs.**
- `component::xiaomi_ble::config::step::confirm_slow::description`: Det har inte sänts från den här enheten under den senaste minuten, så vi är inte säkra på om den använder kryptering. Det kan bero på att enheten har ett långt sändningsintervall. Bekräfta att du ändå vill lägga till enheten. Nästa gång en sändning tas emot uppmanas du att ange dess bindningsnyckel om det behövs. → **Enheten har inte sänt något under den senaste minuten, så det går inte att avgöra om den använder kryptering. Det kan bero på att enheten sänder med långa intervall. Bekräfta att du vill lägga till enheten ändå. Nästa gång den sänder uppmanas du att ange bindningsnyckeln om det behövs.**
- `component::homekit_controller::platform::sensor::state::homekit_controller__thread_node_capabilities::border_router_capable`: Kan användas för gränsrouter → **Kan fungera som gränsrouter**
- `component::homekit_controller::platform::sensor::state::homekit_controller__thread_node_capabilities::router_eligible`: Routerkvalificerad slutenhet → **Slutenhet som kan bli router**
- `component::homekit_controller::platform::sensor::state::homekit_controller__thread_node_capabilities::sleepy`: Sömnig slutenhet → **Vilande slutenhet**
- `component::homekit_controller::platform::sensor::state::homekit_controller__thread_status::child`: Barn → **Barnnod**
- `component::homekit_controller::platform::sensor::state::homekit_controller__thread_status::detached`: Fristående → **Frånkopplad**
- `component::simplisafe::config::error::invalid_auth_code_length`: SimpliSafe auktoriseringskoder är 45 tecken långa → **Koden för auktorisering hos SimpliSafe är 45 tecken lång.**
- `component::uscis::issues::pending_removal::description`: Integrationen för U.S. Citizenship and Immigration Services (USCIS) är på väg att tas bort från Home Assistant och kommer inte längre att vara tillgänglig från och med Home Assistant 2022.10.

Integrationen tas bort eftersom den använder webbskrapning, vilket inte är tillåtet.

Ta bort YAML-konfigurationen från filen configuration.yaml och starta om Home Assistant för att åtgärda problemet. → **Integrationen för U.S. Citizenship and Immigration Services (USCIS) tas bort från Home Assistant och kommer inte längre att vara tillgänglig från och med Home Assistant 2022.10.

Integrationen tas bort eftersom den bygger på webbskrapning, vilket inte är tillåtet.

Ta bort YAML-konfigurationen från configuration.yaml och starta om Home Assistant för att åtgärda problemet.**
- `component::uscis::issues::pending_removal::title`: USCIS-integrationen tas bort → **Integrationen för USCIS tas bort**
- `component::miflora::issues::replaced::description`: Mi Flora-integrationen slutade fungera i Home Assistant 2022.7 och ersattes av Xiaomi BLE-integrationen i 2022.8-versionen.

Det finns ingen migreringsväg, därför måste du lägga till din Mi Flora-enhet manuellt med den nya integrationen.

Din befintliga Mi Flora YAML-konfiguration används inte längre av Home Assistant. Ta bort YAML-konfigurationen från filen configuration.yaml och starta om Home Assistant för att åtgärda problemet. → **Mi Flora-integrationen slutade fungera i Home Assistant 2022.7 och ersattes av Xiaomi BLE-integrationen i version 2022.8.

Det går inte att migrera enheten automatiskt. Lägg till Mi Flora-enheten manuellt via den nya integrationen.

Home Assistant använder inte längre den befintliga YAML-konfigurationen för Mi Flora. Ta bort den från configuration.yaml och starta om Home Assistant för att åtgärda problemet.**
- `component::miflora::issues::replaced::title`: Mi Flora-integrationen har ersatts → **Mi Flora-integrationen har ersatts**
- `component::mitemp_bt::issues::replaced::description`: Xiaomi Mijia BLE temperatur- och fuktsensorintegrationen slutade fungera i Home Assistant 2022.7 och ersattes av Xiaomi BLE-integrationen i 2022.8-versionen.

Det finns ingen migreringsväg, därför måste du lägga till din Xiaomi Mijia BLE-enhet manuellt med den nya integrationen.

Din befintliga Xiaomi Mijia BLE temperatur- och luftfuktighetssensor YAML-konfiguration används inte längre av Home Assistant. Ta bort YAML-konfigurationen från filen configuration.yaml och starta om Home Assistant för att åtgärda problemet. → **Integrationen för Xiaomi Mijia BLE-sensorn för temperatur och luftfuktighet slutade fungera i Home Assistant 2022.7 och ersattes av Xiaomi BLE-integrationen i version 2022.8.

Det går inte att migrera sensorn automatiskt. Lägg till den manuellt via den nya integrationen.

Home Assistant använder inte längre den befintliga YAML-konfigurationen för Xiaomi Mijia BLE-sensorn. Ta bort den från configuration.yaml och starta om Home Assistant för att åtgärda problemet.**
- `component::mitemp_bt::issues::replaced::title`: Xiaomi Mijia BLE temperatur- och fuktsensorintegration har ersatts → **Integrationen för Xiaomi Mijia BLE-sensorn för temperatur och luftfuktighet har ersatts**
- `component::openalpr_local::issues::pending_removal::description`: OpenALPR Local-integrationen väntar på borttagning från Home Assistant och kommer inte längre att vara tillgänglig från och med Home Assistant 2022.10.

Ta bort YAML-konfigurationen från filen configuration.yaml och starta om Home Assistant för att åtgärda problemet. → **Integrationen OpenALPR Local kommer att tas bort från Home Assistant och är inte längre tillgänglig från och med Home Assistant 2022.10.

Ta bort YAML-konfigurationen från configuration.yaml och starta om Home Assistant för att åtgärda problemet.**
- `component::openalpr_local::issues::pending_removal::title`: OpenALPR Local-integrationen tas bort → **Integrationen OpenALPR Local tas bort**

## Historiska nycklar och terminologi

21 äldre alias mappades till 16 aktiva nycklar utan att skapa dubbla aliasposter i TMX. Fem HomeKit Controller-värden förbättrades på båda äldre Lokalise-rader och aktiva nycklar. Thread Group skiljer mellan Full End Device, Minimal End Device, Router Eligible End Device och Sleepy End Device; svenska etiketter använder **Fullständig slutenhet**, **Minimal slutenhet**, **Slutenhet som kan bli router** och **Vilande slutenhet**. Thread Groups nätverksöversikt beskriver dessa som olika enhetsroller. [Thread Network Fundamentals](https://www.threadgroup.org/Portals/0/documents/support/Thread%20Network%20Fundamentals_v3.pdf).

Åtta gamla strängar gäller avvecklade integrationer USCIS, Mi Flora, Xiaomi Mijia BLE och OpenALPR Local. Deras historiska meddelanden putsades där det behövdes och behölls som `source-path-follow-up`; de är inte aktuella Core-strängar.

## Verktyg och status

svlang hittade inga skrivregel- eller anglicismproblem. Hunspell-SV pekade först ut giltiga ord och produktnamn; `okonfigurerad`, `auktoriseringskod`, `tvåstegsverifiering`, `BLE-sensor`, Barnnod och berörda produktnamn har lagts in i verktygets arbetsgren. Efter uppdateringen återstod endast filnamn och platshållare. Ingen verktygsrelease skapades.

Lokalises API accepterade textändringarna men returnerade HTTP 403 för `is_reviewed=true`. API-rollen får redigera översättningstext men inte granskningsflaggan. Alla 120 poster lästes tillbaka; flaggan är fortfarande `false`.

## TMX

Kanonisk TMX validerar med 47 485 poster (47 252 Lokalise-ID:n och 233 legacy-poster). De 21 gamla aliasen ersattes med 16 aktiva nycklar och 8 inaktuella strängar behölls som historisk källvägsuppföljning.

Underlag: QA-JSON, radmanifest och TMX-uppdateringar.
