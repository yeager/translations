# Home Assistant Core – granskning 0284

Datum: 2026-12-01 · Lokalise-positioner 34 598–34 717 · Core-källa `45570187c1096169efe67aad1dcf0890aef6f935`

## Kontrollresultat

- 120/120 poster granskade rad för rad. Alla hade tidigare granskningsspår; tidigare rapporter och ögonblicksbilder jämfördes. Källutfall: 74 exakta källmatchningar (inklusive exakta äldre sökvägsmappningar), 37 referenser och 9 poster utan exakt aktuell Core-sökväg.
- Samtliga 37 referensrelationer jämfördes mot liveägare; 37/37 matchar efter korrigering av en äldre S3-referens och två Z-Wave-referensmål. En Z-Wave-ägare utanför intervallet uppdaterades också och lästes tillbaka.
- Åtta rader i det här intervallet ändrades och sparades i Lokalise. Ägarsträngen `component::zwave_js::config::step::configure_addon_user::title` utanför intervallet sparades dessutom för att rätta den delade referensen. Alla nio skrivningar lästes tillbaka med `is_unverified=false`.
- Tomma mål: 0. Pluralposter: 0. Platshållaravvikelser: 0. Alla 120 mål är återlästa och `is_unverified=false`.
- Källvägar utan exakt aktuell matchning gäller tre äldre Z-Wave-fält/flödestexter, fyra äldre S3-texter vars källa ändrats när integrationen gick över till `aws_s3`, Huawei LTE:s äldre batterisensor och ett Samsung TV-felmeddelande som saknar aktuell motsvarighet. De har inte skrivits om på osäker grund.
- Tidigare förslag på S2-nyckelnamn avvisades efter ny granskning: de aktuella formerna `S2-nyckel för åtkomstkontroll`, `Autentiserad S2-nyckel` och `S2-nyckel utan autentisering` är tydligare än de äldre termordningsförslagen. Det äldre migreringsförslaget med ”styrenhet” ersätts av källans nuvarande ”adapter”.
- Historiska Lokalise-TM-par synkroniserades med liveinnehållet: 13 befintliga enheter uppdaterade och 22 nya enheter tillagda. Inga orelaterade poster ändrades. Validering: 64 393 enheter. SHA-256: `353eaf8061a970e6f3e99f8c141934665eb3959faaf9f62e1d21c6a7edcb06d1`.
- `svlang` på svensk måltext: inga anglicismer eller skrivregelfel. Hunspell flaggade endast produktnamn/akronymer och en avsiktlig teknisk sammansättning; kodmarkerat `api -> encryption -> key` exkluderades ur stavningskontrollen. Inga verktygsändringar eller releaser behövdes.
- Nästa råindexposition: **34 718**. Det är en fortsättningsmarkör, inte antal återstående strängar. Core-granskningen är inte färdig.

## Sparade Lokalise-ändringar

### `component::miele::entity::sensor::core_target_temperature::name`
- Före: Kärnmåltemperatur
- Efter: Önskad kärntemperatur
- Kommentar: Ändrat: skiljer önskad kärntemperatur från uppmätt kärntemperatur. Mieles svenska dokumentation använder kärntemperatur.

### `component::ntfy::config_subentries::topic::error::invalid_topic`
- Före: Ogiltigt topic. Endast bokstäver, siffror, understreck eller bindestreck tillåtna.
- Efter: Ogiltigt ämne. Endast bokstäver, siffror, understreck och bindestreck är tillåtna.
- Kommentar: Ändrat: översätter topic som ämne; tydligare bindeord i tillåtna tecken.

### `component::ntfy::config_subentries::topic::step::add_topic::data_description::topic`
- Före: Ange namnet på ämnet som du vill använda för aviseringar. Ämnen är inte alltid lösenordsskyddade, så välj ett namn som är svårt att gissa.
- Efter: Ange namnet på ämnet som du vill använda för aviseringar. Ämnen kan sakna lösenordsskydd, så välj ett namn som är svårt att gissa.
- Kommentar: Ändrat: tydligare försiktighetsråd om att ntfy-ämnen kanske saknar lösenordsskydd.

### `component::s3::config::error::invalid_credentials`
- Före: Denna bucket kan inte nås med den angivna kombinationen av åtkomstnyckel-ID och hemlig åtkomstnyckel.
- Efter: Bucketen kan inte nås med den angivna kombinationen av åtkomstnyckel-ID och hemlig åtkomstnyckel.
- Kommentar: Synkat med den aktuella delade AWS S3-källan efter exakt källmappning.

### `component::samsungtv::exceptions::failed_to_determine_connection_method::message`
- Före: Det gick inte att fastställa anslutningsmetod, se till att enheten är på.
- Efter: Det gick inte att fastställa anslutningsmetoden. Kontrollera att enheten är på.
- Kommentar: Ändrat: delar upp meningsfogningen och gör påslaget till en tydlig uppmaning.

### `component::whirlpool::exceptions::appliances_fetch_failed::message`
- Före: Det gick inte att hämta hushållsapparaterna
- Efter: Det gick inte att hämta apparaterna.
- Kommentar: Ändrat: kortare och naturligare objektsnamn; källan säger appliances utan att kräva hushålls-.

### `component::zwave_js::config::step::configure_addon_reconfigure::description`
- Före: Välj Z-Wave-adaptern
- Efter: Välj din Z-Wave-adapter
- Kommentar: Synkat med den exakta delade referensägaren; ändringen hindrar referensavvikelse.

### `component::zwave_js::config::step::configure_addon_reconfigure::title`
- Före: Ange konfigurationen för Z-Wave JS-appen
- Efter: Ange konfigurationen för Z-Wave JS-appen
- Kommentar: Synkat med den exakta delade referensägaren; Home Assistant kallar numera detta Z-Wave JS-appen.

## Historiska skillnader och TM-avstämning

Alla avvikelser mot den tidigare daterade rapporten kontrollerades. Ämne-termer för ntfy som redan var korrigerade i Lokalise behölls. Tre gamla S2-förslag ersattes inte i Lokalise; i TM lagrades den aktuella, redan befintliga Lokalise-formen. Där den äldre rapporten hade `needs-review`, kontrollerades orden på nytt i teknisk Z-Wave-kontext. Full jämförelse per nyckel finns i `0284-details.json`.

## Uppföljning av saknade eller ändrade källvägar

Nio nycklar saknar exakt aktuell sökväg eller engelskt mål. Fullständiga nycklar och orsaker står i radtabellen och JSON-detaljerna. Fyra S3-nycklar mappades i stället till nuvarande AWS S3-/gemensamma referensmål endast när engelskan matchade exakt.

## Verktyg och terminologi

Svensk ntfy-terminologi använder **ämne** för Topic, i linje med den befintliga HA-termlistan för MQTT topic. Z-Wave JS app-etiketter följer uppdaterad produktbenämning; adapter används i den aktuella migreringskällan. Mieles svenska manualer använder *kärntemperatur*; därför valdes ”Önskad kärntemperatur” för börvärdet. [Mieles svenska dokumentation om kärntemperatur](https://media.miele.com/downloads/1b/8a/02_C7F12828B5531EDF94F967FAAE8E1B8A.pdf#page=133).
