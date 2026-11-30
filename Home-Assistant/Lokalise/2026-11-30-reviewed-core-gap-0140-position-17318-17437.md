# Home Assistant Core: radgranskning 17318–17437

Granskningen omfattar samtliga 120 poster i positionerna 17318–17437. Lokalise-värden hämtades via API och kontrollerades mot HA Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Resultaten registrerades i kanonisk TMX med Lokalise-ID och granskningsstatus.

## Täckning och verifiering

- 99 poster har en direkt källtext som stämmer med den aktuella HA Core-källan; 98 granskades här för första gången och 1 var tidigare dokumenterad och kontrollerades utan ändring.
- 18 poster är referenser. Alla 18 engelska och svenska värden stämmer med sina 14 referensägare.
- 3 poster saknar fortfarande aktiv källväg; alla tre finns i tidigare rapporter och är markerade för uppföljning. De utelämnades inte ur manifestet.
- 47 rättelser sparades i Lokalise och lästes tillbaka via API. Resterande aktiva poster granskades och behölls.
- Platshållare: 120/120 matchar. Tomma mål: 0. Pluralnycklar: 0.
- `svlang` skrivregler och anglicismkontroll gav inga fynd. Båda Hunspell-ordböckerna godkänner de ändrade texterna. Hunspell-SV: 20 tester passerade.
- TMX validerar med 56 978 poster, varav 55 795 har Lokalise-ID. Batchen lade till eller ersatte 120 TM-poster.

## Sparade ändringar

### `component::reolink::entity::number::floodlight_brightness::name`

- Engelska: Floodlight turn on brightness
- Före: Strålkastare ljusstyrka
- Efter: Strålkastarens ljusstyrka
- Kommentar: Tydligare naturlig sammansättning för Floodlight.

### `component::reolink::entity::number::guard_return_time::name`

- Engelska: Guard return time
- Före: Skyddspunkt returtid
- Efter: Återgångstid till bevakningsposition
- Kommentar: Guard syftar här på kamerans förinställda bevakningsposition.

### `component::reolink::entity::select::auto_quick_reply_message::name`

- Engelska: Auto quick reply message
- Före: Auto-snabbsvarsmeddelande
- Efter: Meddelande för automatiskt snabbsvar
- Kommentar: Naturlig ordföljd; undviker det svårtolkade auto-prefixet.

### `component::reolink::entity::select::day_night_mode::name`

- Engelska: Day night mode
- Före: Dag/natt-läge
- Efter: Dag-/nattläge
- Kommentar: Etablerad svensk sammansättning för växling mellan dag- och nattläge.

### `component::reolink::entity::select::floodlight_mode::name`

- Engelska: Floodlight mode
- Före: Läge för strålkastare
- Efter: Strålkastarläge
- Kommentar: Sammansatt och idiomatisk svensk term.

### `component::reolink::entity::switch::doorbell_button_sound::name`

- Engelska: Doorbell button sound
- Före: Ljud på dörrklockan
- Efter: Dörrklockans knappljud
- Kommentar: Avser ljudet från dörrklockans knapp, inte själva ringsignalen.

### `component::reolink::entity::switch::record::name`

- Engelska: Record
- Före: Spela in
- Efter: Inspelning
- Kommentar: Enhetsväxlarens namn ska vara ett substantiv, inte en uppmaning.

### `component::reolink::entity::switch::record_audio::name`

- Engelska: Record audio
- Före: Spela in ljud
- Efter: Ljudinspelning
- Kommentar: Enhetsväxlarens namn ska vara ett substantiv, inte en uppmaning.

### `component::peco::entity::sensor::customers_out::name`

- Engelska: Customers out
- Före: Kunder avbrott
- Efter: Kunder utan ström
- Kommentar: Korrekt uttryck för kunder som drabbats av ett elavbrott.

### `component::peco::entity::sensor::customers_served::name`

- Engelska: Customers served
- Före: Kunder som betjänas
- Efter: Kunder med el
- Kommentar: Kort och tydligt namn på kunder som får elförsörjning.

### `component::peco::entity::sensor::map_alert::name`

- Engelska: Map alert
- Före: Karta varning
- Efter: Varning på kartan
- Kommentar: Idiomatisk svensk ordföljd.

### `component::peco::entity::sensor::percent_customers_out::name`

- Engelska: Percent customers out
- Före: Procent kunder avbrott
- Efter: Andel kunder utan ström
- Kommentar: Korrekt och begriplig formulering för procentsensorn.

### `component::gardena_bluetooth::entity::number::sensor_threshold::name`

- Engelska: Sensor threshold
- Före: Sensor tröskelvärde
- Efter: Sensorns tröskelvärde
- Kommentar: Svensk genitiv gör relationen tydlig.

### `component::gardena_bluetooth::entity::sensor::sensor_battery_level::name`

- Engelska: Sensor battery
- Före: Batteri för sensor
- Efter: Sensorns batterinivå
- Kommentar: Source battery denotes the sensor battery level.

### `component::gardena_bluetooth::entity::sensor::sensor_measurement_timestamp::name`

- Engelska: Sensor timestamp
- Före: Tidsstämpel för sensor
- Efter: Sensorns tidsstämpel
- Kommentar: Svensk genitiv gör relationen tydlig.

### `component::gardena_bluetooth::entity::sensor::sensor_type::name`

- Engelska: Sensor type
- Före: Typ av sensor
- Efter: Sensortyp
- Kommentar: Etablerad sammansättning.

### `component::sabnzbd::entity::sensor::overall_total::name`

- Engelska: Overall total
- Före: Totalt allt
- Efter: Total nedladdningsmängd
- Kommentar: Anger SABnzbd:s totala nedladdade datamängd, enligt storleksenheten.

### `component::sabnzbd::entity::sensor::queue_count::name`

- Engelska: Queue count
- Före: Könummer
- Efter: Antal nedladdningar i kön
- Kommentar: Sensorvärdet är antal köplatser/nedladdningsjobb, inte ett könummer.

### `component::sabnzbd::entity::sensor::total_disk_space::name`

- Engelska: Total disk space
- Före: Totalt diskutrymme
- Efter: Diskutrymme totalt
- Kommentar: Naturligare svensk form för total diskstorlek.

### `component::nextcloud::entity::sensor::nextcloud_cache_expunges::name`

- Engelska: Cache expunges
- Före: Cache raderas
- Efter: Utrensningar ur cachen
- Kommentar: Beskriver borttagningar av poster ur cachen, inte att hela cachen raderas.

### `component::nextcloud::entity::sensor::nextcloud_cache_num_entries::name`

- Engelska: Cache number of entries
- Före: Cache antal poster
- Efter: Antal poster i cachen
- Kommentar: Idiomatisk svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_cache_num_hits::name`

- Engelska: Cache number of hits
- Före: Cache antal träffar
- Efter: Antal cacheträffar
- Kommentar: Tydligare metriksnamn.

### `component::nextcloud::entity::sensor::nextcloud_cache_num_inserts::name`

- Engelska: Cache number of inserts
- Före: Cache antal inmatningar
- Efter: Antal poster som lagts till i cachen
- Kommentar: Förklarar cache-inserts utan den felaktiga översättningen inmatningar.

### `component::nextcloud::entity::sensor::nextcloud_cache_num_misses::name`

- Engelska: Cache number of misses
- Före: Cache antal missar
- Efter: Antal cachemissar
- Kommentar: Tydligare metriksnamn.

### `component::nextcloud::entity::sensor::nextcloud_cache_num_slots::name`

- Engelska: Cache number of slots
- Före: Cache antal platser
- Efter: Antal cacheplatser
- Kommentar: Tydligare antal för cache slots.

### `component::nextcloud::entity::sensor::nextcloud_cache_start_time::name`

- Engelska: Cache start time
- Före: Cache starttid
- Efter: Cachens starttid
- Kommentar: Svensk genitiv gör relationen tydlig.

### `component::nextcloud::entity::sensor::nextcloud_cache_ttl::name`

- Engelska: Cache TTL
- Före: Cache-TTL
- Efter: Cachens TTL
- Kommentar: Naturlig genitivform; TTL är en etablerad teknisk förkortning.

### `component::nextcloud::entity::sensor::nextcloud_interned_strings_usage_buffer_size::name`

- Engelska: Interned buffer size
- Före: Intern buffertstorlek
- Efter: Strängpoolens buffertstorlek
- Kommentar: Interned strings är lagrade i en intern strängpool.

### `component::nextcloud::entity::sensor::nextcloud_interned_strings_usage_free_memory::name`

- Engelska: Interned free memory
- Före: Internt ledigt minne
- Efter: Ledigt minne i strängpoolen
- Kommentar: Tydlig och idiomatisk beskrivning av minnesmätvärdet.

### `component::nextcloud::entity::sensor::nextcloud_interned_strings_usage_number_of_strings::name`

- Engelska: Interned number of strings
- Före: Internt antal strängar
- Efter: Antal strängar i strängpoolen
- Kommentar: Tydlig och idiomatisk beskrivning av räknaren.

### `component::nextcloud::entity::sensor::nextcloud_interned_strings_usage_used_memory::name`

- Engelska: Interned used memory
- Före: Internt använt minne
- Efter: Använt minne i strängpoolen
- Kommentar: Tydlig och idiomatisk beskrivning av minnesmätvärdet.

### `component::nextcloud::entity::sensor::nextcloud_jit_buffer_free::name`

- Engelska: JIT buffer free
- Före: JIT buffert ledigt
- Efter: Ledigt utrymme i JIT-bufferten
- Kommentar: Svensk ordföljd och tydlig buffertrelation.

### `component::nextcloud::entity::sensor::nextcloud_jit_buffer_size::name`

- Engelska: JIT buffer size
- Före: JIT buffert storlek
- Efter: JIT-buffertens storlek
- Kommentar: Svensk genitiv ger naturlig ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_jit_kind::name`

- Engelska: JIT kind
- Före: JIT typ
- Efter: Typ av JIT-kompilering
- Kommentar: Förtydligar vad slags JIT-inställning kind avser.

### `component::nextcloud::entity::sensor::nextcloud_jit_opt_flags::name`

- Engelska: JIT opt flags
- Före: JIT opt-flaggor
- Efter: JIT-optimeringsflaggor
- Kommentar: Rättar felaktigt avkortade opt-flaggor och följer svensk sammansättning.

### `component::nextcloud::entity::sensor::nextcloud_jit_opt_level::name`

- Engelska: JIT opt level
- Före: JIT opt-nivå
- Efter: JIT-optimeringsnivå
- Kommentar: Rättar felaktigt avkortade opt-nivå och följer svensk sammansättning.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_blacklist_miss_ratio::name`

- Engelska: Opcache blacklist miss ratio
- Före: Opcache blacklist missar ratio
- Efter: Andel begäranden av spärrlistade filer
- Kommentar: Procentvärdet avser begäranden av filer som spärras från cachelagring; benämningen är osäker eftersom PHP:s äldre statistik använder blacklist.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_blacklist_misses::name`

- Engelska: Opcache blacklist misses
- Före: Opcache blacklist missar
- Efter: Begäranden av spärrlistade filer
- Kommentar: PHP-statistiken avser begäranden till filer som inte cachelagras; svensk term återgiven beskrivande.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_hash_restarts::name`

- Engelska: Opcache hash restarts
- Före: Opcache hash omstarter
- Efter: Omstarter av OPcache efter hashkollisioner
- Kommentar: Förtydligar omstartsorsaken i den hashbaserade cachen.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_hits::name`

- Engelska: Opcache hits
- Före: Opcache träffar
- Efter: Cacheträffar i OPcache
- Kommentar: Följer svensk ordföljd och PHP:s produktstavning OPcache.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_last_restart_time::name`

- Engelska: Opcache last restart time
- Före: Opcache senaste omstartstid
- Efter: Tid för senaste omstart av OPcache
- Kommentar: Naturlig svensk nominalfras.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_manual_restarts::name`

- Engelska: Opcache manual restarts
- Före: Opcache manuella omstarter
- Efter: Manuella omstarter av OPcache
- Kommentar: Tydlig svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_max_cached_keys::name`

- Engelska: Opcache max cached keys
- Före: Opcache max cachade nycklar
- Efter: Maximalt antal cachade nycklar i OPcache
- Kommentar: Tydlig omfattning för max cached keys.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_misses::name`

- Engelska: Opcache misses
- Före: Opcache missar
- Efter: Cachemissar i OPcache
- Kommentar: Följer svensk ordföljd och PHP:s produktstavning OPcache.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_num_cached_keys::name`

- Engelska: Opcache cached keys
- Före: Opcache cachade nycklar
- Efter: Antal cachade nycklar i OPcache
- Kommentar: Tydlig svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_num_cached_scripts::name`

- Engelska: Opcache cached scripts
- Före: Opcache cachade skript
- Efter: Antal cachade skript i OPcache
- Kommentar: Tydlig svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_opcache_statistics_oom_restarts::name`

- Engelska: Opcache out of memory restarts
- Före: Opcache out-of-memory omstarter
- Efter: Omstarter i OPcache på grund av minnesbrist
- Kommentar: Ersätter det engelska uttrycket out-of-memory med svensk term.

## Saknad källtext / uppföljning

Följande Lokalise-poster saknar en motsvarande aktiv HA Core-källväg i den kontrollerade snapshoten. De har tidigare felrapporterats; ingen ny gissad källtext har lagts till.

- `component::home_plus_control::issues::move_to_netamo::description` — Lokalise-mål: Home Assistant har informerats om att plattformen som Legrand Home+ Control-integrationen använder, kommer att stängas ner under december månad. 

När det sker betyder det att denna integration inte längre kommer att fungera. Vi rekommenderar att du tar bort denna integration och byter till [Netatmo]({url})-integrationen, som kan användas som en ersättning för att styra dina Legrand Home+ Control-enheter.
- `component::home_plus_control::issues::move_to_netamo::title` — Lokalise-mål: Avveckling av Legrand Home+ Control
- `component::trafikverket_camera::config::abort::reauth_successful` — Lokalise-mål: Återautentisering lyckades

## Osäker terminologi

`component::nextcloud::entity::sensor::nextcloud_opcache_statistics_blacklist_miss_ratio::name` och motsvarande `...blacklist_misses...` översattes beskrivande som andel/begäranden av spärrlistade filer. PHP:s `blacklist_misses` räknar förfrågningar till filer som inte cachelagras, och ratio-värdet använder samma räknare. PHP:s äldre fältnamn säger blacklist, men modern svensk IT-terminologi använder spärrlista. Granska gärna ordvalet mot en aktuell PHP-version och produktens API-beteende. Se [PHP OPcache-status](https://www.php.net/manual/en/function.opcache-get-status.php) och [Folkets lexikon: frilista/spärrlistning](https://folkets-lexikon.csc.kth.se/Lotsson/ord/frilista.html).

## Underlag

- `2026-11-30-reviewed-core-gap-0140-position-17318-17437-manifest.json` — alla 120 poster och deras granskningsstatus.
- `...-changes.json`, `...-readback.json`, `...-references.json` och `...-source-absent.json` — diffar, API-återläsning, referenser och saknade källvägar.
- `...-qa.json` — omfattning och valideringsresultat.
