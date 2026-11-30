# Home Assistant Core – batch 196 (Lokalise-positioner 24 038–24 157)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 77 poster har direkt källmatchning, 34 är referenser och 9 saknar källväg i aktuell Core-revision. Samtliga 34 referenser matchar sina ägares engelska och svenska värden. 15 rader hade historiska rapportspår; 8 av de 9 posterna utan källväg har tidigare rapporter.

28 textändringar sparades via Lokalise API och lästes tillbaka. 52 direktmatchade värden verifierades och lämnades oförändrade. Tomma mål: 0; pluralposter: 1; platshållaravvikelser: 0. Den enda pluralposten är ett JSON-objekt med `one` och `other`; båda kategorierna och deras svenska former ”Tom”/”Tomma” bevarades.

Reviewed-flaggan lämnades orörd eftersom kontot saknar granskningsbehörighet (`review: 0`), vilket användaren bekräftade. Ingen begäran om flaggändring gjordes. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::swiss_public_transport::config::error::too_many_via_stations`

- Engelska: Too many via stations, only up to 5 via stations are allowed per connection.
- Före: För många via-stationer, endast upp till 5 via-stationer är tillåtna per anslutning.
- Efter: För många mellanstationer. Per resa får du ange högst fem.
- Motivering: Rättar den satsradade formuleringen och använder begripligt svenskt resespråk.
- Status: sparad och återläst via Lokalise API.

### `component::swiss_public_transport::config::step::user::data::via`

- Engelska: Via stations
- Före: Via stationer
- Efter: Mellanstationer
- Motivering: Gör resans via-stationer begripliga på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::swiss_public_transport::exceptions::invalid_data::message`

- Engelska: Setup failed for entry {config_title} with invalid data, check at the [stationboard]({stationboard_url}) if your station names are valid.
{error}
- Före: Konfigureringen misslyckades för posten {config_title} med ogiltiga data, kontrollera på [stationboard]({stationboard_url}) om dina stationsnamn är giltiga.
 {error}
- Efter: Konfigureringen av {config_title} misslyckades på grund av ogiltiga data. Kontrollera på [avgångstavlan]({stationboard_url}) att stationsnamnen är giltiga.
{error}
- Motivering: Rättar meningsbyggnaden och översätter stationboard som avgångstavla; bevarar länk och platshållare.
- Status: sparad och återläst via Lokalise API.

### `component::swiss_public_transport::exceptions::request_timeout::message`

- Engelska: Timeout while connecting for entry {config_title}.
{error}
- Före: Timeout vid anslutning för post {config_title}.
{error}
- Efter: Tidsgränsen överskreds vid anslutning för {config_title}.
{error}
- Motivering: Ersätter det oöversatta ”Timeout” med en etablerad svensk felbeskrivning.
- Status: sparad och återläst via Lokalise API.

### `component::airgradient::entity::sensor::co2_automatic_baseline_calibration_days::name`

- Engelska: Carbon dioxide automatic baseline calibration
- Före: Automatisk baslinjekalibrering av koldioxid
- Efter: Automatisk kalibrering av koldioxidens baslinje
- Motivering: Gör baslinjens koppling till koldioxidsensorn tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::enphase_envoy::options::step::init::data::diagnostics_include_fixtures`

- Engelska: Include test fixture data in diagnostic report. Use when requested to provide test data for troubleshooting or development activities. With this option enabled the diagnostic report may take more time to download. When report is created best disable this option again.
- Före: Inkludera testfixturdata i diagnostikrapporten. Används på begäran för att tillhandahålla testdata för felsökning eller utvecklingsaktiviteter. När det här alternativet är aktiverat kan det ta längre tid att ladda ner diagnostikrapporten. När rapporten har skapats är det bäst att inaktivera det här alternativet igen.
- Efter: Ta med testdata i diagnostikrapporten. Aktivera alternativet på begäran när testdata behövs för felsökning eller utveckling. Rapporten kan ta längre tid att hämta. Inaktivera alternativet igen när rapporten har skapats.
- Motivering: Gör instruktionen mer lättläst och ersätter ”ladda ner” med ”hämta”.
- Status: sparad och återläst via Lokalise API.

### `component::auth::exceptions::username_not_normalized::message`

- Engelska: Username "{new_username}" is not normalized. Please make sure the username is lowercase and does not contain any whitespace.
- Före: Användarnamnet "{new_username}" är inte normaliserat. Kontrollera att användarnamnet bara innehåller små bokstäver och inga blanksteg.
- Efter: Användarnamnet ”{new_username}” har fel format. Ange det med enbart gemener och utan blanksteg.
- Motivering: Förklarar vad normaliseringsfelet betyder i stället för att använda en teknisk kalk.
- Status: sparad och återläst via Lokalise API.

### `component::dte_energy_bridge::issues::deprecated_integration::description`

- Engelska: The DTE Energy Bridge integration will be removed as new users can't get any supported devices, and the integration will fail as soon as a current device gets internet access.

 Please remove all `{domain}`platform sensors from your configuration and restart Home Assistant.
- Före: DTE Energy Bridge-integrationen kommer att tas bort eftersom nya användare inte kan få några enheter som stöds, och integrationen kommer att misslyckas så snart en nuvarande enhet får internetåtkomst.

Ta bort alla `{domain}`-plattformssensorer från din konfiguration och starta om Home Assistant.
- Efter: DTE Energy Bridge-integrationen tas bort eftersom nya användare inte kan få tag på enheter som stöds. Den slutar dessutom fungera så snart en befintlig enhet ansluts till internet.

Ta bort alla `{domain}`-plattformssensorer från konfigurationen och starta om Home Assistant.
- Motivering: Rättar den oidiomatiska ”nuvarande enhet” och gör instruktionen tydligare; bevarar `{domain}`.
- Status: sparad och återläst via Lokalise API.

### `component::nanoleaf::issues::deprecated_device_trigger::description`

- Engelska: The Nanoleaf device trigger is deprecated and will be removed in a future release. You can now use the gesture event entity to build automations.
- Före: Nanoleaf-enhetsutlösaren är utfasad och kommer att tas bort i en framtida version. Nu kan du använda entiteten gesthändelse för att skapa automatiseringar.
- Efter: Nanoleafs enhetsutlösare är föråldrad och tas bort i en kommande version. Använd i stället entiteten för gesthändelser när du skapar automatiseringar.
- Motivering: Gör översättningen idiomatisk och tydliggör gesthändelseentiteten.
- Status: sparad och återläst via Lokalise API.

### `component::pyload::entity::button::delete_finished::name`

- Engelska: Delete finished files/packages
- Före: Ta bort färdiga filer/paket
- Efter: Ta bort färdiga filer och paket
- Motivering: Ersätter snedstrecket med svensk samordning.
- Status: sparad och återläst via Lokalise API.

### `component::pyload::entity::button::restart::name`

- Engelska: Restart pyload core
- Före: Starta om pyload-kärnan
- Efter: Starta om pyLoad-kärnan
- Motivering: Rättar produktens versalisering.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::exceptions::command_error::message`

- Engelska: Command returned error: {error}
- Före: Kommandot returnerade fel: {error}
- Efter: Kommandot gav ett fel: {error}
- Motivering: Använder naturligare svensk formulering.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::exceptions::set_scheduled_departure_off_peak::message`

- Engelska: Off-peak charging end time is required when enabling
- Före: Sluttid för laddning under lågtrafik krävs vid aktivering
- Efter: Ange sluttiden för lågtrafikladdningen när funktionen aktiveras.
- Motivering: Gör felmeddelandet till en tydlig instruktion.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::navigation_gps_request::description`

- Engelska: Sets vehicle navigation to the provided latitude/longitude coordinates.
- Före: Ställer in fordonsnavigeringen på de angivna latitud/longitud-koordinaterna.
- Efter: Ställer in bilens navigation på de angivna koordinaterna.
- Motivering: Förenklar den oidiomatiska ”fordonsnavigeringen” och tar bort den onödiga upprepningen latitud/longitud.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::navigation_gps_request::fields::device_id::description`

- Engelska: Vehicle to share to.
- Före: Fordon att dela till.
- Efter: Fordon som destinationen ska delas med.
- Motivering: Gör mottagaren av navigationsdestinationen tydlig.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_charging::fields::enable::description`

- Engelska: Enable or disable scheduled charging.
- Före: Aktivera eller inaktivera schemalagt laddning.
- Efter: Aktivera eller inaktivera schemalagd laddning.
- Motivering: Rättar genusfelet ”schemalagt laddning”.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_charging::fields::time::description`

- Engelska: Time to start charging.
- Före: Tid att starta laddning.
- Efter: Tid då laddningen ska starta.
- Motivering: Gör den oidiomatiska ”Tid att starta laddning” naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_charging::name`

- Engelska: Set scheduled charging
- Före: Ställ in schemalagt laddning
- Efter: Schemalägg laddning
- Motivering: Rättar genusfelet och gör tjänstens namn till en tydlig åtgärd.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_departure::description`

- Engelska: Sets the departure time for a vehicle to schedule charging and preconditioning.
- Före: Ställer in avgångstiden för ett fordon för att schemalägga laddning och förkonditionering.
- Efter: Ställer in fordonets avgångstid och schemalägger laddning och förkonditionering.
- Motivering: Gör instruktionen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_departure::fields::departure_time::description`

- Engelska: Time to be preconditioned by.
- Före: Tid att förutsättas av.
- Efter: Tid då förkonditioneringen ska vara klar.
- Motivering: Förklarar vad fordonets avgångstid används till.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_departure::fields::end_off_peak_time::description`

- Engelska: Time to complete charging by.
- Före: Tid som laddningen ska vara klar.
- Efter: Tid då laddningen ska vara klar.
- Motivering: Använder naturlig svensk ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::set_scheduled_departure::fields::off_peak_charging_weekdays_only::description`

- Engelska: Enable off-peak charging on weekdays only.
- Före: Aktivera laddning under lågtrafik endast på vardagar.
- Efter: Aktivera laddning under lågtrafik endast på vardagar.
- Motivering: Flyttar ”endast” så att det tydligt syftar på vardagar.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::time_of_use::description`

- Engelska: Updates the time of use settings for an energy site.
- Före: Uppdaterar inställningarna för användningstid för en energianläggning.
- Efter: Uppdaterar inställningarna för tidsdifferentierade eltariffer på en energianläggning.
- Motivering: Tesla Fleet API beskriver dessa som tidsbaserade tariffperioder med köp- och säljpriser; återger den innebörden på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::time_of_use::fields::device_id::description`

- Engelska: Energy Site to configure.
- Före: Energy Site att konfigurera.
- Efter: Energianläggning som ska konfigureras.
- Motivering: Översätter det oöversatta ”Energy Site”.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::time_of_use::fields::device_id::name`

- Engelska: Energy Site
- Före: Energy Site
- Efter: Energianläggning
- Motivering: Översätter det oöversatta produktfältet.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::time_of_use::name`

- Engelska: Time of use settings
- Före: Inställningar för användningstid
- Efter: Inställningar för tidsdifferentierade eltariffer
- Motivering: Återger time-of-use som tariffperioder snarare än den otydliga kalken ”användningstid”.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::valet_mode::description`

- Engelska: Activates the valet mode of a vehicle.
- Före: Aktiverar betjäningsläget för ett fordon.
- Efter: Aktiverar parkeringsserviceläget i ett fordon.
- Motivering: Översätter valet mode med en begriplig svensk beskrivning.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::services::valet_mode::name`

- Engelska: Set valet mode
- Före: Sätt läge för betjänt
- Efter: Ställ in parkeringsserviceläge
- Motivering: Ersätter den oidiomatiska ”läge för betjänt”.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

52 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0196-position-24038-24157-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 34 referenser kontrollerades live mot ägarposterna; engelska och svenska matchade. Fullständiga data finns i `2026-11-30-reviewed-core-gap-0196-position-24038-24157-references.json`. De 9 nycklar som saknar aktuell källväg dokumenteras i TMX som `source-path-follow-up`; 8 har tidigare rapportspår. Se `2026-11-30-reviewed-core-gap-0196-position-24038-24157-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell flaggade endast egennamn, identifierare och `{placeholder}`-namn; inga vanliga svenska felstavningar hittades. Tesla Fleet API beskriver Time-of-Use som tariffperioder med köp- och säljpriser, vilket ligger till grund för termen ”tidsdifferentierade eltariffer”.

TMX-verktyget `validate_home_assistant_core_tmx.py` uppdaterades eftersom dess platshållarregex felaktigt behandlade plural-JSON-kategorierna `one` och `other` som runtime-platshållare. Den uppdaterade validatorn godkänner nu posterna och kontrollerar fortfarande riktiga platshållare i deras värden.

## Home Assistant-minne

Kanonisk TMX uppdaterades retroaktivt med alla 120 granskade poster. Den innehåller **62,852 enheter** (61,669 Lokalise-ID och 1,183 äldre källnycklar). Provenance- och platshållarvalidering godkändes. SHA-256: `5708f5bbbb28120f8f9bcc905fb0b66b6cad4d90645051084e5b892497926f71`.

## Framsteg

Nästa position: **24,158**. Återstår av indexets 77,854 nycklar: **53,697**.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Tesla Fleet API: energiproduktens endpunkter och Time-of-Use-tariffer](https://developer.tesla.com/docs/fleet-api/endpoints/energy)
- [Swiss Public Transport-källor](https://github.com/home-assistant/core/tree/{rev}/homeassistant/components/swiss_public_transport)
- [Generic hygrostat och sensor/termer i granskad revision](https://github.com/home-assistant/core/tree/{rev}/homeassistant/components)
