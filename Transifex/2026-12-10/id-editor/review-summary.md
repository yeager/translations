# iD Editor — svensk granskning i arbete

Datum: 2026-12-10  
Transifex-projekt: `o:openstreetmap:p:id-editor`

## Live-täckning

API-statistiken visar **9 640/9 640 strängar översatta**, 0 tomma. Reviewer-status är 0 för alla resurser eftersom kontot har översättarroll i iD Editor-teamet; Transifex reviewer-flaggan kan inte sättas med den rollen.

## Granskning hittills

- Alla 9 640 käll- och målpar hämtades och jämfördes med live-data och tillgänglig Transifex-TM.
- **16 tomma strängar** kompletterades (6 hjälprader/kortkommandon och 10 nya lekplatsnamn/sökord).
- **220 befintliga målsträngar** ändrades och API-lästes tillbaka: 82 språkliga/terminologiska rättningar och 138 borttagna mål-only slutblanksteg.
- Totalt **236 unika strängar** är sparade, återlästa och inkluderade i `id-editor-reviewed-236.tmx`.
- En verifierad källtextmiss rapporterades i [osm-community-index#895](https://github.com/osmlab/osm-community-index/issues/895): `techno;ogy` i AbsuMappersTeam-beskrivningen.

Detta är en pågående radgranskning. De övriga **9 404 raderna** behöver fortfarande semantisk genomgång. TM och automatiska kontroller hjälper till att hitta avvikelser men räknas inte som manuell radgranskning.

## Kvalitetskontroller

- `l10n-lint`: 9640 poster, 0 fel och 327 varningar kvar efter rättning. Varningarna innehåller framför allt synonymfält, längd-/interpunktionsheuristik och formatvärden som måste bedömas i sammanhang.
- `svlang skrivregler`: 91 flaggningar i hela live-katalogen (85 interpunktions-/typografiflaggningar).
- `svlang svengelska`: 187 träffar i hela live-katalogen, däribland OSM:s `feature`-platshållare, tekniska termer och community-data. De behöver fortsatt kontextgranskning.
- `hunspell-sv` utökat lexikon: 2 702 distinkta flaggade former i hela katalogen; många är platshållare, varumärken, namn, taggvärden och facktermer. Inga ord lades till i Hunspell utan verifiering.
- `swedish-tm`: 279 unika exakta källmatchningar hittades i befintlig Transifex-TM. 45 källor har flera målvarianter, så kontext avgör; TM-träffar användes som referens och inte som automatisk ersättning.

Filerna `id-editor-all-live.json`, `id-editor-stats-final.json`, `l10n-lint-final.json`, `svlang-*-final.txt`, `hunspell-flags-final.txt` och readbackfilerna innehåller radunderlagen.
