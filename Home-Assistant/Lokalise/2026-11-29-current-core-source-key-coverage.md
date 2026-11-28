# Avstämning av aktuella HA Core-nycklar – 2026-11-29

Källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Lokalise-projekt `130246255a974bd3b5e8a1.51616605`.

## Resultat

- Aktuella källnycklar: **68 569**.
- Exakt nyckelnamn med engelsk och svensk text: **68 366**.
- **198** poster har redan sparade EN/SV-texter men nyckelnamnet innehåller ett extra kolon (`:::`) i terminalvärdet. Dessa är inte tomma översättningar.
- **5** nycklar saknas faktiskt i Lokalise; svenska mål finns bara som lokala förslag.
- Om administratör rättar de 198 nyckelnamnen blir den matchande täckningen **68 564/68 569**; fem nycklar återstår att skapa.

## Behörighet

API-kontot är medlem utan `Manage keys`. Lokalises API kräver administratörsrättigheten för att byta namn på eller skapa nycklar. Därför går det inte att registrera rätt nyckelnamn eller lägga in de fem luckorna med nuvarande behörighet. Översättningstexten för 198 existerande rader är redan sparad; de fem förslagen är inte sparade.

## Fem verkligt saknade nycklar

| Fullständig nyckel | Engelska | Lokalt svenskt förslag | Status |
|---|---|---|---|
| `component::denon_rs232::selector::model::options::other` | Other | Övrigt | Ej sparat; contextual-tm-selection |
| `component::lametric::selector::sound::options::win2` | Win 2 | Vinstljud 2 | Ej sparat; local-proposal |
| `component::light::services::turn_on::fields::rgbw_color::description` | The color in RGBW format. A list of four integers between 0 and 255 representing the values of red, green, blue, and white. | Färgen i RGBW-format, angiven som en lista med fyra heltal mellan 0 och 255 för värdena rött, grönt, blått och vitt. | Ej sparat; local-proposal |
| `component::roborock::entity::select::cleaning_cycles::state::one` | 1x | 1 gång | Ej sparat; local-proposal |
| `component::roborock::entity::select::cleaning_cycles::state::two` | 2x | 2 gånger | Ej sparat; local-proposal |

## 198 poster med felaktigt nyckelnamn

Fullständig nyckel, faktisk Lokalise-nyckel, IDs och aktuell EN/SV-text finns rad för rad i `2026-11-29-current-core-key-reconciliation.json`. Nyckel-ID och text återlästes från Lokalise API.
