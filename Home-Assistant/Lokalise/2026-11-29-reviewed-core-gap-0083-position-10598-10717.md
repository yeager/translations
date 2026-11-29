# Home Assistant Core: granskningslucka 83

Datum: 2026-11-29
Lokalise-positioner: **10598–10717** (120 rader)
Core-källrevision: `7c74666feee00510df9b690fd6bcbdc5cc40e700`

## Omfattning och tidigare arbete

Alla 120 värden lästes live från Lokalise ja granskades rad för rad. Alla hade tidigare dokumentation; de tidigare rapporterna kontrollerades mot aktuell källväg och text. 99 nycklar har aktiv direkt källtext och 21 är referenser. Alla **21/21 referensrader** matchar sina 19 unika livehämtade ägare. Inga rader saknar aktuell källtext eller har oförklarad källavvikelse.

## Ändringar som sparats i Lokalise

Åtta värden korrigerades via API och GET-lästes tillbaka.

| Position | Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---:|---|---|---|---|
| 10610 | `component::growatt_server::entity::sensor::mix_battery_discharge_kw::name` | Batteriurladdning kW | **Batteriets urladdningseffekt (kW)** | Källkoden anger sensorns storhet som effekt i kW; befintlig etikett angav bara urladdning och lämnade enheten oidiomatisk. |
| 10613 | `component::growatt_server::entity::sensor::mix_battery_discharge_w::name` | Batteriurladdning W | **Batteriets urladdningseffekt (W)** | Källkoden anger sensorns storhet som effekt i W; befintlig etikett angav bara urladdning och lämnade enheten oidiomatisk. |
| 10661 | `component::growatt_server::entity::sensor::storage_power_flow::name` | Batteriladdning/batteriurladdning | **Batteriets effektflöde (negativt vid urladdning)** | Källtexten säger uttryckligen att urladdning visas som negativt värde; det saknades i översättningen. |
| 10675 | `component::growatt_server::entity::sensor::tlx_battery_1_charge_w::name` | Laddning av batteri 1 (W) | **Laddningseffekt för batteri 1 (W)** | Sensorn mäter effekt (W), inte laddad energimängd. |
| 10677 | `component::growatt_server::entity::sensor::tlx_battery_1_discharge_w::name` | Urladdning av batteri 1 (W) | **Urladdningseffekt för batteri 1 (W)** | Sensorn mäter effekt (W), inte urladdad energimängd. |
| 10679 | `component::growatt_server::entity::sensor::tlx_battery_2_charge_w::name` | Laddning av batteri 2 (W) | **Laddningseffekt för batteri 2 (W)** | Sensorn mäter effekt (W), inte laddad energimängd. |
| 10681 | `component::growatt_server::entity::sensor::tlx_battery_2_discharge_w::name` | Urladdning av batteri 2 (W) | **Urladdningseffekt för batteri 2 (W)** | Sensorn mäter effekt (W), inte urladdad energimängd. |
| 10659 | `component::growatt_server::entity::sensor::storage_load_percentage::name` | Lastprocent | **Belastning i procent** | Rättar den oidiomatiska direktöversättningen Lastprocent. Källfältet heter loadPercent; eftersom sensorn samtidigt är klassad som batteri dokumenteras storhetens exakta betydelse som uppföljningspunkt. |


## Granskning och QA

- Alla 120/120 rader har svensk text; pluralrader: 0; platshållaravvikelser: 0.
- `svlang skrivregler --enable-interpunktion`: 0 fynd. `svlang svengelska`: 0 fynd.
- Hunspell-SV: inga kvarvarande ordflaggor i den svenska batchtexten. PV1/PV2-etiketter och sammansättningar lades till i ordlistans arbetsgren, commit `16bbfac`; 20 tester passerar.
- Referensmålen kontrollerades via Lokalise API. TMX innehåller nu aktuell Lokalise-text med tydlig skillnad mellan redan befintliga liveverifierade värden och värden som ändrats och sparats: 50970 unika enheter, 120 nya, 0 uppdaterade. XML och alla 120 batchmål validerades. SHA-256: `fd01599826d93fb0b3f96a54b9ba85a375aa84df56305927499f4796a08942b1`.
- Lokalise `is_reviewed` visas fortfarande som `false`; tidigare försök med tillgänglig token gav HTTP 403. Själva textändringarna är sparade och återlästa, men verifieringsflaggan kan inte sättas med denna behörighet.
- Uppföljning: `storage_load_percentage` har källfältet `loadPercent`, medan källkoden klassar sensorn som batteri. **Belastning i procent** är vald för att undvika det oidiomatiska ”Lastprocent”; exakt Growatt-betydelse bör kontrolleras när upstream beskriver den tydligare.

Nästa Lokalise-position: **10598**. Home Assistant Core-granskningen fortsätter.
