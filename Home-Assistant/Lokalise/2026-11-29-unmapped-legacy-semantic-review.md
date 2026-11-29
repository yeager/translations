# Semantisk kontroll av äldre HA-nycklar mot aktuell Core

Datum: 2026-11-29

Underlaget jämför äldre Lokalise-nycklar mot aktuella strängar i upstream-revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Mappningarna visar semantisk motsvarighet, inte att nyckelvärden automatiskt kan slås ihop. Plugwise-kylning och uppvärmning är live-återlästa efter sparning; övriga jämförelsevärden är från dokumenterad API-snapshot. Fullständiga nycklar och källbevis finns i `2026-11-29-unmapped-legacy-semantic-mappings.json`.

## Skillnader, rad för rad

| Äldre nyckel → aktuell nyckel | Äldre svenska → aktuellt mål | Kommentar |
|---|---|---|
| ClimaCell pollen `high` → Tomorrow.io `pollen_index::high` | Högt → Hög | Behåll Hög: pollenindex är en nivå (utrum), och aktuell sträng återanvänder `common::state::high`. |
| ClimaCell pollen `low` → Tomorrow.io `pollen_index::low` | Lågt → Låg | Behåll Låg, i linje med indexnivån och den gemensamma referensen. |
| ClimaCell pollen `none` → Tomorrow.io `pollen_index::none` | Inget → Ingen | Ingen passar underförstått pollen/indexmängd. Kontrollera UI-etiketten om komponenten i stället visar ett explicit neutrumsubstantiv. |
| ClimaCell pollen `very_high` → Tomorrow.io `pollen_index::very_high` | Väldigt högt → Väldigt hög | Behåll Väldigt hög enligt `common::state::very_high` och indexets genus. |
| ClimaCell pollen `very_low` → Tomorrow.io `pollen_index::very_low` | Väldigt lågt → Väldigt låg | Behåll Väldigt låg enligt `common::state::very_low` och indexets genus. |
| Miele plate state `:::110` → `plate_step_warm` | Uppvärmning → Varmhållning | **Osäkert:** “Warming” kan betyda uppvärmning eller varmhållning. Kontrollera Mieles enum-/produktdefinition innan ändring. |
| Miele plate state `:::217` → `plate_step_boost_2` | Boost → Boost 2 | Behåll Boost 2: aktuell källtext har uttryckligen nivånumret; äldre text tappar det. |
| Miele plate state `:::220` → `plate_step_warm` | Uppvärmning → Varmhållning | **Osäkert:** samma enumvärde som `:::110`; produktdefinition behövs för att avgöra om varmhållning är rätt. |
| Plugwise regulation `bleeding_cold` | Riktigt kallt → Avluftning, kallt | **Osäkert:** “Bleeding” kan avse avluftning/avtappning eller en särskild krets. Kontrollera produktbeskrivning och funktion före ändring. |
| Plugwise regulation `bleeding_hot` | Riktigt varmt → Avluftning, varmt | **Osäkert:** samma valfamilj som `bleeding_cold`; kontrollera funktion och parallell terminologi. |
| Plugwise regulation `cooling` | Kylning → Kyler | Korrigerat och sparat. Delad källreferens pekar på HVAC-åtgärden `cooling`; ägaren säger “Kyler”. Lokalise API läste tillbaka värdet och TM har uppdaterats. |
| Plugwise regulation `heating` | Uppvärmning → Värmer | Korrigerat och sparat. Delad källreferens pekar på HVAC-åtgärden `heating`; ägaren säger “Värmer”. Lokalise API läste tillbaka värdet och TM har uppdaterats. |
| SMHI precipitation category `:::2` → `rain_snow_mixed` | Snö och regn → Snöblandat regn | Behåll Snöblandat regn: naturlig svensk väderterm för blandad nederbörd; äldre form kan låta som två separata fenomen. |
| NAM CAQI `very high` → PMSx003 current state | Mycket hög → Väldigt hög | Behåll Väldigt hög; aktuell text återanvänder `common::state::very_high`. |
| NAM CAQI `very high` → SDS011 current state | Mycket hög → Väldigt hög | Samma delade referensmål som övriga NAM-sensorer; behåll Väldigt hög. |
| NAM CAQI `very high` → SPS30 current state | Mycket hög → Väldigt hög | Samma delade referensmål; behåll Väldigt hög. |
| NAM CAQI `very low` → PMSx003 current state | Mycket låg → Väldigt låg | Behåll Väldigt låg enligt `common::state::very_low`. |
| NAM CAQI `very low` → SDS011 current state | Mycket låg → Väldigt låg | Samma delade referensmål som övriga NAM-sensorer; behåll Väldigt låg. |
| NAM CAQI `very low` → SPS30 current state | Mycket låg → Väldigt låg | Samma delade referensmål; behåll Väldigt låg. |
| HomeWizard migrate `network_error` → config `network_error` | Det gick inte att ansluta → Enheten går inte att nå. Kontrollera att du har angett rätt IP-adress och att enheten är tillgänglig i ditt nätverk. | Behåll aktuell längre översättning: källan ändrades från “Failed to connect” till konkret IP-/nätverksråd. Texterna är inte likvärdiga. |

## Resultat

- 91 äldre/aktuella par över 89 aktuella nycklar jämfördes: 71 har identiskt svenskt mål, 20 skiljer sig.
- Alla 20 skillnader har kommentar ovan. De enda tydliga korrigeringarna i aktuella mål var Plugwise `cooling` och `heating`; båda är sparade och återlästa.
- Miele `Warming` och Plugwise `Bleeding cold/hot` är markerade för produktkontextkontroll.
- Innan Plugwise-korrigeringarna matchade 25 av 27 aktuella referenser sina ägare. Efter sparning matchar samtliga 27.
- Av 116 extra äldre poster vid första inventeringen har 81 fått en semantisk motsvarighet. 35 saknar fortfarande både historisk källträff och sådan mappning.
