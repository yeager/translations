# HA Core: granskning av 203 nyckelavvikelser

Källrevision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Alla 203 aktuella källnycklar är radvis avstämda mot färsk Lokalise-API-data och aktuell källtext.

## Status

- 198: översättning finns redan i Lokalise under nyckelnamn med extra `:` (sista `:::`). Källtexten matchar aktuell upstream och svensk måltext är ifylld. Ingen ny översättning ska skapas; administratör behöver rätta nyckelnamnet.
- 5: nyckeln saknas faktiskt. Svenska mål nedan är förslag och är inte sparade.
- Konto saknar Lokalise `Manage keys`, vilket krävs för namnändring och nyckelskapande.
- API-färsk återläsning per faktisk Lokalise-key ID, engelsk translation ID och svensk translation ID finns i `2026-11-29-current-core-key-reconciliation.json`.

## De fem saknade nycklarna

| Fullständig nyckel | EN | Svenskt förslag | Kommentar |
|---|---|---|---|
| `component::denon_rs232::selector::model::options::other` | Other | Övrigt | Befintlig TM har både ”Annat” och ”Övrigt”; välj ”Övrigt” som fristående alternativ för annan modell. |
| `component::lametric::selector::sound::options::win2` | Win 2 | Vinstljud 2 | LaMetric-ljudalternativ; syskonvärdet ”Win 1” talar för ett namngivet vinstljud. Förslaget kräver kontroll i enhetens ljudlista. |
| `component::light::services::turn_on::fields::rgbw_color::description` | The color in RGBW format. A list of four integers between 0 and 255 representing the values of red, green, blue, and white. | Färgen i RGBW-format, angiven som en lista med fyra heltal mellan 0 och 255 för värdena rött, grönt, blått och vitt. | Översatt efter integrationskontext. Detta är ett lokalt förslag, inte en måltext sparad i Lokalise. |
| `component::roborock::entity::select::cleaning_cycles::state::one` | 1x | 1 gång | Roborock: rengöringscykelns antal; ”gång/gånger” gör multiplikatorn idiomatisk på svenska. |
| `component::roborock::entity::select::cleaning_cycles::state::two` | 2x | 2 gånger | Roborock: rengöringscykelns antal; ”gång/gånger” gör multiplikatorn idiomatisk på svenska. |

## Övriga poster

De 198 raderna är samtliga listade i JSON-underlaget med fullständig förväntad nyckel, faktiskt Lokalise-nyckelnamn, key ID, engelsk/svensk text och translation-ID:n. 48 poster saknade tidigare radgranskningsnotering; de har granskats mot kontext. Två HDFury-fel har sparats och API-återlästs; deras nya måltexter finns i TMX.
