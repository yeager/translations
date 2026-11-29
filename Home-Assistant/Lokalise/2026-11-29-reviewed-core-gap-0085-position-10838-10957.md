# Home Assistant Core, batch 85: position 10838–10957

## Omfattning

120 nycklar hämtades från Lokalise och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Alla 120 fanns i tidigare rapporter. 109 rader matchar aktiva strängar direkt; 8 är liveverifierade referenser; 3 gamla källvägar har ersatts och mappats till aktuella ägare. Inga olösta källnycklar återstår i intervallet.

## Ändringar sparade i Lokalise

Samtliga 28 nedanstående texter PUT-sparades och återlästes från Lokalise.

| Position | Fullständig nyckel | Före | Sparad text | Motivering |
|---:|---|---|---|---|
| 10873 | `component::rfxtrx::entity::sensor::chill::name` | Kyla | **Vindkyla** | RFXtrx använder värdet Chill för kylningseffekt som i väderstationens sammanhang avser wind chill. |
| 10893 | `component::rdw::entity::binary_sensor::liability_insured::name` | Ansvarsförsäkrad | **Trafikförsäkrad** | RDW-fältet gäller fordons ansvarsförsäkring/WAM; svensk motsvarighet är trafikförsäkring. |
| 10895 | `component::rdw::entity::sensor::apk_expiration::name` | APK-förfallodatum | **Besiktningens sista giltighetsdag** | RDW beskriver APK expiration som datumet då den nederländska fordonsbesiktningen löper ut. |
| 10896 | `component::rdw::entity::sensor::ascription_date::name` | Datum för inskrivning | **Datum för senaste ägarregistrering** | RDW:s datum för senaste tenaamstelling är när fordonet senast registrerades på ägaren. |
| 10912 | `component::rainmachine::entity::binary_sensor::freeze::name` | Frysskyddsrestriktion | **Begränsningar vid frost** | Källan anger begränsningar som utlöses av frost; pluralen bevaras. |
| 10913 | `component::rainmachine::entity::binary_sensor::hourly::name` | Timrestriktion | **Begränsningar per timme** | Plural källtext och diagnostisk flagga för timbaserade begränsningar. |
| 10914 | `component::rainmachine::entity::binary_sensor::month::name` | Månadsrestriktion | **Begränsningar per månad** | Plural källtext och diagnostisk flagga för månadsbegränsningar. |
| 10915 | `component::rainmachine::entity::binary_sensor::raindelay::name` | Regnfördröjningsrestriktion | **Begränsningar vid regnfördröjning** | Bevarar att regnfördröjningen är orsaken till bevattningsbegränsningarna. |
| 10916 | `component::rainmachine::entity::binary_sensor::rainsensor::name` | Regnsensorrestriktion | **Begränsningar från regnsensorn** | Tydligare och med korrekt plural än den nuvarande sammansättningen. |
| 10917 | `component::rainmachine::entity::binary_sensor::weekday::name` | Veckodagsrestriktion | **Begränsningar per veckodag** | Källtexten avser veckodagsbegränsningar och är plural. |
| 10928 | `component::rainmachine::entity::switch::hot_days_extra_watering::name` | Extra vatten under varma dagar | **Extra bevattning under varma dagar** | “Extra water” avser att vattna extra, inte att visa en mängd vatten. |
| 10930 | `component::pvoutput::entity::sensor::efficiency::name` | Effektivitet | **Specifik produktion** | PVOutput normaliserar produktionen i kWh/kW; “effektivitet” beskriver inte mätstorheten lika tydligt. |
| 10942 | `component::plugwise::entity::sensor::electricity_consumed_off_peak_cumulative::name` | Ackumulerad elförbrukning under lågtrafik | **Ackumulerad elförbrukning under lågpristid** | Off-peak är lågpristid, inte lågtrafik. |
| 10943 | `component::plugwise::entity::sensor::electricity_consumed_off_peak_interval::name` | Elförbrukning under lågtrafik per intervall | **Elförbrukning under lågpristid per intervall** | Off-peak är lågpristid, inte lågtrafik. |
| 10944 | `component::plugwise::entity::sensor::electricity_consumed_off_peak_point::name` | Elförbrukning under lågtrafik, punktvärde | **Effektförbrukning under lågpristid** | Källan anger momentan effekt i watt, inte ett punktvärde för energi. |
| 10945 | `component::plugwise::entity::sensor::electricity_consumed_peak_cumulative::name` | Ackumulerad elförbrukning under högtrafik | **Ackumulerad elförbrukning under högpristid** | Peak tariff är högpristid; “högtrafik” avser trafik. |
| 10946 | `component::plugwise::entity::sensor::electricity_consumed_peak_interval::name` | Elförbrukning under högtrafik per intervall | **Elförbrukning under högpristid per intervall** | Peak tariff är högpristid; “högtrafik” avser trafik. |
| 10947 | `component::plugwise::entity::sensor::electricity_consumed_peak_point::name` | Elförbrukning under högtrafik, punktvärde | **Effektförbrukning under högpristid** | Källan anger momentan effekt i watt, inte ett punktvärde för energi. |
| 10949 | `component::plugwise::entity::sensor::electricity_phase_one_consumed::name` | Elförbrukning fas 1 | **Effektförbrukning i fas 1** | Källanheten är watt (effekt), inte energi. |
| 10950 | `component::plugwise::entity::sensor::electricity_phase_one_produced::name` | Elproduktion fas 1 | **Effektproduktion i fas 1** | Källanheten är watt (effekt), inte energi. |
| 10951 | `component::plugwise::entity::sensor::electricity_phase_three_consumed::name` | Elförbrukning fas 3 | **Effektförbrukning i fas 3** | Källanheten är watt (effekt), inte energi. |
| 10952 | `component::plugwise::entity::sensor::electricity_phase_three_produced::name` | Elproduktion fas 3 | **Effektproduktion i fas 3** | Källanheten är watt (effekt), inte energi. |
| 10953 | `component::plugwise::entity::sensor::electricity_phase_two_consumed::name` | Elförbrukning fas 2 | **Effektförbrukning i fas 2** | Källanheten är watt (effekt), inte energi. |
| 10954 | `component::plugwise::entity::sensor::electricity_phase_two_produced::name` | Elproduktion fas 2 | **Effektproduktion i fas 2** | Källanheten är watt (effekt), inte energi. |
| 10957 | `component::plugwise::entity::sensor::electricity_produced_off_peak_cumulative::name` | Ackumulerad elproduktion under lågtrafik | **Ackumulerad elproduktion under lågpristid** | Off-peak är lågpristid, inte lågtrafik. |
| 10919 | `component::rainmachine::entity::sensor::flow_sensor_clicks_cubic_meter::name` | Flödessensorklick per kubikmeter | **Pulser från flödesmätaren per kubikmeter** | Flödesmätaren räknar pulser; “klick” är en onödig ordagrann översättning. |
| 10921 | `component::rainmachine::entity::sensor::flow_sensor_leak_clicks::name` | Flödessensorns läckageklick | **Läckagepulser från flödesmätaren** | Avser pulser som flödesmätaren registrerar vid läckage. |
| 10924 | `component::rainmachine::entity::sensor::flow_sensor_watering_clicks::name` | Flödessensorklick | **Pulser från flödesmätaren** | Avser flödesmätarens pulsräkning under bevattning. |

## Käll- och terminologikontroll

- RDW beskriver APK expiration som datumet då besiktningen löper ut och ascription date som senaste registrering på ägaren. [RDW:s fordonsrapport](https://www.rdw.nl/paginas/uitleg-voertuigrapport) och [RDW:s fordonsförsäkringsregister](https://www.rdw.nl/over-rdw/privacy-en-security/privacyverklaring/gegevens-die-de-rdw-registreert) styrker betydelsen; liability insured återges därför som trafikförsäkrad.
- RFXtrx `Chill` ligger bland vindmätarvärden tillsammans med vindriktning, medelhastighet och vindbyar. Det är vindkyla, inte allmän kyla.
- RainMachine-etiketterna beskriver aktuella flaggor för bevattningsbegränsningar. Flödesmätarens “clicks” är pulsräkning.
- PVOutput `normalized_output` mäts i kWh/kW; `Specifik produktion` beskriver den normaliserade produktionen.
- Plugwise-sensorernas fas- och punktvärden har enheten watt. De visas som effekt, inte energi. Off-peak/peak avser låg-/högpristid.
- De gamla RFXtrx-vindriktningstexten saknar egen aktiv översättning och använder sensorernas gemensamma `Wind direction`-ägare; värden matchar exakt. Home Assistant `no_platform_setup` har ersatts av `platform_setup_not_supported`, med ändrad text och placeholdernamn. De aktuella ägarna är livehämtade; inga gamla placeholderar kopierades över.

## Validering

- Svenska mål: 120/120 ifyllda; pluralnycklar 0; platshållare 120/120. Referenser 8/8 matchar liveägare.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd.
- Hunspell-SV: inga oerkända svenska ord i slutvärdena (källans YAML-placeholders undantagna). Regressionstester 20/20. Hunspell-gren `codex/ha-core-terms-20261129`, commit `c5ecc92`.
- TMX XML-parse, unika TUID, engelska/svenska segment och samtliga 120 livevärden verifierades. **{len(alltu)}** poster; {added} nya, {updated} uppdaterade/återverifierade. SHA-256 `{sha}`.
- Lokalise `is_reviewed` är inte tillgänglig med API-token (HTTP 403 i tidigare försök); alla textändringar ovan är sparade och återlästa.

Nästa position: **10958**.
