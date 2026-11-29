# HA Core: avstämning av 203 källnycklar – 2026-11-29

Källrevision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`; aktuellt Lokalise-index den 2026-11-29. Alla källnycklar i avvikelselistan är kontrollerade mot `strings.json`, nyckelindex och tidigare granskningsdata.

## Resultat

- **68 366** nycklar matchar exakt och har engelsk och svensk text.
- **198** översättningspar finns under nycklar med extra terminalt kolon (`:::`); texten finns redan, nyckelnamnen behöver rättas.
- **4** källblad täcks av befintlig options-/pluralnyckel eller referensmål.
- **1** nyckel saknas faktiskt: LaMetric `Win 2`. Förslag: **Vinst 2**, parallellt med befintliga `Win 1` → `Vinst 1`.
- Effektiv täckning är **68 568/68 569**. Konto saknar `Manage keys`, så administratör krävs för 198 namnändringar och att skapa en nyckel.

## Den enda verkliga luckan

| Fullständig nyckel | EN | Svenskt förslag | Kommentar |
|---|---|---|---|
| `component::lametric::selector::sound::options::win2` | Win 2 | Vinst 2 | LaMetric-alternativet ”Win 2” är parallellt med den befintliga översättningen ”Win 1” → ”Vinst 1”. Lämna 2 oförändrat. |

## Fyra källblad som redan täcks

| Källblad | Befintlig Lokalise-nyckel | Svensk täckning |
|---|---|---|
| `component::denon_rs232::selector::model::options::other` | `component::denon_rs232::selector::model::options` | Annat |
| `component::light::services::turn_on::fields::rgbw_color::description` | `component::light::common::field_rgbw_color_description` | Färgen i RGBW-format. En lista med fyra heltal mellan 0 och 255 som representerar värdena för rött, grönt, blått och vitt. |
| `component::roborock::entity::select::cleaning_cycles::state::one` | `component::roborock::entity::select::cleaning_cycles::state` | one: 1×; other (source two): 2× |
| `component::roborock::entity::select::cleaning_cycles::state::two` | `component::roborock::entity::select::cleaning_cycles::state` | one: 1×; other (source two): 2× |

## Nycklar med extra kolon

Alla 198 poster med faktisk nyckel, key-ID, engelska/svenska texter och translation-ID:n finns i `2026-11-29-current-core-key-reconciliation.json` och API-återläsningen `2026-11-29-malformed-key-name-api-readback.json`.
