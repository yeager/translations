# Lokalise: 42 poster utan svensk text i filterresultatet

Kontrollerad 2026-12-02 mot Home Assistant Core `dev` `868dc22499588e431ccde2abd2a56cd4ae1086f8` och Lokalise API. Detta är en avgränsad avstämning av filterresultatet, inte en ersättning för den fullständiga Core-täckningsauditen.

## Sammanfattning

- 42 av de synliga posterna hade tom svensk text. Liveavstämning mot aktuell Core-källa identifierade 18 aktiva nycklar och 24 nycklar som saknas i aktuell Core-källa.
- Alla 18 aktiva strängar har nu svensk text sparad i Lokalise och GET-läst tillbaka. Befintlig text var tom i samtliga fall. `is_unverified=false` verifierades också via API.
- De 24 källfrånvarande nycklarna lämnades orörda: deras aktuella källtext saknas i Core och ska inte fyllas med gissningar. Flera har tomma pluralobjekt (`one`/`other`). Följ upp om nycklarna återkommer i källan.
- I samma filterresultat fanns 10 poster där engelsk källtext saknades men svensk text redan fanns; de är inte tomma svenska mål och ingick inte bland de 42 raderna nedan.

## Aktiva Core-nycklar: granskning och sparat resultat

### 1. `component::vicare::entity::sensor::burner_stops_undervoltage::name`

- Källa: `Burner stops by undervoltage`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid underspänning
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 2. `component::vicare::entity::sensor::burner_stops_temperature_monitor_ionization_comparison::name`

- Källa: `Burner stops by ionization comparison`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid jämförelse mellan temperatursensor och jonisering
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Betydelsen av ViCare-kategorin ”ionization comparison” behöver bekräftas mot leverantörens exakta felkod.

### 3. `component::vicare::entity::sensor::burner_stops_temperature_monitor::name`

- Källa: `Burner stops by temperature monitor`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid temperaturövervakning
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 4. `component::vicare::entity::sensor::burner_stops_stabilisation_process::name`

- Källa: `Burner stops by stabilization process`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp under stabiliseringsprocessen
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 5. `component::vicare::entity::sensor::burner_stops_safety_time::name`

- Källa: `Burner stops by safety time`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp när säkerhetstiden löper ut
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Tolkningen stöds av Viessmanns manualer: flamma måste bildas inom säkerhetstiden.

### 6. `component::vicare::entity::sensor::burner_stops_safety_shutdown_error_shutdown::name`

- Källa: `Burner stops by error shutdown`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid felutlöst avstängning
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Exakt skillnad mot ”safety shutdown” är inte tydlig i källan; kontrollera ViCare-kodens betydelse.

### 7. `component::vicare::entity::sensor::burner_stops_safety_shutdown::name`

- Källa: `Burner stops by safety shutdown`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid säkerhetsavstängning
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 8. `component::vicare::entity::sensor::burner_stops_normal_stop::name`

- Källa: `Normal burner stops`
- Befintlig svenska: *(tom)*
- Sparad svenska: Normala brännarstopp
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 9. `component::vicare::entity::sensor::burner_stops_no_ionization_at_start::name`

- Källa: `Burner stops without ionization at start`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp på grund av utebliven jonisering vid start
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 10. `component::vicare::entity::sensor::burner_stops_no_ignition_at_start::name`

- Källa: `Burner stops without ignition at start`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp på grund av utebliven tändning vid start
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 11. `component::vicare::entity::sensor::burner_stops_no_gas_at_start::name`

- Källa: `Burner stops without gas at start`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp på grund av utebliven gastillförsel vid start
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 12. `component::vicare::entity::sensor::burner_stops_ionization_alignment::name`

- Källa: `Burner stops by ionization alignment`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid joniseringsjustering
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Betydelsen av ”ionization alignment” kan avse justering eller inriktning av joniseringselektroden; kontrollera mot ViCare-felkoden.

### 13. `component::vicare::entity::sensor::burner_stops_flue_gas_temperature_sensor::name`

- Källa: `Burner stops by flue gas temperature sensor`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid fel på rökgastemperaturgivaren
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 14. `component::vicare::entity::sensor::burner_stops_flame_loss_during_operation::name`

- Källa: `Burner stops by flame loss`
- Befintlig svenska: *(tom)*
- Sparad svenska: Brännarstopp vid flamförlust under drift
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Källbetydelsen kontrollerades i sammanhanget; kort svensk etikett följer etablerad HA-terminologi.

### 15. `component::vicare::entity::sensor::power_consumption_current::name`

- Källa: `Power consumption`
- Befintlig svenska: *(tom)*
- Sparad svenska: Effektförbrukning
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: TM har ”Power consumption” → ”Effektförbrukning”; svensk etikett följer etablerad HA-term.

### 16. `component::teslemetry::issues::insufficient_credits::title`

- Källa: `Insufficient Teslemetry credits`
- Befintlig svenska: *(tom)*
- Sparad svenska: För få Teslemetry-kommandokrediter
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Följer termposten ”Teslemetry command credits” → ”Teslemetry-kommandokrediter”.

### 17. `component::teslemetry::issues::insufficient_credits::description`

- Källa: `A command could not be sent because your Teslemetry account ({account}) does not have enough command credits.

Sending commands to your Tesla vehicles consumes credits. To continue controlling your vehicles, purchase more credits from the [Teslemetry console]({credits_url}).

This issue will be removed automatically once your account has enough credits available again.`
- Befintlig svenska: *(tom)*
- Sparad svenska: Ett kommando kunde inte skickas eftersom ditt Teslemetry-konto ({account}) har för få kommandokrediter.

När du skickar kommandon till dina Tesla-fordon används kommandokrediter. Köp fler krediter i [Teslemetry-konsolen]({credits_url}) för att fortsätta styra fordonen.

Problemet tas bort automatiskt när kontot har tillräckligt många kommandokrediter igen.
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Bevarar båda platshållarna och länkdestinationen; ”kommandokrediter” stöds av HA:s TM och terminologilista.

### 18. `component::teslemetry::exceptions::insufficient_credits::message`

- Källa: `Your Teslemetry account does not have enough command credits. Purchase more credits to continue controlling your vehicles.`
- Befintlig svenska: *(tom)*
- Sparad svenska: Ditt Teslemetry-konto har för få kommandokrediter. Köp fler krediter för att fortsätta styra dina fordon.
- Status: `verified-in-lokalise-and-read-back`; API-läst tillbaka; `is_unverified=false`.
- Kommentar: Följer befintlig Teslemetry-terminologi i HA-TM.

## Osäkra formuleringar och uppföljning

- `component::vicare::entity::sensor::burner_stops_temperature_monitor_ionization_comparison::name`: ”ionization comparison” saknar tydlig förklaring i tillgänglig UI-källtext. Sparad text är *Brännarstopp vid jämförelse mellan temperatursensor och jonisering*. Kontrollera ViCare-kodens exakta felkategori mot leverantörsdokumentation.
- `component::vicare::entity::sensor::burner_stops_safety_shutdown_error_shutdown::name`: skillnaden mellan ”error shutdown” och separat ”safety shutdown” är inte tydlig i källan. Sparad text är *Brännarstopp vid felutlöst avstängning*. Kontrollera koderna mot leverantörsdokumentation.
- `component::vicare::entity::sensor::burner_stops_ionization_alignment::name`: ”ionization alignment” kan avse justering eller inriktning av joniseringselektroden. Sparad text är *Brännarstopp vid joniseringsjustering*. Kontrollera mot ViCare-kodens betydelse.
- `component::vicare::entity::sensor::burner_stops_safety_time::name`: tolkningen ”säkerhetstiden löper ut” stöds av Viessmanns manualer om säkerhetstid för flamdetektering; noterat som kontextuell tolkning.

## Nycklar från filtret som inte finns i aktuell Core-källa

Dessa 24 nycklar hade tom svensk text i Lokalise men kunde inte knytas till någon aktuell Core-källsträng på revisionen ovan. Ingen text föreslogs eller sparades. Befintliga mål visas exakt som de hämtades:

- `component::monzo::config::step::approval_timeout::data` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::klik_aan_klik_uit::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::github::config::step` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::vacuum::issues::segments_mapping_not_configured::description` — befintlig svenska: *(tom)*.
- `component::vacuum::issues::segments_changed::description` — befintlig svenska: *(tom)*.
- `component::actron_air::config::step::timeout::data` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::actron_air::config::step::connection_error::data` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::sensor::issues::mean_type_changed::description` — befintlig svenska: *(tom)*.
- `component::roborock::services::set_vacuum_goto_position::fields::y_coord::description` — befintlig svenska: *(tom)*.
- `component::roborock::services::set_vacuum_goto_position::fields::x_coord::description` — befintlig svenska: *(tom)*.
- `component::sensor::issues::state_class_removed::description` — befintlig svenska: *(tom)*.
- `component::sensor::issues::unsupported_state_class::description` — befintlig svenska: *(tom)*.
- `component::sensor::issues::units_changed::description` — befintlig svenska: *(tom)*.
- `component::switchbot::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::kraken::config::step::user::data` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::kraken::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::roku::config::step::discovery_confirm::data` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::dsmr::config::step` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::dsmr::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::rfxtrx::config::step` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::rfxtrx::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::rfxtrx` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::firmata::config::step` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).
- `component::arcam_fmj::config::error` — befintlig svenska: `{"one":"","other":""}` (tomma pluralformer).

## Retroaktiv synk av godkända granskningar

Granskade värden som redan fanns i äldre rapporter markerades också verifierade i Lokalise efter att deras live-text matchats mot granskningsspåret: 113 poster matchade granskade TMX-enheter och ytterligare 5 aktiva Core-poster hade radgranskningsrapporter men saknades i TMX. Samtliga API-sparades med `is_unverified=false` och GET-lästes tillbaka. De fem nycklarna är:

- `component::switchbot::config::abort::api_error` — *Fel vid kommunikation med SwitchBot API: {error_detail}* → *Det gick inte att kommunicera med SwitchBot-molnets API.* (den gamla platshållaren fanns inte i aktuell källa).
- `component::teslemetry::entity::cover::windows::name` — *Fönster* → *Fönstervädring*.
- `component::thethingsnetwork::config::step::user::title` — *Anslut till The Things Network v3* → *Anslut till The Things Network Cloud Storage*.
- `component::history_stats::config::step::options::data_description::duration` — *Mätningens varaktighet.* → *Mätningens varaktighet. För ett rullande tidsfönster anger värdet hur långt bakåt i tiden mätningen ska sträcka sig från nu.*
- `component::tesla_fleet::entity::climate::driver_temp::state_attributes::preset_mode::state::dog` — befintlig *Hundläge* granskades och behölls.

## Full API-kontroll av tomma svenska mål

En ny API-fråga `filter_lang_id=754&filter_untranslated=1` gav 33 svenska översättningsposter under 33 nyckel-ID:n. Samtliga jämfördes mot aktuell Core-revision `868dc22499588e431ccde2abd2a56cd4ae1086f8`; **0 finns i aktuell Core-källa**. Av dessa har 24 kvarvarande Lokalise-nycklar kända namn, och 9 nyckel-ID:n ger HTTP 404 vid direkt nyckeluppslag. Resultatet med fullständiga ID:n och värden finns i `current-untranslated-readback.json`. Därför finns inga aktiva Core-källnycklar kvar med tom svensk text.

ViCare-kategorierna ovan är de enda nya terminologiska osäkerheter i dessa 18 kompletteringar. Sökning i Viessmanns officiella servicematerial bekräftar joniseringselektrod och säkerhetstid, men gav ingen exakt mappning mellan ViCare-API:ts tre kategoriidentifierare och deras operativa felkoder. De tre osäkra formuleringarna hålls därför synliga som uppföljningar i stället för att gissas bort. Se den förnyade kontrollen i [ViCare-uppföljningen](../2026-12-02-vicare-followup.md). [Viessmann servicemanual](https://community.viessmann.de/viessmann/attachments/viessmann/customers-gas/131642/1/6223903VMA00001_1.pdf).

## Kvarvarande `Unverified`-poster i projektet

En ny livefråga efter API-uppdateringarna gav 16 svenska `Unverified`-poster. Ingen finns i Home Assistant Core `dev`-källan `868dc22499588e431ccde2abd2a56cd4ae1086f8`: 13 translation-ID:n saknar motsvarande nyckel i Lokalises aktuella key-detaljer, och tre poster är arkiverade Tesla-konfigurationsnycklar (`password`, `username`, `mfa`). De är dokumenterade i `current-unverified-readback.json`; de räknas inte som aktiva Core-granskningsluckor.

## QA och filer

- Teslemetry-beskrivningen bevarar `{account}`, `{credits_url}` och länkens mål; övriga ändrade strängar kontrollerades för platshållare.
- `svlang` skrivregler passerade. Hunspell-SV flaggade `flamförlust`; belagd svensk fackterm lades till i `hunspell-sv` och singular/böjningar kontrollerades.
- Uppdaterad TMX är `sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx` i roten av `yeager/swedish-tm`; den omfattar 67 594 enheter inklusive dessa 23 verifierade poster och behåller den befintliga lokala, osparade LaMetric-propositionen separat.
- Aktuell Core-täckningsaudit: `../2026-12-02-review-coverage-latest-dev.json`. Den visar 68 771/68 771 nycklar med spår och 0 saknade granskningsspår.
