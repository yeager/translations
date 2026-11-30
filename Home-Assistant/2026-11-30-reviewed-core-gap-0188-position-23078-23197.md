# Home Assistant Core – batch 188 (Lokalise-positioner 23 078–23 197)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Home Assistant Core-källtext, tidigare rapporter, Lokalise-värden och referensägare. 85 poster har aktuell källmatchning, 23 är referenser och 12 saknar källväg i revisionen. Samtliga 23 referenser matchar ägarens aktuella engelska och svenska värde. Alla 12 saknade källvägar har tidigare rapportspår; inga nya saknade strängar hittades. 13 rader hade äldre rapporter och kontrollerades mot live-data.

30 ändringar sparades och lästes tillbaka via Lokalise API. 55 direkta värden verifierades oförändrade och 23 referenser verifierades mot ägarna. Tomma mål: 0; pluralposter: 0; platshållaravvikelser: 0. `svlang skrivregler --enable-interpunktion` godkände alla granskade mål.

## Sparade ändringar

### `component::teslemetry::entity::binary_sensor::vehicle_state_fd_window::name`

- Engelska: Front driver window
- Före: Fönster vänster fram
- Efter: Vänster främre fönster
- Kommentar: Gör positionsangivelsen naturlig och konsekvent med höger sida.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::vehicle_state_fp_window::name`

- Engelska: Front passenger window
- Före: Fönster höger fram
- Efter: Höger främre fönster
- Kommentar: Gör positionsangivelsen naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::vehicle_state_rd_window::name`

- Engelska: Rear driver window
- Före: Fönster vänster bak
- Efter: Vänster bakre fönster
- Kommentar: Gör positionsangivelsen naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::binary_sensor::vehicle_state_rp_window::name`

- Engelska: Rear passenger window
- Före: Fönster höger bak
- Efter: Höger bakre fönster
- Kommentar: Gör positionsangivelsen naturlig.
- Status: sparad och återläst via Lokalise API.

### `component::daikin::entity::switch::toggle::name`

- Engelska: Power
- Före: På/Av
- Efter: På/av
- Kommentar: Använder svensk gemen efter snedstreck.
- Status: sparad och återläst via Lokalise API.

### `component::ecovacs::entity::button::reset_lifespan_round_mop::name`

- Engelska: Reset round mop lifespan
- Före: Återställ livslängd för rund mopp
- Efter: Återställ livslängden för den runda moppen
- Kommentar: Rättar den oidiomatiska, obestämda svenska nominalfrasen.
- Status: sparad och återläst via Lokalise API.

### `component::ecovacs::entity::sensor::lifespan_round_mop::name`

- Engelska: Round mop lifespan
- Före: Livslängd för rund mopp
- Efter: Livslängd för den runda moppen
- Kommentar: Rättar den oidiomatiska, obestämda svenska nominalfrasen.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::cover::charge_state_charge_port_door_open::name`

- Engelska: Charge port door
- Före: Lucka till laddkontakt
- Efter: Laddlucka
- Kommentar: Etablerad och tydlig svensk term för bilens laddningsportlucka.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::cover::vehicle_state_rt::name`

- Engelska: Trunk
- Före: Bagage
- Efter: Bagagelucka
- Kommentar: Cover-entiteten öppnar och stänger bagageutrymmet; ”bagage” anger inte själva luckan.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::cover::windows::name`

- Engelska: Vent windows
- Före: Fönster
- Efter: Fönstervädring
- Kommentar: Entiteten öppnar bilrutorna på vädringsläge; ”fönster” utelämnar funktionen.
- Status: sparad och återläst via Lokalise API.

### `component::jewish_calendar::options::step::init::data::candle_lighting_minutes_before_sunset`

- Engelska: Minutes before sunset for candle lighting
- Före: Minuter före solnedgången för att tända levande ljus
- Efter: Minuter före solnedgången för att tända sabbatsljusen
- Kommentar: Tydliggör att inställningen gäller sabbatsljus, inte allmän belysning.
- Status: sparad och återläst via Lokalise API.

### `component::jewish_calendar::options::step::init::data_description::candle_lighting_minutes_before_sunset`

- Engelska: Defaults to 18 minutes. In Israel you probably want to use 20/30/40 depending on your location. Outside of Israel you probably want to use 18/24.
- Före: Standardvärdet är 18 minuter. I Israel vill du förmodligen använda 20/30/40 beroende på var du befinner dig. Utanför Israel vill du förmodligen använda 18/24.
- Efter: Standardvärdet är 18 minuter. I Israel används ofta 20, 30 eller 40 minuter beroende på plats. Utanför Israel används ofta 18 eller 24 minuter.
- Kommentar: Gör rekommendationen idiomatisk och tydlig utan att ändra intervallen.
- Status: sparad och återläst via Lokalise API.

### `component::jewish_calendar::options::step::init::data_description::havdalah_minutes_after_sunset`

- Engelska: Setting this to 0 means 36 minutes as fixed degrees (8.5°) will be used instead
- Före: Om du ställer in detta på 0 betyder det 36 minuter eftersom fasta grader (8,5°) kommer att användas istället
- Efter: Om du anger 0 används i stället en fast vinkel på 8,5°, motsvarande 36 minuter.
- Kommentar: Rättar orsakssambandet och förklarar hur vinkeln motsvarar tiden.
- Status: sparad och återläst via Lokalise API.

### `component::teslemetry::entity::number::charge_state_charge_limit_soc::name`

- Engelska: Charge limit
- Före: Gräns för laddning
- Efter: Laddningsgräns
- Kommentar: Naturligare svensk sammansättning för inställningens namn.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::issue_addon_detached_addon_missing::description`

- Engelska: Repository for app {addon} is missing. This means it will not get updates, and backups may not be restored correctly as the Home Assistant Supervisor may not be able to build/download the resources required.

Please check the [app's documentation]({addon_url}) for installation instructions and add the repository to the store.
- Före: Arkivet för appen {addon} saknas. Detta innebär att det inte kommer att få uppdateringar och att säkerhetskopior kanske inte återställs korrekt eftersom Supervisor kanske inte kan bygga/ladda ner de resurser som krävs.

Kontrollera [appens dokumentation]({addon_url}) för installationsinstruktioner och lägg till arkivet i butiken.
- Efter: Arkivet för appen {addon} saknas. Det innebär att appen inte får uppdateringar och att säkerhetskopior kanske inte kan återställas korrekt, eftersom Home Assistant Supervisor kanske inte kan skapa eller hämta de resurser som krävs.

Kontrollera [dokumentationen för appen]({addon_url}) för installationsanvisningar och lägg till arkivet i butiken.
- Kommentar: Rättar pronomenreferensen, bevarar produktnamnet Home Assistant Supervisor och gör meningen mer idiomatisk.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::issue_addon_detached_addon_missing::title`

- Engelska: Missing repository for an installed app
- Före: Saknar arkiv för ett installerad app
- Efter: Arkivet för en installerad app saknas
- Kommentar: Rättar kongruensfelet ”ett installerad app”.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::issue_addon_detached_addon_removed::fix_flow::step::addon_execute_remove::description`

- Engelska: App {addon} has been removed from the repository it was installed from. This means it will not get updates, and backups may not be restored correctly as the Home Assistant Supervisor may not be able to build/download the resources required.

Selecting **Submit** will uninstall the app and permanently delete everything in its private data folder, including any databases, credentials and other internal state it kept there. Create a [backup]({backup_url}) first if you might need that data later.

Alternatively, you can check [Home Assistant help]({help_url}) and the [community forum]({community_url}) for alternatives to migrate to.
- Före: Appen {addon} har tagits bort från det arkiv det installerades från. Detta innebär att det inte kommer att få uppdateringar och att säkerhetskopior kanske inte återställs korrekt eftersom övervakaren kanske inte kan bygga/ladda ner de resurser som krävs.

Om du väljer **Bekräfta** avinstalleras denna app och allt i dess privata datamapp raderas permanent, inklusive alla databaser, inloggningsuppgifter och andra interna tillstånd som lagras där. Skapa en [säkerhetskopia]({backup_url}) först om du kan behöva den informationen senare.

Alternativt kan du kontrollera [Home Assistant hjälp]({help_url}) och [community forum]({community_url}) för alternativ att migrera till.
- Efter: Appen {addon} har tagits bort från arkivet där den installerades. Det innebär att den inte längre får uppdateringar och att säkerhetskopior kanske inte kan återställas korrekt, eftersom Home Assistant Supervisor kanske inte kan skapa eller hämta de resurser som krävs.

Om du väljer **Bekräfta** avinstalleras appen och allt i dess privata datamapp raderas permanent, inklusive databaser, inloggningsuppgifter och annat internt tillstånd som lagras där. Skapa en [säkerhetskopia]({backup_url}) först om du kan behöva informationen senare.

Alternativt kan du läsa [hjälpavsnittet i Home Assistant]({help_url}) och [Home Assistants communityforum]({community_url}) om möjliga sätt att migrera till en annan lösning.
- Kommentar: Bevarar Home Assistant Supervisor, rättar antecedent och idiom, och översätter de engelska fraserna Home Assistant help och community forum.
- Status: sparad och återläst via Lokalise API.

### `component::hassio::issues::issue_addon_detached_addon_removed::title`

- Engelska: Installed app has been removed from repository
- Före: Installerad app har tagits bort från arkivet
- Efter: En installerad app har tagits bort från arkivet
- Kommentar: Gör rubriken fullständig och naturlig på svenska.
- Status: sparad och återläst via Lokalise API.

### `component::thethingsnetwork::config::step::reauth_confirm::description`

- Engelska: The Things Network application could not be connected.

Please check your credentials.
- Före: Applikationen Things Network kunde inte anslutas. 

 Kontrollera dina referenser.
- Efter: Det gick inte att ansluta till applikationen i The Things Network.

Kontrollera dina inloggningsuppgifter.
- Kommentar: Rättar ordföljden och översätter credentials med rätt betydelse.
- Status: sparad och återläst via Lokalise API.

### `component::thethingsnetwork::config::step::user::description`

- Engelska: Enter the API hostname, application ID and API key to read device data from The Things Network Storage Integration.

[Read the instructions]({instructions_url}) on how to register your application and create an API key.
- Före: Ange API-värdnamn, app-ID och API-nyckel som ska användas med Home Assistant.

[Läs instruktionerna]({instructions_url}) om hur du registrerar din applikation och skapar en API-nyckel.
- Efter: Ange API-värdnamn, applikations-ID och API-nyckel för att läsa enhetsdata från The Things Network Storage-integrationen.

[Läs instruktionerna]({instructions_url}) om hur du registrerar din applikation och skapar en API-nyckel.
- Kommentar: Bevarar den specifika The Things Network Storage-integrationen som utelämnades i den befintliga översättningen.
- Status: sparad och återläst via Lokalise API.

### `component::thethingsnetwork::config::step::user::title`

- Engelska: Connect to The Things Network Cloud Storage
- Före: Anslut till The Things Network v3
- Efter: Anslut till The Things Network Cloud Storage
- Kommentar: Översätter inte om källans tjänstenamn till ”v3”, som inte står i källtexten.
- Status: sparad och återläst via Lokalise API.

### `component::google_generative_ai_conversation::config::step::api::description`

- Engelska: Get your API key from [here]({api_key_url}).
- Före: Hämta din API-nyckel från [här]({api_key_url}).
- Efter: Hämta din API-nyckel [här]({api_key_url}).
- Kommentar: Rättar länkfrasens ordföljd.
- Status: sparad och återläst via Lokalise API.

### `component::google_generative_ai_conversation::config::step::reauth_confirm::description`

- Engelska: Your current API key: {api_key} is no longer valid. Please enter a new valid API key.
- Före: Din nuvarande API-nyckel {api_key} är inte längre giltig. Ange en ny giltig API-nyckel.
- Efter: Din nuvarande API-nyckel: {api_key} är inte längre giltig. Ange en ny giltig API-nyckel.
- Kommentar: Återställer skiljetecknet efter fältetiketten och bevarar platshållaren.
- Status: sparad och återläst via Lokalise API.

### `component::tailscale::entity::binary_sensor::key_expiry_disabled::name`

- Engelska: Key expiry disabled
- Före: Nyckelns förfallodatum har inaktiverats
- Efter: Nyckeln upphör inte att gälla
- Kommentar: ”Key expiry disabled” betyder att nyckeln inte har något utgångsdatum, inte att ett datum har inaktiverats.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrbler::name`

- Engelska: 5G block error rate
- Före: 5G block felfrekvens
- Efter: 5G-blockfelsfrekvens
- Kommentar: Rättar sammansättningen för block error rate.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrdlbandwidth::name`

- Engelska: 5G downlink bandwidth
- Före: 5G-nedlänk bandbredd
- Efter: Bandbredd för 5G-nedlänk
- Kommentar: Rättar ordföljden och gör namnet tydligt utan en onaturlig sammansättning.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrdlmcs::name`

- Engelska: 5G downlink MCS
- Före: 5G-nedlänk MCS
- Efter: MCS för 5G-nedlänken
- Kommentar: Rättar ordföljden utan att översätta den standardiserade förkortningen MCS.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrrank::name`

- Engelska: 5G rank
- Före: 5G-ranking
- Efter: 5G-rang
- Kommentar: ”Ranking” betyder rangordning; källan avser radioteknisk rank.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrulbandwidth::name`

- Engelska: 5G uplink bandwidth
- Före: 5G-upplänk bandbredd
- Efter: Bandbredd för 5G-upplänk
- Kommentar: Rättar ordföljden och gör namnet tydligt utan en onaturlig sammansättning.
- Status: sparad och återläst via Lokalise API.

### `component::huawei_lte::entity::sensor::nrulmcs::name`

- Engelska: 5G uplink MCS
- Före: 5G-upplänk MCS
- Efter: MCS för 5G-upplänken
- Kommentar: Rättar ordföljden utan att översätta den standardiserade förkortningen MCS.
- Status: sparad och återläst via Lokalise API.

## Osäkra terminologifall

Två Ecovacs-nycklar behöll sina befintliga Lokalise-värden efter live-återläsning. Den specifika betydelsen av ”unit care” gick inte att fastställa i aktuell HA-källkod eller tillverkarunderlag. Ingen ersättning föreslogs. TMX-posterna har en `review-note` som markerar uppföljningen.

- `component::ecovacs::entity::button::reset_lifespan_unit_care::name`: ”Återställ livslängd för enhetsvård”
- `component::ecovacs::entity::sensor::lifespan_unit_care::name`: ”Livslängd för enhetsvård”

## Källuppföljning

OpenWeatherMap-nyckeln `component::openweathermap::issues::deprecated_v25::fix_flow::step::migrate::description` säger fortfarande att API v2.5 ”will be closed in June 2024”. Det datumet är föråldrat per 2026-11-30. Svenskan följer källtexten och ändrades inte. Ämnet har tidigare rapporterats; se befintliga [Home Assistant Core #115714](https://github.com/home-assistant/core/issues/115714) och [#123946](https://github.com/home-assistant/core/issues/123946). Ingen dubblettrapport skapades.

## Referenser och saknade källvägar

Ägar-matchningar för alla 23 referenskanter finns i `2026-11-30-reviewed-core-gap-0188-position-23078-23197-references.json`. Fullständiga nycklar och historiska rapporthänvisningar för de 12 källvägar som saknas finns i `2026-11-30-reviewed-core-gap-0188-position-23078-23197-source-absent.json`. Inga tidigare uppföljningar hoppades över.

## Verktyg

`svlang` hittade inga skrivregelfel. Hunspell-sv flaggade bara kodplatshållare och namn/akronymer (Home Assistant, The Things Network, Storage och MCS), inte vanlig svensk löptext. Den tidigare verifierade verktygsuppdateringen omfattar *inod* och böjningar (`a40f8ec`) samt *blockfelsfrekvens* och sammansättningar (`5eeeff9`); båda lexikonen accepterade formerna och 21 enhetstester passerade. Inga nya dictionary-poster behövdes i denna batch.

## Home Assistant-minne

Kanonisk TMX innehåller 108 live-verifierade poster från denna batch och totalt **61 958 enheter**. Format- och innehållsvalidering godkändes: 60 775 Lokalise-ID och 1 183 äldre källnycklar. SHA-256: `9f9a47217159215f51dc99e0b4b2e92ea17a8e7b74323ffa797c96c4430ab49f`. Identiska kopior sparas i `yeager/swedish-tm` och `yeager/translations`.

## Uppdatering av Lokalise-nyckellistan

En ny API-avläsning visade fyra nycklar som tillkommit efter den tidigare ögonblicksbilden. Ordningen verifierades mot API:ts sista sida; nycklarna lades till på positionerna 77 851–77 854 och granskades separat. Den aktuella listan innehåller 77 854 nycklar. Se `2026-11-30-lokalise-index-refresh-and-source-sync.md`.

## Framsteg

Nästa position: **23 198**. Återstår enligt indexräkningen: **54 657 positioner**. Core-granskningen pågår.

## Källor

- [Home Assistant Core, granskad revision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components)
- [Lokalise API: uppdatera en översättning](https://developers.lokalise.com/reference/update-a-translation-1)
