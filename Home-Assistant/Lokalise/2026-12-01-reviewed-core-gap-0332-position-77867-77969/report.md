# Home Assistant Core – radgranskning 77 867–77 969

- Granskade indexrader: 103; 1 tidigare granskad referensägare kontrollerades live utan dubbelarbete.
- Källrevision: `8c163ad0e1c52436cdd7f31bee4b27dbc54c786b` (`origin/dev`); {len(rows)}/{len(rows)} källtexter matchar.
- Lokalise: {sum(x["before"]!=x["after"] for x in read)} faktiska textändringar; samtliga {len(read)} målposter skrivna/markerade verifierade och lästa tillbaka.
- Referenser: 22 förekomster lösta; gemensamma laddningstexter och tre Input-referenser kontrollerade. DVLA-felägare var tomma och fylldes tillsammans med undantagsraderna.
- QA: 0 pluralposter; 0 platshållaravvikelser; alla mål icke-tomma och `is_unverified=false`.
- Osäker term: `wheelplan` har översatts `Axelkonfiguration`; DVLA-källan använder termen för axel-/hjulutförande och returnerar även `NON STANDARD`. Behöver gärna specialistkontroll.
- DVLA-källornas fältbetydelser verifierades mot [officiell API-specifikation](https://developer-portal.driver-vehicle-licensing.api.gov.uk/apis/vehicle-enquiry-service/v1.2.0-vehicle-enquiry-service.html).

## Rader

### 77867 · `component::hydroquebec_peak::config::step::residential::data_description::offer`
- Källtext: The Hydro-Québec peak savings offer you are enrolled in. The list comes from Hydro-Québec's open data.
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`.
- Status: Ägarsträngen granskades och korrigerades i batch 0331; aktuell källtext och återläst mål kontrollerades utan att upprepa granskningen.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77868 · `component::hydroquebec_peak::config::step::user::description`
- Källtext: Select your Hydro-Québec customer type.
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`.
- Befintlig svenska: Välj din Hydro-Québec kundtyp.
- Förslag och Lokalise-återläsning: Välj vilken typ av kund du är hos Hydro-Québec.
- Motivering: Naturligare svenska och tydlig kundtyp; varumärkets accent behålls.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77869 · `component::hydroquebec_peak::config::step::user::menu_options::business`
- Källtext: Business
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`.
- Granskad svenska, oförändrad: Företag
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77870 · `component::hydroquebec_peak::config::step::user::menu_options::residential`
- Källtext: Residential
- Källfil: `homeassistant/components/hydroquebec_peak/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Privatperson
- Motivering: Svensk benämning på boende-/kundtypen Residential.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77871 · `component::bambu_lab::entity::sensor::active_nozzle::name`
- Källtext: Active nozzle
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Aktivt munstycke
- Motivering: Korrekt och kompakt namn på aktivt skrivarhuvud.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77872 · `component::bambu_lab::entity::sensor::active_nozzle::state::left`
- Källtext: Left
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Vänster
- Motivering: Positionsvärde.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77873 · `component::bambu_lab::entity::sensor::active_nozzle::state::right`
- Källtext: Right
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Höger
- Motivering: Positionsvärde.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77874 · `component::bambu_lab::entity::sensor::left_nozzle_temperature::name`
- Källtext: Left nozzle temperature
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Vänster munstyckstemperatur
- Motivering: Sammansatt sensorbenämning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77875 · `component::bambu_lab::entity::sensor::nozzle_temperature::name`
- Källtext: Nozzle temperature
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Munstyckstemperatur
- Motivering: Etablerad svensk teknisk term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77876 · `component::bambu_lab::entity::sensor::right_nozzle_temperature::name`
- Källtext: Right nozzle temperature
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Höger munstyckstemperatur
- Motivering: Sammansatt sensorbenämning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77877 · `component::bosch_smart_camera::entity::switch::notifications::name`
- Källtext: Notifications
- Källfil: `homeassistant/components/bosch_smart_camera/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Aviseringar
- Motivering: Svensk UI-term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77878 · `component::bosch_smart_camera::exceptions::notifications_failed::message`
- Källtext: Unable to change the notifications at Bosch.
- Källfil: `homeassistant/components/bosch_smart_camera/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Det gick inte att ändra aviseringarna i Bosch-tjänsten.
- Motivering: Naturlig feltext; källans Bosch-tjänst bevaras.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77879 · `component::london_air::exceptions::update_failed::message`
- Källtext: Could not fetch air quality data from the London Air API
- Källfil: `homeassistant/components/london_air/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Det gick inte att hämta luftkvalitetsdata från London Air API.
- Motivering: Tydlig svensk feltext med API-namnet bevarat.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77880 · `component::bambu_lab::entity::camera::chamber::name`
- Källtext: Camera
- Källfil: `homeassistant/components/bambu_lab/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Kammarens kamera
- Motivering: Kameran övervakar skrivarens kammare; nyckeln anger chamber-kameran.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77881 · `component::overkiz::entity::button::close_tilt_one_step::name`
- Källtext: Close tilt one step
- Källfil: `homeassistant/components/overkiz/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Vinkla lamellerna ett steg mot stängt läge
- Motivering: Knappen ändrar lamellernas vinkel stegvis, inte persiennens höjd.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77882 · `component::overkiz::entity::button::open_tilt_one_step::name`
- Källtext: Open tilt one step
- Källfil: `homeassistant/components/overkiz/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Vinkla lamellerna ett steg mot öppet läge
- Motivering: Knappen ändrar lamellernas vinkel stegvis, inte persiennens höjd.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77883 · `component::busybar::entity::button::apps::name`
- Källtext: Apps
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Appar
- Motivering: Kort UI-etikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77884 · `component::busybar::entity::button::back::name`
- Källtext: Back
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Tillbaka
- Motivering: Kort UI-etikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77885 · `component::busybar::entity::button::busy::name`
- Källtext: BUSY
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: BUSY
- Motivering: BUSY är produktens lägesnamn, inte adjektivet busy.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77886 · `component::busybar::entity::button::custom::name`
- Källtext: Custom
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Anpassad
- Motivering: Kort UI-etikett för anpassat kommando.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77887 · `component::busybar::entity::button::down::name`
- Källtext: Down
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Ner
- Motivering: Riktningsknapp.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77888 · `component::busybar::entity::button::off::name`
- Källtext: Off
- Källfil: `homeassistant/components/busybar/strings.json`.
- Granskad svenska, oförändrad: Av
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77889 · `component::busybar::entity::button::ok::name`
- Källtext: OK
- Källfil: `homeassistant/components/busybar/strings.json`.
- Granskad svenska, oförändrad: OK
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77890 · `component::busybar::entity::button::settings::name`
- Källtext: Settings
- Källfil: `homeassistant/components/busybar/strings.json`.
- Granskad svenska, oförändrad: Inställningar
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77891 · `component::busybar::entity::button::start::name`
- Källtext: Start/Pause
- Källfil: `homeassistant/components/busybar/strings.json`.
- Granskad svenska, oförändrad: Starta/Pausa
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77892 · `component::busybar::entity::button::up::name`
- Källtext: Up
- Källfil: `homeassistant/components/busybar/strings.json`.
- Granskad svenska, oförändrad: Upp
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77893 · `component::busybar::exceptions::input_failed::message`
- Källtext: Unable to send the key press to the BUSY Bar.
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: Det går inte att skicka tangenttryckningen till HELT FULL bar.
- Förslag och Lokalise-återläsning: Det gick inte att skicka tangenttryckningen till BUSY Bar.
- Motivering: BUSY Bar är produktnamnet och ska inte översättas bokstavligt.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77894 · `component::axis::config::step::user::data_description::port`
- Källtext: Leave empty to use 80 for HTTP or 443 for HTTPS.
- Källfil: `homeassistant/components/axis/strings.json`.
- Granskad svenska, oförändrad: Lämna tomt för att använda 80 för HTTP eller 443 för HTTPS.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77895 · `component::croma_infrared::entity::button::account::name`
- Källtext: Account
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Konto
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77896 · `component::croma_infrared::entity::button::apps::name`
- Källtext: Apps
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Appar
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77897 · `component::croma_infrared::entity::button::back::name`
- Källtext: Back
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Tillbaka
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77898 · `component::croma_infrared::entity::button::down::name`
- Källtext: Down
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Ner
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77899 · `component::croma_infrared::entity::button::exit::name`
- Källtext: Exit
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Avsluta
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77900 · `component::croma_infrared::entity::button::fast_forward::name`
- Källtext: Fast forward
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Snabbspolning
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77901 · `component::croma_infrared::entity::button::free_hotkey::name`
- Källtext: Free hotkey
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Ledig snabbknapp
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77902 · `component::croma_infrared::entity::button::guide::name`
- Källtext: Guide
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Guide
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77903 · `component::croma_infrared::entity::button::home::name`
- Källtext: Home
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Hem
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77904 · `component::croma_infrared::entity::button::info::name`
- Källtext: Info
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Info
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77905 · `component::croma_infrared::entity::button::input::name`
- Källtext: Input
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Befintlig svenska: Ingång
- Förslag och Lokalise-återläsning: Källa
- Motivering: Källkoden skickar SOURCE-kommandot; knappen väljer källa, inte en fysisk ingång.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77906 · `component::croma_infrared::entity::button::left::name`
- Källtext: Left
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Vänster
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77907 · `component::croma_infrared::entity::button::menu::name`
- Källtext: Menu
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Meny
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77908 · `component::croma_infrared::entity::button::ok::name`
- Källtext: OK
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: OK
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77909 · `component::croma_infrared::entity::button::power::name`
- Källtext: Power
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: På/Av
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77910 · `component::croma_infrared::entity::button::program_down::name`
- Källtext: Program down
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Befintlig svenska: Programmet ligger nere
- Förslag och Lokalise-återläsning: Program ned
- Motivering: Kommandot byter till föregående program; befintlig text beskriver felaktigt fysisk placering.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77911 · `component::croma_infrared::entity::button::program_up::name`
- Källtext: Program up
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Befintlig svenska: Programmet ligger uppe
- Förslag och Lokalise-återläsning: Program upp
- Motivering: Kommandot byter till nästa program; befintlig text beskriver felaktigt fysisk placering.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77912 · `component::croma_infrared::entity::button::rewind::name`
- Källtext: Rewind
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Spola tillbaka
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77913 · `component::croma_infrared::entity::button::right::name`
- Källtext: Right
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Höger
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77914 · `component::croma_infrared::entity::button::settings::name`
- Källtext: Settings
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Inställningar
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77915 · `component::croma_infrared::entity::button::subtitles::name`
- Källtext: Subtitles
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Undertexter
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77916 · `component::croma_infrared::entity::button::up::name`
- Källtext: Up
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Upp
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77917 · `component::croma_infrared::entity::button::voice::name`
- Källtext: Voice
- Källfil: `homeassistant/components/croma_infrared/strings.json`.
- Granskad svenska, oförändrad: Röst
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77918 · `component::busybar::entity::sensor::battery_current::name`
- Källtext: Battery current
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Batteriström
- Motivering: Sensor mäter elektrisk ström från batteriet.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77919 · `component::busybar::entity::sensor::battery_voltage::name`
- Källtext: Battery voltage
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Batterispänning
- Motivering: Elektrisk spänning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77920 · `component::busybar::entity::sensor::charging_state::name`
- Källtext: Charging state
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Laddningsstatus
- Motivering: Sensorvärdet är ett laddningstillstånd.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77921 · `component::busybar::entity::sensor::charging_state::state::charged`
- Källtext: Charged
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Fulladdat
- Motivering: Batteriets laddningstillstånd; skiljer tillståndet från verbet laddat.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77922 · `component::busybar::entity::sensor::charging_state::state::charging`
- Källtext: Charging
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Laddar
- Motivering: Kopieras från den gemensamma källreferensen common::state::charging.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77923 · `component::busybar::entity::sensor::charging_state::state::discharging`
- Källtext: Discharging
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Laddar ur
- Motivering: Kopieras från den gemensamma källreferensen common::state::discharging.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77924 · `component::busybar::entity::sensor::ip_address::name`
- Källtext: IP address
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: IP-adress
- Motivering: Svensk sammansättning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77925 · `component::busybar::entity::sensor::usb_voltage::name`
- Källtext: USB voltage
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: USB-spänning
- Motivering: Teknisk sensorbenämning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77926 · `component::busybar::entity::sensor::wifi_channel::name`
- Källtext: Wi-Fi channel
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Wi-Fi-kanal
- Motivering: Svensk sammansättning med produktens stavning Wi-Fi.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77927 · `component::busybar::entity::sensor::wifi_ssid::name`
- Källtext: Wi-Fi SSID
- Källfil: `homeassistant/components/busybar/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Wi-Fi-nätverksnamn
- Motivering: Förklarar SSID för användaren.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77928 · `component::here_travel_time::config::step::reauth_confirm::data::api_key`
- Källtext: API key
- Källfil: `homeassistant/components/here_travel_time/strings.json`.
- Granskad svenska, oförändrad: API-nyckel
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77929 · `component::here_travel_time::config::step::reauth_confirm::description`
- Källtext: HERE rejected the current API key. Enter a valid API key to resume updates.
- Källfil: `homeassistant/components/here_travel_time/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: HERE har avvisat den aktuella API-nyckeln. Ange en giltig API-nyckel för att återuppta uppdateringarna.
- Motivering: Tydlig återautentiseringstext med tjänstenamnet bevarat.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77930 · `component::here_travel_time::exceptions::invalid_auth::message`
- Källtext: Invalid authentication
- Källfil: `homeassistant/components/here_travel_time/strings.json`.
- Granskad svenska, oförändrad: Ogiltig autentisering
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77931 · `component::bosch_smart_camera::entity::switch::motion_detection::name`
- Källtext: Motion detection
- Källfil: `homeassistant/components/bosch_smart_camera/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Rörelsedetektering
- Motivering: Svensk teknisk UI-term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77932 · `component::bosch_smart_camera::exceptions::motion_detection_failed::message`
- Källtext: Unable to change the motion detection at Bosch.
- Källfil: `homeassistant/components/bosch_smart_camera/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Det gick inte att ändra rörelsedetekteringen i Bosch-tjänsten.
- Motivering: Naturlig feltext med källans betydelse bevarad.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77933 · `component::dvla::config::abort::already_configured`
- Källtext: Device is already configured
- Källfil: `homeassistant/components/dvla/strings.json`.
- Granskad svenska, oförändrad: Enheten är redan konfigurerad
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77934 · `component::dvla::config::error::auth_failed`
- Källtext: The DVLA service rejected the integration's API key
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA-tjänsten har avvisat integrationens API-nyckel.
- Motivering: Ägarsträng för felmeddelandet; DVLA är myndighetens etablerade förkortning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77935 · `component::dvla::config::error::cannot_connect`
- Källtext: Failed to connect
- Källfil: `homeassistant/components/dvla/strings.json`.
- Granskad svenska, oförändrad: Det gick inte att ansluta
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77936 · `component::dvla::config::error::invalid_registration`
- Källtext: Invalid or unknown vehicle registration number
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Ogiltigt eller okänt registreringsnummer.
- Motivering: Svensk fordons- och UI-term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77937 · `component::dvla::config::error::rate_limited`
- Källtext: The DVLA service is receiving too many requests. Try again later
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA-tjänsten tar emot för många förfrågningar. Försök igen senare.
- Motivering: Ägarsträng för rate limit-felmeddelandet.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77938 · `component::dvla::config::error::unknown`
- Källtext: Unexpected error
- Källfil: `homeassistant/components/dvla/strings.json`.
- Granskad svenska, oförändrad: Oväntat fel
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77939 · `component::dvla::config::step::user::data::reg_number`
- Källtext: Registration number
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Registreringsnummer
- Motivering: Etablerad svensk fordons-term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77940 · `component::dvla::config::step::user::data_description::reg_number`
- Källtext: The vehicle registration number to look up, for example AB12CDE.
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Registreringsnumret för fordonet du vill söka efter, till exempel AB12CDE.
- Motivering: Naturlig instruktion; exempelvärdet bevaras.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77941 · `component::dvla::entity::sensor::additional_rate_of_tax_end_date::name`
- Källtext: Additional rate of tax end date
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Slutdatum för tilläggsskatten
- Motivering: DVLA beskriver detta som slutdatumet då tilläggsskatt inte längre gäller; brittisk skatteordning behålls beskrivande.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77942 · `component::dvla::entity::sensor::co2_emissions::name`
- Källtext: CO2 emissions
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: CO₂-utsläpp
- Motivering: Svensk sammansättning med korrekt kemisk formel.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77943 · `component::dvla::entity::sensor::color::name`
- Källtext: Color
- Källfil: `homeassistant/components/dvla/strings.json`.
- Granskad svenska, oförändrad: Färg
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77944 · `component::dvla::entity::sensor::date_of_last_v5c_issued::name`
- Källtext: Date of last V5C issued
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Datum då det senaste V5C-registreringsbeviset utfärdades
- Motivering: Förklarar den brittiska handlingstypen utan att ta bort beteckningen V5C.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77945 · `component::dvla::entity::sensor::engine_capacity::name`
- Källtext: Engine capacity
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Motorvolym
- Motivering: Kort svensk fordons-term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77946 · `component::dvla::entity::sensor::euro_status::name`
- Källtext: Euro status
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Euroklass
- Motivering: Etablerad benämning på fordonets utsläppsklass.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77947 · `component::dvla::entity::sensor::fuel_type::name`
- Källtext: Fuel type
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Bränsletyp
- Motivering: Svensk sammansättning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77948 · `component::dvla::entity::sensor::month_of_first_registration::name`
- Källtext: First registration month
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Första registreringsmånad
- Motivering: Kort och tydlig sensorbenämning.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77949 · `component::dvla::entity::sensor::mot_expiry_date::name`
- Källtext: MOT expiry date
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Slutdatum för MOT-besiktningen
- Motivering: MOT är det brittiska besiktningssystemets namn och behålls.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77950 · `component::dvla::entity::sensor::mot_status::name`
- Källtext: MOT status
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: MOT-status
- Motivering: Behåller namnet på det brittiska besiktningssystemet.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77951 · `component::dvla::entity::sensor::mot_status::state::no_details_held_by_dvla`
- Källtext: No details held by DVLA
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA saknar uppgifter
- Motivering: Kort statusetikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77952 · `component::dvla::entity::sensor::mot_status::state::no_results_returned`
- Källtext: No results returned
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Inga resultat returnerades
- Motivering: Statusetikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77953 · `component::dvla::entity::sensor::mot_status::state::not_valid`
- Källtext: Not valid
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Ogiltig
- Motivering: Statusetikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77954 · `component::dvla::entity::sensor::mot_status::state::valid`
- Källtext: Valid
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Giltig
- Motivering: Statusetikett.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77955 · `component::dvla::entity::sensor::revenue_weight::name`
- Källtext: Revenue weight
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Skattevikt
- Motivering: DVLA-källan anger vikten i kilogram och använder den i fordonsskattesammanhang.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77956 · `component::dvla::entity::sensor::tax_due_date::name`
- Källtext: Tax due date
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Fordonsskattens förfallodatum
- Motivering: Förklarar att tax avser fordonsskatt.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77957 · `component::dvla::entity::sensor::tax_status::name`
- Källtext: Tax status
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Fordonsskattens status
- Motivering: Förklarar att tax avser fordonsskatt.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77958 · `component::dvla::entity::sensor::tax_status::state::not_taxed_for_on_road_use`
- Källtext: Not taxed for on-road use
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Inte beskattad för vägtrafik
- Motivering: Beskriver den brittiska statusetiketten.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77959 · `component::dvla::entity::sensor::tax_status::state::sorn`
- Källtext: SORN
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Avställd (SORN)
- Motivering: SORN är den brittiska lagstadgade avställningsstatusen; förkortningen bevaras.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77960 · `component::dvla::entity::sensor::tax_status::state::taxed`
- Källtext: Taxed
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Beskattad
- Motivering: Statusetikett för fordonsskatt.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77961 · `component::dvla::entity::sensor::tax_status::state::untaxed`
- Källtext: Untaxed
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Obeskattad
- Motivering: Statusetikett för fordonsskatt.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77962 · `component::dvla::entity::sensor::type_approval::name`
- Källtext: Type approval
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Typgodkännande
- Motivering: Etablerad svensk fordonsterm.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77963 · `component::dvla::entity::sensor::wheelplan::name`
- Källtext: Wheelplan
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Axelkonfiguration
- Motivering: DVLA beskriver fältet som wheel plan; i skatteinformationen avser det axelutförande. Termvalet är bedömt med reservation eftersom tjänstens datakoder kan omfatta icke-standardiserade varianter.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77964 · `component::dvla::entity::sensor::year_of_manufacture::name`
- Källtext: Year of manufacture
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Tillverkningsår
- Motivering: Etablerad svensk term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77965 · `component::dvla::exceptions::auth_failed::message`
- Källtext: The DVLA service rejected the integration's API key
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA-tjänsten har avvisat integrationens API-nyckel.
- Motivering: Referensägarens aktuella värde saknades; ägare och visad undantagsrad fylls så referensen får en giltig svensk text.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77966 · `component::dvla::exceptions::rate_limited::message`
- Källtext: The DVLA service is receiving too many requests. Try again later
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA-tjänsten tar emot för många förfrågningar. Försök igen senare.
- Motivering: Referensägarens aktuella värde saknades; ägare och visad undantagsrad fylls så referensen får en giltig svensk text.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77967 · `component::dvla::exceptions::update_failed::message`
- Källtext: Unable to update vehicle information from the DVLA service
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Det gick inte att uppdatera fordonsuppgifterna från DVLA-tjänsten.
- Motivering: Svensk och tydlig feltext.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77968 · `component::dvla::exceptions::vehicle_not_found::message`
- Källtext: The DVLA service could not find a vehicle with registration {reg_number}
- Källfil: `homeassistant/components/dvla/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: DVLA-tjänsten kunde inte hitta något fordon med registreringsnumret {reg_number}.
- Motivering: Behåller den exakta platshållaren och förklarar vad den innehåller.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

### 77969 · `component::music_assistant::entity::number::queue_playback_speed::name`
- Källtext: Playback speed
- Källfil: `homeassistant/components/music_assistant/strings.json`.
- Befintlig svenska: (tom)
- Förslag och Lokalise-återläsning: Uppspelningshastighet
- Motivering: Svensk teknisk term.
- QA: källa matchar ja; platshållare OK; plural=False; is_unverified efteråt=False.

## Retroaktiva gemensamma referenser

- `component::lg_infrared::entity::button::input::name` — Ingång → Källa. Gemensam referens till knappetiketten; ändras retroaktivt eftersom Croma-källkoden visar att Input väljer signalkälla.
- `component::lg_infrared::entity::event::received_command::state_attributes::event_type::state::input` — Ingång → Källa. Gemensam referens till knappetiketten; ändras retroaktivt eftersom Croma-källkoden visar att Input väljer signalkälla.
- `common::entity::button::input::name` — Ingång → Källa. Gemensam referensägare; Croma-källkoden visar att Input betyder att välja signalkälla. Ändringen får retroaktiv effekt för Home Assistant-knappar.

## Verktyg och terminologi

- **svlang:** `skrivregler` hittade inga skrivregelfel i de 72 sparade målen.
- **hunspell-sv:** flaggade enbart rimliga falskträffar i akronymer, registreringsnummer, egennamn och vissa sammansättningar; inga träffar indikerade ett faktiskt stavfel. Befintliga listor kontrollerades. Inga verktygsändringar behövdes i den här batchen.
- **swedish-foss-terminology:** termbanken kontrollerades; etablerade svenska gränssnittstermer användes. DVLA:s engelska fackfält kontrollerades mot den officiella specifikationen.
- **swedish-tm, HA-minne:** 72 Lokalise-poster läggs till eller skrivs över med den granskade källtexten och spårbar rapportkälla.

## Kvarstående arbete

Nästa nya indexrader börjar efter 77 969. Batchen fortsätter därifrån efter kontroll mot aktuell källrevision och tidigare rapporter.
