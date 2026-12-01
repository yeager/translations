# Osäkerheter och uppföljning – batch 0292

- **Måttlig säkerhet:** `component::teslemetry::entity::sensor::bms_state::state::weld`. Föreslaget/sparat: `Fastsvetsade kontaktorer`. HA:s källkod använder bara enumvärdet `Weld`; Teslas BMS-varningsbeskrivning kopplar motsvarande läge till fastsvetsade kontaktorer. Kontrollera mot en officiell Tesla-diagnostikbeskrivning om sådan går att hitta.
- **Äldre källsökvägar:** `component::teslemetry::entity::sensor::di_state_f::state::unavailable`, `...di_state_r...`, `...di_state_rel...` och `...di_state_rer...` saknar exakta aktiva källnoder. Alla fyra har verifierats som äldre alias till `component::teslemetry::common::unavailable` (`Unavailable` → `Otillgänglig`). Behålls endast i rapporten; de läggs inte till som aktiva TMX-källnycklar.
- **Referenser:** 35/35 värden matchar liveägare efter ändring. Inget olöst referensmål hittades.
