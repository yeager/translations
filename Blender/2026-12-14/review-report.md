# Blender UI–manual-korrelation (sv), 2026-12-14

## Underlag

- Aktuell svensk Blender UI-export: [`blender-ui-sv.po`](https://projects.blender.org/blender/blender-ui-translations/raw/branch/main/sv/sv.po), PO-revision `2026-12-13 22:29+0000`, SHA-256 `2422481b3f0963eced58a72ed1862f04f8cc91d64bd4a99233da3f9cba0ad69f`.
- Aktuell svensk Blender Manual 5.3-export: [`blender-manual-sv.po`](https://projects.blender.org/blender/blender-manual-translations/raw/branch/main/sv/LC_MESSAGES/blender_manual.po), PO-revision `2026-12-14 07:58+0000`, SHA-256 `21a6f804d8a8da75aa2d9fcd130bb2dcefc56c7e05487d05ce4f3092ed131ee4`.
- Måltexterna för de tre termraderna kontrollerades också i Blender Translate och sparades där.

## Verifierade korrigeringar

| Källtext | Tidigare manualmål | UI-belagt mål | Manualkontext |
|---|---|---|---|
| `Material Slots` | `Materialautomater` | `Materialplatser` | Grease Pencil-material och materialtilldelning |
| `Texture Slots` | `Texturautomater` | `Texturplatser` | Texturmålningens verktygsinställningar |
| `Source Clone Slot` | `Källa Klon Plats` | `Källplats för kloning` | Penselns klonkälla |
| `data-block` i Action-prosa | `data-block` | `datablock` | RST-termroll i animation/actions |

“Slot” betyder här en plats/post i Blenders gränssnitt. Det ska inte bli “automat”. I animationens Action-system bevaras den etablerade facktermen `slot`/`slotar`; valet beror på UI-kontexten och ska inte normaliseras blint. Produkt- och API-identifierare samt RST-länkar lämnades orörda.

De tre saknade manualtermerna är nu sparade i Blender Translate. Även den tidigare granskade `data-block`-raden har kontrollerats där; dess RST-referenser behölls. PO-deltafilen bredvid rapporten innehåller dessa fyra rader.

## Termverktyg och TM

Blender-terminologidatabasen hade redan `Materialplatser` och `Texturplatser`, men posten för `Source Clone Slot` var inaktuell. Den rättades till UI-belagd form. Blender-TMX:en innehöll redan rätt mål för de tre slot-termerna; den uppdaterades med `datablock` i den granskade Action-raden.

## Arbetsregel framåt

Vid Blender-manualgranskning jämförs produktetiketter och funktionsnamn mot aktuell svensk UI-export före beslut. Manualens löptext formuleras idiomatiskt på svenska, men citerade UI-etiketter följer gränssnittet. Samma engelska ord kan få olika svenska former i olika funktioner; varje ändring kräver källrad och kontext.
