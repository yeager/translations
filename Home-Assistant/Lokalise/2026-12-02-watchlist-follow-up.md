# HA Core: Huawei LTE-uppföljning

Datum: 2026-12-02. Aktuell Core-källrevision: `868dc22499588e431ccde2abd2a56cd4ae1086f8`.

## `component::huawei_lte::exceptions::serial_number_not_found_unauthenticated::message`

- **Engelsk källtext:** `Could not resolve serial number to use as unique ID for router at {url}. Try setting up credentials for the router for one startup, unauthenticated mode can be enabled after that in integration settings`
- **Äldre TMX-text:** `Kunde inte fastställa serienumret som unikt ID för routern på {url}. Ange autentiseringsuppgifter för en uppstart. Därefter kan oautentiserat läge aktiveras i integreringens inställningar.`
- **Äldre batch 0357-förslag:** `Kunde inte fastställa serienumret som unikt ID för routern på {url}. Ange autentiseringsuppgifter för en uppstart. Därefter kan oautentiserat läge aktiveras i integreringens inställningar.`
- **Aktuell Lokalise-text (behålls):** `Det gick inte att fastställa routerns serienummer på {url} för att använda det som unikt ID. Prova att ange routerns inloggningsuppgifter vid en första start. Därefter kan du aktivera oautentiserat läge i integreringens inställningar.`
- **Motivering:** Den färska Lokalise-texten uttrycker tydligt att serienumret på routern inte gick att fastställa och att routerns autentiseringsuppgifter behövs vid en första start innan oautentiserat läge aktiveras. Den är naturligare än den äldre meningsbyggnaden. `{url}` är bevarad täckande källan; direkt jämförelse visar samma platshållare i båda språken. Koden väljer detta fel när routern saknar lösenord (`homeassistant/components/huawei_lte/__init__.py`, `serial_number_not_found_unauthenticated`).
- **Lokalise-kontroll:** Direkt, cache-bustad API GET av key ID `951142993`; translation ID `9954278300`; `is_unverified=false`; ändrad `2026-12-02 08:06:33 UTC`. Texten fanns redan sparad i Lokalise; ingen ny redigering gjordes i denna uppföljning.
- **TMX:** Den äldre kanoniska posten ersattes med exakt aktuell API-text och metadata uppdaterades till aktuell källrevision. Se `tmx-readback.json`.

## Verktygskontroll

- `svlang natural`: 10/10, mycket naturlig svenska.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismer.
- Hunspell flaggade `oautentiserat`, som är en korrekt böjd form i `oautentiserat läge`. `hunspell-sv` saknade dessutom motsvarande neutrumform i det utökade lexikonet. Båda huvud- och utökade ordlistan uppdaterades med `oautentiserad`, `oautentiserat` och `oautentiserade`; regressionsord och antal uppdaterades. Samtliga 22 tester passerade.
- Swedish FOSS Terminology: sökning i den HA-specifika granskade ordlistan på autentiseringsuppgifter, serienummer, router, unauthenticated och unique ID gav inga motsvarande poster; ingen direkt termrekommendation ändrar den verifierade HA-texten.

## Tidigare uppföljningsnoteringar

Hue (`component::hue::exceptions::unload_failed::message`) och iCloud (`component::icloud::...::last_wiped`) är oförändrade i aktuell källrevision och deras befintliga översättningar ligger kvar. Denna rapport ändrar inte dessa värden.

## `component::russound_rio::entity::switch::loudness::name`

- **Engelsk källtext:** `Loudness`
- **Befintlig svenska:** `Ljudstyrka`
- **Sparad svenska:** `Loudness`
- **Lokalise:** key ID `668628764`; translation ID `6016302190`; innan ändring live-GET visade `Ljudstyrka`; efter PUT och cache-bustad GET visade `Loudness`, `is_unverified=false`, ändrad `2026-12-02 08:24:24 UTC`.
- **Motivering:** Källkoden använder egenskapen som boolesk zoninställning (`zone.loudness`, `set_loudness`) och som en av/på-switch, medan volym har en separat kontroll. `Ljudstyrka` blandar därför ihop funktionen med volymnivån. Svenska förstärkarmanualer använder både benämningen `Loudness` och sammansättningen `loudnessfunktionen`; se [Pioneers svenska manual](https://pioneer-car.eu/asset/user_manuals/UPLOAD_ID_9289/c3e0cc944479de765dd88f06a11bda573ca546ca) och [Philips svenska produktsida](https://www.philips.se/c-p/MCM700_12/micro-hi-fi-system). Svensk FOSS-termträff `Loudness` → `ljudstyrka` gäller den generiska ljudstyrkebetydelsen och är inte rätt för denna booleska equalizerfunktion.
- **TMX:** Äldre felöversättning ersatt med exakt livevärde; källrevision och readback-spår finns i den kanoniska posten.

## Historiska källvägar kontrollerade mot aktuell Core

- **UniFi Protect:** `component::unifiprotect::entity::number::auto_lock_timeout::name` och `component::unifiprotect::entity::binary_sensor::package_detected::name` saknas fortfarande i aktuell `strings.json` och kod. De är äldre Lokalise-värden, inte aktiva Core-nycklar; inget mål saknas i aktuell Core-omfattning. Fem andra UniFi Protect-källvägar i batchrapporten har samma historiska status. Bevara historiken och återöppna bara om aktuell Core återinför strängarna.
- **Z-Wave JS:** `component::zwave_js::entity::sensor::signal_strength::name` saknas fortfarande i aktuell `strings.json`, samtidigt som aktuell integrationskod deklarerar och använder `signal_strength`. Det är en uppströms lucka i Core-strängkällan, så det finns ännu ingen aktiv engelsk Lokalise-sträng att översätta. Öppet tekniskt uppföljningsärende; den gamla svenska TM-raden hålls åtskild från aktiva Core-nycklar.
- **Russound RIO:** uppföljningen är löst med ovanstående Lokalise-rättelse.
- **ViCare:** de tre betydelserna för burner stops är fortfarande osäkra trots kontroll av aktuell kod och tillgängliga Viessmann-dokument. De förblir tydligt flaggade i [ViCare-uppföljningen](2026-12-02-vicare-followup.md); ändra inte utan verifierad leverantörsmappning.

## Avstämning av äldre uppföljningsnoteringar mot Core `dev`

Källrevision för samtliga kontroller nedan: `868dc22499588e431ccde2abd2a56cd4ae1086f8`. Rapporterna 0300–0314 lästes om för att skilja aktiva Core-strängar från gamla sökvägar och uppströms källbrister.

- **Avslutad översättningsuppföljning:** den gamla `component::homeassistant::issues::deprecated_container_armv7::description`-sökvägen ersattes av aktuell `component::homeassistant::issues::deprecated_container::description`. Direkt Lokalise-GET visar aktuell engelsk text med `{arch}`, svensk måltext `Det här systemet körs på ett 32-bitars operativsystem (`{arch}`), vilket har fasats ut och inte längre kommer att få uppdateringar efter lanseringen av Home Assistant 2025.12. Kontrollera om ditt system kan köra ett 64-bitars operativsystem. Om inte, måste du migrera till ny hårdvara.`, `is_unverified=false`; käll-/målplatshållaren matchar. Ingen ny ändring behövdes.
- **Historiska sökvägar, inte aktiva Core-nycklar:** äldre Amazon Devices/Alexa Devices, UniFi Protect, Spotify OAuth, Fitbit och AI Task-nycklar i batcherna 0300–0307 saknar fortfarande motsvarande aktuell källrad eller har ersatts. De ligger utanför aktuell Core-nyckelomfattning; behåll TM-historiken separat och gör ingen gissad ägarmappning. Den gamla NextDNS-profilbeskrivningen ersattes av `profile_id`; den aktuella ägarbeskrivningen finns i `strings.json` och har granskats i den aktiva strängvägen.
- **Saknade Core-strängar trots aktiv kod:** Alexa Devices deklarerar fem binärsensorers `translation_key` i `binary_sensor.py`, men saknar motsvarande `entity.binary_sensor`-poster i `strings.json`: `component::alexa_devices::entity::binary_sensor::baby_cry_detection::name`, `...::beeping_appliance_detection::name`, `...::cough_detection::name`, `...::dog_bark_detection::name` och `...::water_sounds_detection::name`. Det finns ingen aktiv engelsk Lokalise-källrad för dem att översätta; Core-källluckan är öppen.
- **Saknad Core-sträng trots aktiv kod:** Z-Wave JS deklarerar och använder `signal_strength`, men saknar `entity.sensor.signal_strength` i `strings.json`. Samma begränsning gäller: översättning kan inte färdigställas utan upstream-källtext.
- **Källtextfel som inte är svenska översättningsfel:** MQTT-källan `component::mqtt::services::publish::fields::message_expiry_interval::description` innehåller fortfarande grammatiken `is not a valid as a preset mode`. Mieles aktiva källor visar `Tart flambè` i stället för den franska maträttsformen `Tarte flambée`; två Miele-kodnycklar stavar dessutom `hazelnut` som `hazlenut` även om visad engelsk text är rättstavad. Dessa bör rättas i Core-källan; svenska målrader kräver ingen ändring på grund av dessa noter.

Källstöd: aktuella filer i [Home Assistant Core](https://github.com/home-assistant/core/tree/868dc22499588e431ccde2abd2a56cd4ae1086f8/homeassistant/components); exakt grupp och API-readback för den aktiva containerbeskrivningen finns i `2026-12-02-follow-up-audit.json`. De två källkodsluckorna och Miele/MQTT-källfelen är redovisade som kvarstående upstream-arbete, inte som saknade Lokalise-översättningar i den aktiva källinventeringen.


## Rapporterade fel i Home Assistant Core

Efter kontroll av aktuella `dev`-filer och sökning efter dubbletter öppnades följande issues 2026-12-02:

- [#195986 – Alexa Devices: källsträngar för fem deklarerade binärsensorer](https://github.com/home-assistant/core/issues/195986).
- [#195987 – Z-Wave JS: saknad källsträng för signalstyrkesensorn](https://github.com/home-assistant/core/issues/195987).
- [#195988 – MQTT: grammatikfel i valideringstext](https://github.com/home-assistant/core/issues/195988).
- [#195989 – Miele: felstavad källtext för Tarte flambée](https://github.com/home-assistant/core/issues/195989).
- [#195990 – Miele: kompatibilitetskänsliga `hazlenut`-stavningar i sensorvärdena för program-ID 502/503](https://github.com/home-assistant/core/issues/195990).
- [#195993 – ViCare: klargör de tre burner-stop-diagnoskategoriernas betydelse](https://github.com/home-assistant/core/issues/195993).

Alla sex issues returnerades som öppna efter skapandet. De två Miele-program-ID:na är separata från de korrekt stavade synliga etiketter; ViCare-frågan dokumenterar de tre osäkra källbetydelserna; rapporten ber om en kompatibilitetssäker bedömning innan eventuella namn ändras. Issue-kvitton finns i [`2026-12-02-core-source-issues.json`](2026-12-02-core-source-issues.json).
