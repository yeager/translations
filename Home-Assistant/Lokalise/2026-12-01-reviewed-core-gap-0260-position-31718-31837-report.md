# Home Assistant Core – granskning 0260 (position 31 718–31 837)

Datum 2026-12-01. Lokalise-råindexpositioner, inte antal återstående strängar.

## Omfattning och kontroll

- 120 av 120 poster hämtades från Lokalise och jämfördes med aktuell Home Assistant Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), rapporthistorik och måltext. Alla 120 har en aktiv källmatchning; 0 referenser och 0 källsaknade poster i denna batch. Alla hade tidigare granskats, men 64 svenska mål skiljde sig från snapshots den 25 november och granskades på nytt.
- 0 tomma mål, 0 pluralposter och 0 platshållarmismatchar.
- Två felaktiga översättningar av Home Connect-kaffeprogram korrigerades. Båda ändringarna sparades i Lokalise och verifierades med API GET-readback. Efteråt markerades samtliga 120 aktiva poster i batchen som verifierade (`is_unverified=false`), med API-readback av flagga och måltext.
- Officiell Home Connect-programdokumentation verifierades för de två kaffespecialiteterna: [Programs and options – Home Connect API](https://api-docs.home-connect.com/programs-and-options/). `Verlängerter` är espresso utspädd med lika mycket varmt vatten; `Verlängerter Braun` är den med en skvätt varm mjölk.
- `svlang natural`: `Lång espresso` 10/10 och `Lång espresso med en skvätt varm mjölk` 10/10. Hunspell (`sv_SE_expanded`) flaggade inga av dessa förslag. Verktygsträffar användes som stöd, inte som facit.
- Alla 120 poster finns i TMX-manifestet; referenser: 0. TMX XML-parsades, 64 256 enheter, 0 duplicerade `tuid`, SHA-256 `b9592fed52825d4275e4a2f6cfaf6640b91a2bbf7fcf2a76b2b888cca929e026`. Befintliga översättningar verifierades/synkroniserades; de två nya rättelserna uppdaterades i minnet med Lokalise-ID som spårbar källa. Inga granskningsrapporter har lagts i `swedish-tm`.

## Ändringar sparade i Lokalise

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
|---|---|---|---|
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter` | Förlängd espresso | Lång espresso | Home Connects officiella programdokumentation beskriver Verlängerter som espresso med lika mycket varmt vatten och Verlängerter Braun som samma kaffe med en skvätt varm mjölk. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter_braun` | Förlängd espresso med extra vatten | Lång espresso med en skvätt varm mjölk | Home Connects officiella programdokumentation beskriver Verlängerter som espresso med lika mycket varmt vatten och Verlängerter Braun som samma kaffe med en skvätt varm mjölk. |

## 64 måltexter som ändrats sedan historiska snapshots

Varje rad nedan har jämförts med aktuell källtext och Home Connect-program-/apparatkontext. Kolumnen “nuvarande granskade text” innehåller den slutliga texten efter dagens två korrigeringar.

| Fullständig nyckel | Tidigare text | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_grosser_brauner` | Grosser brauner | Grosser Brauner | Kaffespecialitetens etablerade programnamn och betydelse kontrollerades; översatt där det underlättar svensk förståelse. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_kleiner_brauner` | Kleiner brauner | Kleiner Brauner | Kaffespecialitetens etablerade programnamn och betydelse kontrollerades; översatt där det underlättar svensk förståelse. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter` | Verlängerter | Lång espresso | Kaffespecialitetens etablerade programnamn och betydelse kontrollerades; översatt där det underlättar svensk förståelse. |
| `component::home_connect::selector::programs::options::consumer_products_coffee_maker_program_coffee_world_verlaengerter_braun` | Verlängerter Braun | Lång espresso med en skvätt varm mjölk | Kaffespecialitetens etablerade programnamn och betydelse kontrollerades; översatt där det underlättar svensk förståelse. |
| `component::home_connect::selector::programs::options::cooking_common_program_hood_venting` | Ventilerar | Ventilation | Svensk måltext kontrollerades mot den engelska programetiketten och Home Connect-apparatens UI-kontext. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_frozen_heatup_special` | Speciell uppvärmning för frysta produkter | Specialuppvärmning av frysta livsmedel | Ugnsfunktionens betydelse kontrollerades; den svenska etiketten skiljer program/funktion från allmän handling. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_hot_air_100_steam` | Varmluft + 100 ånga | Varmluft + 100 % luftfuktighet | RH anger relativ luftfuktighet; procenttecknet och den tekniska betydelsen ska framgå. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_hot_air_30_steam` | Varmluft + 30 ånga | Varmluft + 30 % luftfuktighet | RH anger relativ luftfuktighet; procenttecknet och den tekniska betydelsen ska framgå. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_hot_air_60_steam` | Varmluft + 60 ånga | Varmluft + 60 % luftfuktighet | RH anger relativ luftfuktighet; procenttecknet och den tekniska betydelsen ska framgå. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_hot_air_80_steam` | Varmluft + 80 ånga | Varmluft + 80 % luftfuktighet | RH anger relativ luftfuktighet; procenttecknet och den tekniska betydelsen ska framgå. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_preheat_ovenware` | Förvärm ugnsform | Förvärmning av ugnsform | Ugnsfunktionens betydelse kontrollerades; den svenska etiketten skiljer program/funktion från allmän handling. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_proof` | Bevis | Jäsning | Ugnsfunktionens betydelse kontrollerades; den svenska etiketten skiljer program/funktion från allmän handling. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_top_bottom_heating_eco` | Över- och undervärme Eko | Över- och undervärme, eko | Ugnsfunktionens betydelse kontrollerades; den svenska etiketten skiljer program/funktion från allmän handling. |
| `component::home_connect::selector::programs::options::cooking_oven_program_heating_mode_warming_drawer` | Uppvärmningslåda | Värmelåda | Ugnsfunktionens betydelse kontrollerades; den svenska etiketten skiljer program/funktion från allmän handling. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_1000_watt` | 1 000 watt | 1 000 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_180_watt` | 180 watt | 180 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_360_watt` | 360 watt | 360 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_600_watt` | 600 watt | 600 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_900_watt` | 900 watt | 900 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::cooking_oven_program_microwave_90_watt` | 90 watt | 90 W | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_auto_half_load` | Auto halvfull maskin | Automatiskt program för halv maskin | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_eco_50` | Eko 50 ºC | Eko 50 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_express_sparkle_65` | Expressrent 65 ºC | Expressglans 65 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_glas_40` | Glas 40 ºC | Glas 40 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_intensiv_45` | Intensiv 45 ºC | Intensiv 45 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_intensiv_70` | Intensiv 70 ºC | Intensiv 70 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_intensiv_power` | Intensiv kraft | Intensiv rengöring | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_kurz_60` | Snabb 60 ºC | Snabb 60 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_magic_daily` | Daglig magi | Dagligt program | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_mixed_load` | Blandad last | Blandad disk | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_night_wash` | Nattvätt | Nattdisk | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_normal_45` | Normal 45 ºC | Normal 45 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_normal_65` | Normal 65 ºC | Normal 65 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_quick_45` | Snabb 45 ºC | Snabb 45 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_quick_65` | Snabb 65 ºC | Snabb 65 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_steam_fresh` | Ångrent | Ånguppfräschning | Programnamnet anpassades till naturlig svenska och diskens apparatkontext. |
| `component::home_connect::selector::programs::options::dishcare_dishwasher_program_super_60` | Super 60 ºC | Super 60 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_anti_shrink` | Anti-krympning | Krympningsskydd | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_delicates` | Underkläder | Ömtåliga plagg | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_dessous` | Dessous | Underkläder | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_down_feathers` | Dunfjädrar | Dun | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_in_basket` | I korg | I korgen | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_shirts_15` | Skjortor 15 ºC | Skjortor 15 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_super_40` | Super 40 ºC | Super 40 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_synthetic_refresh` | Syntetiskt uppfräschning | Uppfräschning av syntetplagg | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_cold` | Kallt (variabel tid) | Kalluft (variabel tid) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_cold_fix_time_cold_20` | Kallt (20 min) | Kalluft (20 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_cold_fix_time_cold_30` | Kallt (30 min) | Kalluft (30 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_cold_fix_time_cold_60` | Kallt (60 min) | Kalluft (60 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_warm` | Varm (variabel tid) | Varm luft (variabel tid) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_warm_fix_time_warm_30` | Varm (30 min) | Varm luft (30 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_warm_fix_time_warm_40` | Varm (40 min) | Varm luft (40 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_dryer_program_time_warm_fix_time_warm_60` | Varm (60 min) | Varm luft (60 min) | Programnamnet anpassades till naturlig svenska och torktumlarens plagg-/luftkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_dryer_program_cotton_eco_4060` | Bomull eko 40/60 ºC | Bomull eko 40/60 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_auto_30` | Auto 30 ºC | Auto 30 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_auto_40` | Auto 40 ºC | Auto 40 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_auto_60` | Auto 60 ºC | Auto 60 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_cotton_colour` | Bomull färg | Färgad bomull | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_cotton_eco_4060` | Bomull eko 40/60 ºC | Bomull eko 40/60 °C | Enhetsnotationen normaliserades till svensk typografi och SI-symbol. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_delicates_silk` | Underkläder siden | Ömtåligt siden | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_dessous` | Dessous | Underkläder | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_mix_night_wash` | Blandat nattvätt | Blandad tvätt, nattprogram | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_rinse_rinse_spin_drain` | Skölj och centrifugera | Skölj, centrifugera och töm | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |
| `component::home_connect::selector::programs::options::laundry_care_washer_program_sensitive` | Känsligt | Skonsam tvätt | Programnamnet anpassades till naturlig svenska och tvättmaskinens programkontext. |

## Fortsättning

Nästa råindexposition: **31 838**. Batchunderlag, fullständiga nycklar, källkontroll, Lokalise-readback och TMX-manifest finns i samma katalog. Kvarstående totalmängd fastställs först efter fortsatt kontroll av nycklar, referenser och historiska uppföljningar.
