# Home Assistant Core – batch 195 (Lokalise-positioner 23 918–24 037)

Granskningsdatum: 2026-11-30
Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källtext, tidigare rapporter och live-data från Lokalise. 60 poster har direkt källmatchning, 46 är referenser och 14 saknar källväg i aktuell Core-revision. Alla 46 referenser matchar ägarsträngarnas engelska och svenska. 20 poster hade äldre rapportspår; samtliga 14 poster utan aktuell källväg hade tidigare rapporter.

33 textändringar sparades via Lokalise API och lästes tillbaka. De omfattar bland annat felaktig toleransbeskrivning, styrning av generisk termostat/luftfuktare, Automower-scheman, Ecobee reservvärme och äldre pyLoad-feltexter. 30 direktmatchade värden verifierades och lämnades oförändrade. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0. Refererade inställningsfält uppdaterades automatiskt när ägarsträngarna ändrades och verifierades live mot ägarna.

Reviewed-flaggan lämnades orörd eftersom kontot saknar granskningsbehörighet (`review: 0`), vilket användaren bekräftade. Ingen begäran om flaggändring gjordes. Se `{name}-review-flag-blocked.json`.

## Sparade ändringar

### `component::ecobee::entity::switch::aux_heat_only::name`

- Engelska: Auxiliary heat only
- Före: Endast extravärme
- Efter: Enbart reservvärme
- Motivering: Auxiliary heat är värmepumpens reservvärme; ”extravärme” är otydligt.
- Status: sparad och återläst via Lokalise API.

### `component::ecobee::issues::migrate_aux_heat::fix_flow::step::confirm::description`

- Engelska: The ecobee `set_aux_heat` action has been migrated. A new `aux_heat_only` switch entity is available for each thermostat that supports a Heat Pump.

Update any automations to use the new `aux_heat_only` switch entity. When this is done, fix this issue and restart Home Assistant.
- Före: Ecobees åtgärd `set_aux_heat` har migrerats. En ny `aux_heat_only`-brytarentitet är tillgänglig för varje termostat som stöder en värmepump.

Uppdatera alla automatiseringar för att använda den nya `aux_heat_only`-brytarentiteten. När detta är gjort, åtgärda detta problem och starta om Home Assistant.
- Efter: Åtgärden `set_aux_heat` i ecobee har ersatts. Det finns nu en ny brytarentitet `aux_heat_only` för varje termostat som stöder en värmepump.

Uppdatera automatiseringarna så att de använder den nya brytarentiteten `aux_heat_only`. När det är klart åtgärdar du problemet och startar om Home Assistant.
- Motivering: Rättar den oidiomatiska konstruktionen ”har migrerats” och gör åtgärdsstegen mer direkta.
- Status: sparad och återläst via Lokalise API.

### `component::ecobee::issues::migrate_aux_heat::fix_flow::step::confirm::title`

- Engelska: Disable legacy ecobee set_aux_heat action
- Före: Inaktivera äldre Ecobee set_aux_heat-åtgärd
- Efter: Inaktivera den gamla ecobee-åtgärden `set_aux_heat`
- Motivering: Gör det tydligt att åtgärden är den äldre varianten och formaterar identifieraren som kod.
- Status: sparad och återläst via Lokalise API.

### `component::ecobee::issues::migrate_aux_heat::title`

- Engelska: Migration of ecobee set_aux_heat action
- Före: Migrering av Ecobee set_aux_heat-åtgärd
- Efter: Flytta ecobee-åtgärden `set_aux_heat`
- Motivering: Gör rubriken idiomatisk och formaterar identifieraren som kod.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data::ac_mode`

- Engelska: Cooling mode
- Före: Kylningsläge
- Efter: Kylläge
- Motivering: Använder etablerad svensk term för läget där termostaten styr kylning.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data::cold_tolerance`

- Engelska: Cold tolerance
- Före: Kyltolerans
- Efter: Tolerans för låg temperatur
- Motivering: Gör tydligt att toleransen gäller när temperaturen ligger under börvärdet.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data::hot_tolerance`

- Engelska: Hot tolerance
- Före: Värmetolerans
- Efter: Tolerans för hög temperatur
- Motivering: Gör tydligt att toleransen gäller när temperaturen ligger över börvärdet.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::ac_mode`

- Engelska: Set the actuator specified to be treated as a cooling device instead of a heating device.
- Före: Ställ in ställdonet så att det behandlas som en kylanordning i stället för en värmeanordning.
- Efter: Ställ in om ställdonet ska användas för kylning i stället för uppvärmning.
- Motivering: Kortar ner den oidiomatiska formuleringen och bevarar valet mellan kyla och värme.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::cold_tolerance`

- Engelska: Minimum amount of difference between the temperature read by the temperature sensor the target temperature that must change prior to being switched on. For example, if the target temperature is 25 and the tolerance is 0.5 the heater will start when the sensor goes below 24.5.
- Före: Minsta skillnad mellan den temperatur som avläses av temperaturgivaren och den måltemperatur som måste ändras innan den slås på. Om måltemperaturen t.ex. är 25 och toleransen är 0,5 kommer värmaren att starta när givaren går under 24,5.
- Efter: Ställ in hur långt temperaturen får sjunka under måltemperaturen innan termostaten slår på värmaren. Om måltemperaturen till exempel är 25 och toleransen är 0,5 startar värmaren när temperaturen sjunker under 24,5.
- Motivering: Rättar källtextens grammatiskt trasiga beskrivning och tydliggör skillnaden mellan måltemperatur och tolerans.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::heater`

- Engelska: Switch entity used to cool or heat depending on A/C mode.
- Före: Brytarentitet som används för att kyla eller värma beroende på AC-läge.
- Efter: Brytarentitet som används för kylning eller uppvärmning beroende på driftläge.
- Motivering: Gör switch entity idiomatiskt och undviker den engelskpåverkade förkortningen AC.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::hot_tolerance`

- Engelska: Minimum amount of difference between the temperature read by the temperature sensor the target temperature that must change prior to being switched off. For example, if the target temperature is 25 and the tolerance is 0.5 the heater will stop when the sensor equals or goes above 25.5.
- Före: Minsta skillnad mellan den temperatur som avläses av temperaturgivaren och måltemperaturen som måste ändras innan den stängs av. Om måltemperaturen t.ex. är 25 och toleransen är 0,5 kommer värmaren att stanna när givaren är lika med eller överstiger 25,5.
- Efter: Ställ in hur långt temperaturen får stiga över måltemperaturen innan termostaten stänger av värmaren. Om måltemperaturen till exempel är 25 och toleransen är 0,5 stannar värmaren när temperaturen når eller överstiger 25,5.
- Motivering: Rättar källtextens grammatiskt trasiga beskrivning och tydliggör avstängningsgränsen.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::min_cycle_duration`

- Engelska: Once switched on, the minimum amount of time that must elapse before it may be switched off.
- Före: Den kortaste tid efter att enheten har slagits på innan den får stängas av.
- Efter: Ange hur länge brytaren minst måste vara i samma läge innan den får slås av eller på igen.
- Motivering: Klargör vad den minsta drifttiden begränsar.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::data_description::target_sensor`

- Engelska: Temperature sensor that reflects the current temperature.
- Före: Temperatursensor som återspeglar den aktuella temperaturen.
- Efter: Temperatursensor som visar den aktuella temperaturen.
- Motivering: Ersätter den abstrakta kalken ”återspeglar”.
- Status: sparad och återläst via Lokalise API.

### `component::generic_thermostat::config::step::user::title`

- Engelska: Create generic thermostat
- Före: Skapa generisk termostat
- Efter: Skapa en generisk termostat
- Motivering: Rättar den saknade artikeln i svenska instruktioner.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::selector::override_modes::options::mow`

- Engelska: Mow
- Före: Klipp
- Efter: Klipp gräset
- Motivering: Gör åtgärdsvalet tydligt.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::services::override_schedule::description`

- Engelska: Lets the mower either mow or park for a given duration, overriding all schedules.
- Före: Låter gräsklipparen antingen klippa eller parkera under en viss tid och åsidosätter alla scheman.
- Efter: Låter gräsklipparen klippa eller stå parkerad under en viss tid, oavsett scheman.
- Motivering: Gör servicebeskrivningen naturligare och tydliggör att scheman åsidosätts.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::services::override_schedule::fields::duration::description`

- Engelska: Minimum: 1 minute, maximum: 42 days.
- Före: Minimum: 1 minut, högst: 42 dagar, sekunder kommer att ignoreras.
- Efter: Minst 1 minut, högst 42 dagar.
- Motivering: Tar bort det föråldrade tillägget om att sekunder ignoreras, som saknas i aktuell källtext.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::services::override_schedule::fields::override_mode::description`

- Engelska: With which action the schedule should be overridden.
- Före: Med vilken åtgärd ska schemat åsidosättas.
- Efter: Åtgärden som ska åsidosätta schemat.
- Motivering: Gör fältbeskrivningen idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::services::override_schedule::fields::override_mode::name`

- Engelska: Override mode
- Före: Åsidosätt läge
- Efter: Åtgärd för åsidosättning
- Motivering: Gör fältnamnet begripligt på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::husqvarna_automower::services::override_schedule::name`

- Engelska: Override schedule
- Före: Åsidosätt schema
- Efter: Åsidosätt schemat
- Motivering: Rättar bestämd form i tjänstens namn.
- Status: sparad och återläst via Lokalise API.

### `component::islamic_prayer_times::selector::calculation_method::options::jordan`

- Engelska: Ministry of Awqaf, Islamic Affairs and Holy Places, Jordan
- Före: Ministeriet för Awqaf, islamiska frågor och heliga platser, Jordanien
- Efter: Jordaniens ministerium för religiösa stiftelser, islamiska frågor och heliga platser
- Motivering: Återger Awqaf som religiösa stiftelser och placerar landet idiomatiskt.
- Status: sparad och återläst via Lokalise API.

### `component::islamic_prayer_times::selector::calculation_method::options::kemenag`

- Engelska: Kementerian Agama Republik Indonesia
- Före: Kementerian Agama Republiken Indonesien
- Efter: Indonesiens religionsministerium (Kementerian Agama Republik Indonesia)
- Motivering: Rättar den grammatiskt felaktiga ”Kementerian Agama Republiken Indonesien” och bevarar det officiella indonesiska namnet.
- Status: sparad och återläst via Lokalise API.

### `component::fronius::config::step::reconfigure::description`

- Engelska: Update your configuration information for {device}.
- Före: Uppdatera din konfigurationsinformation för {device}.
- Efter: Uppdatera konfigurationen för {device}.
- Motivering: Rättar den onödigt långa ”konfigurationsinformation”.
- Status: sparad och återläst via Lokalise API.

### `component::pyload::issues::deprecated_yaml_import_issue_cannot_connect::description`

- Engelska: Configuring pyLoad using YAML is being removed but there was a connection error when trying to import the YAML configuration.

Please verify that you have a stable internet connection and restart Home Assistant to try again or remove the pyLoad YAML configuration from your configuration.yaml file and continue to [set up the integration]({url}) manually.
- Före: Konfigurering av pyLoad med hjälp av YAML håller på att tas bort, men det uppstod ett anslutningsfel vid försök att importera YAML-konfigurationen.

Kontrollera att du har en stabil internetanslutning och starta om Home Assistant för att försöka igen eller ta bort pyLoad YAML-konfigurationen från din configuration.yaml-fil och fortsätt till [konfigurera integrationen]({url}) manuellt.
- Efter: YAML-konfiguration av pyLoad fasas ut, men ett anslutningsfel uppstod när konfigurationen skulle importeras.

Kontrollera att du har en stabil internetanslutning. Starta om Home Assistant och försök igen. Du kan också ta bort pyLoad-konfigurationen ur filen configuration.yaml och [konfigurera integrationen manuellt]({url}).
- Motivering: Rättar ordställning och länkmening och delar upp långa instruktionen.
- Status: sparad och återläst via Lokalise API.

### `component::pyload::issues::deprecated_yaml_import_issue_invalid_auth::description`

- Engelska: Configuring pyLoad using YAML is being removed but there was an authentication error when trying to import the YAML configuration.

Correct the YAML configuration and restart Home Assistant to try again or remove the pyLoad YAML configuration from your configuration.yaml file and continue to [set up the integration]({url}) manually.
- Före: Konfigurering av pyLoad med hjälp av YAML håller på att tas bort, men det uppstod ett autentiseringsfel vid försök att importera YAML-konfigurationen.

Korrigera YAML-konfigurationen och starta om Home Assistant för att försöka igen eller ta bort pyLoad YAML-konfigurationen från din configuration.yaml-fil och fortsätt till [konfigurera integrationen]({url}) manuellt.
- Efter: YAML-konfiguration av pyLoad fasas ut, men ett autentiseringsfel uppstod när konfigurationen skulle importeras.

Rätta YAML-konfigurationen och starta om Home Assistant. Försök igen eller ta bort pyLoad-konfigurationen ur filen configuration.yaml och [konfigurera integrationen manuellt]({url}).
- Motivering: Rättar ordställning och länkens grammatik och gör instruktionen tydligare.
- Status: sparad och återläst via Lokalise API.

### `component::pyload::issues::deprecated_yaml_import_issue_unknown::description`

- Engelska: Configuring pyLoad using YAML is being removed but there was an unknown error when trying to import the YAML configuration.

Ensure the YAML configuration is correct and restart Home Assistant to try again or remove the pyLoad YAML configuration from your configuration.yaml file and continue to [set up the integration]({url}) manually.
- Före: Konfigurering av pyLoad med hjälp av YAML håller på att tas bort, men det uppstod ett okänt fel vid försök att importera YAML-konfigurationen.

Se till att YAML-konfigurationen är korrekt och starta om Home Assistant för att försöka igen eller ta bort pyLoad YAML-konfigurationen från din configuration.yaml-fil och fortsätt till [konfigurera integrationen]({url}) manuellt.
- Efter: YAML-konfiguration av pyLoad fasas ut, men ett okänt fel uppstod när konfigurationen skulle importeras.

Kontrollera att YAML-konfigurationen är korrekt och starta om Home Assistant. Försök igen eller ta bort pyLoad-konfigurationen ur filen configuration.yaml och [konfigurera integrationen manuellt]({url}).
- Motivering: Rättar ordställning och länkens grammatik och gör instruktionen tydligare.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data::dry_tolerance`

- Engelska: Dry tolerance
- Före: Torrtolerans
- Efter: Tolerans för låg luftfuktighet
- Motivering: Gör tydligt att toleransen gäller när luftfuktigheten ligger under målvärdet.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data::wet_tolerance`

- Engelska: Wet tolerance
- Före: Våttolerans
- Efter: Tolerans för hög luftfuktighet
- Motivering: Gör tydligt att toleransen gäller när luftfuktigheten ligger över målvärdet.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data_description::dry_tolerance`

- Engelska: The minimum amount of difference between the humidity read by the sensor specified in the target sensor option and the target humidity that must change prior to being switched on.
- Före: Den minsta skillnaden mellan den fuktighet som avläses av den sensor som anges i alternativet för målsensor och målfuktigheten som måste ändras innan den slås på.
- Efter: Minsta skillnad mellan uppmätt luftfuktighet och målfuktighet innan brytaren slås på.
- Motivering: Rättar källtextens grammatiskt trasiga formulering och beskriver toleransen kort.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data_description::humidifier`

- Engelska: Humidifier or dehumidifier switch; must be a toggle device.
- Före: Luftfuktar- eller avfuktarbrytare; Måste vara en växlingsenhet.
- Efter: Brytare för luftfuktare eller avfuktare. Den måste kunna slås på och av.
- Motivering: Ersätter ”växlingsenhet” med en tydlig beskrivning av vilken typ av brytare som krävs.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data_description::min_cycle_duration`

- Engelska: Set a minimum duration for which the specified switch must remain in its current state before it can be toggled off or on.
- Före: Ställ in en minsta tid som den brytare som anges i alternativet för luftfuktare måste vara i sitt aktuella läge innan den kan slås av eller på.
- Efter: Ange hur länge den valda brytaren minst måste vara i samma läge innan den får slås av eller på igen.
- Motivering: Gör instruktionen idiomatisk och täcker både luftfuktare och avfuktare.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::data_description::wet_tolerance`

- Engelska: The minimum amount of difference between the humidity read by the sensor specified in the target sensor option and the target humidity that must change prior to being switched off.
- Före: Den minsta skillnaden mellan den fuktighet som avläses av den sensor som anges i alternativet för målsensor och målfuktigheten som måste ändras innan den stängs av.
- Efter: Minsta skillnad mellan uppmätt luftfuktighet och målfuktighet innan brytaren stängs av.
- Motivering: Rättar källtextens grammatiskt trasiga formulering och beskriver toleransen kort.
- Status: sparad och återläst via Lokalise API.

### `component::generic_hygrostat::config::step::user::description`

- Engelska: Create a humidifier entity that controls the humidity via a switch and sensor.
- Före: Skapa en luftfuktar-entitet som styr luftfuktigheten via en brytare och en sensor.
- Efter: Skapa en entitet för luftfuktare som reglerar luftfuktigheten med en brytare och en sensor.
- Motivering: Rättar bindestrecket och gör instruktionen idiomatisk.
- Status: sparad och återläst via Lokalise API.

## Oförändrade direktmatchningar

30 poster verifierades mot aktuell källtext och lämnades oförändrade. Fullständig lista finns i `2026-11-30-reviewed-core-gap-0195-position-23918-24037-reviewed-no-change.json`.

## Referenser och saknade källvägar

Alla 46 referenser kontrollerades live mot ägarposterna; engelska och svenska matchade. Fullständiga data finns i `2026-11-30-reviewed-core-gap-0195-position-23918-24037-references.json`. De 14 nycklar som saknar aktuell källväg dokumenteras i TMX som `source-path-follow-up`. PyLoad-feltexter rättades ändå mot den sparade källsträngen och lästes tillbaka; deras saknade källväg kvarstår som uppföljning. Alla saknade källvägar har tidigare rapportspår. Se `2026-11-30-reviewed-core-gap-0195-position-23918-24037-source-absent.json`.

## Terminologi och verktyg

`svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga träffar. Hunspell flaggade bara identifierare och egennamn (ecobee, Kementerian Agama, pyLoad); inga vanliga svenska felstavningar hittades. Thermostat- och hygrostat-beskrivningarna jämfördes med aktuell implementering, som bekräftar toleransgränserna och den minsta tiden mellan brytarlägen.

## Home Assistant-minne

Kanonisk TMX uppdaterades med alla 120 granskade poster. Den innehåller **62,745 enheter** (61,562 Lokalise-ID och 1,183 äldre källnycklar). Provenancevalidering godkändes. SHA-256: `a0300fc407235f6522aab2c1c7d93b01cd80fe4da622a40df689855b79af3f27`.

## Framsteg

Nästa position: **24,038**. Återstår av indexets 77,854 nycklar: **53,817**.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components)
- [Generic thermostat source](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/generic_thermostat/climate.py)
- [Generic hygrostat implementation](https://github.com/home-assistant/core/blob/{rev}/homeassistant/components/generic_hygrostat/humidifier.py)
- [Jordanian Ministry of Awqaf, official title](https://gbd.gov.jo/uploads/files/gbd/law-min/2025/en/3302.pdf)
