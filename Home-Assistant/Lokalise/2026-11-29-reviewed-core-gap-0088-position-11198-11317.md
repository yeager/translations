# Home Assistant Core, batch 88: position 11198–11317

## Omfattning

120 Lokalise-nycklar hämtades på nytt och granskades rad för rad mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Samtliga 120 motsvarar aktuella färgnamn i `light/strings.json`; alla har tidigare rapporttäckning. Inga referenser, platshållare, pluralposter, tomma mål eller avvikelser mellan aktuell engelsk källtext och Lokalise hittades.

## Ändringar sparade i Lokalise

De 25 ändringarna nedan PUT-sparades och återlästes från Lokalise.

| Position | Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---:|---|---|---|---|
| 11199 | `component::light::selector::color_name::options::cornflowerblue` | Blåklintsblå | **Kornblå** | Den granskade svenska färgterminologin använder kornblå för cornflower blue; det är en etableradare och kortare svensk färgbeteckning. |
| 11201 | `component::light::selector::color_name::options::crimson` | Blodröd | **Karmosinröd** | Svensk-FOSS-termbanken anger karmosinröd för den särskilda crimson-nyansen; blodröd är bredare och ändrar färgtonen. |
| 11202 | `component::light::selector::color_name::options::cyan` | Cyan | **Turkos** | Svensk-FOSS-termbanken använder turkos för Cyan; samma term används nu för den likvärdiga Aqua-färgen. |
| 11204 | `component::light::selector::color_name::options::darkcyan` | Mörk cyan | **Mörkcyan** | Följer Svensk-FOSS-termbankens sammansättning mörkcyan för dark cyan. |
| 11209 | `component::light::selector::color_name::options::darkkhaki` | Mörk khaki | **Mörk kaki** | Svensk-FOSS-termbanken använder den svenska stavningen kaki i färgnamnet dark khaki. |
| 11228 | `component::light::selector::color_name::options::floralwhite` | Blomstervit | **Blomvit** | The reviewed Inkscape palette uses the concise Swedish color adjective blomvit for Floral white. |
| 11230 | `component::light::selector::color_name::options::fuchsia` | Fuchsia | **Magenta** | CSS-färgen fuchsia och magenta har samma RGB-värde; FOSS-termbanken använder magenta för fuchsia. |
| 11245 | `component::light::selector::color_name::options::khaki` | Khaki | **Kaki** | Svensk-FOSS-termbanken anger kaki som svensk stavning av färgnamnet khaki. |
| 11247 | `component::light::selector::color_name::options::lavenderblush` | Lavendelrouge | **Lavendelrodnad** | Byter ut det blandade fransk-svenska ”rouge” mot termbankens svenska färgbeteckning. |
| 11252 | `component::light::selector::color_name::options::lightcyan` | Ljus cyan | **Ljusturkos** | Cyan återges som turkos enligt FOSS-termvalet för dessa CSS-färgnamn; den ljusa färgvarianten blir ljusturkos. |
| 11253 | `component::light::selector::color_name::options::lightgoldenrodyellow` | Ljus gullrisgul | **Ljust gullrisgul** | Matches the verified Swedish-FOSS palette term for Light goldenrod yellow, including correct adverbial inflection of ljust. |
| 11265 | `component::light::selector::color_name::options::lime` | Lime | **Limegrön** | CSS lime är den klart gröna färgen (#00FF00); limegrön skiljer färgnamnet från frukten och följer den granskade palettöversättningen. |
| 11270 | `component::light::selector::color_name::options::mediumaquamarine` | Medium akvamarin | **Mellanakvamarin** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11271 | `component::light::selector::color_name::options::mediumblue` | Mediumblå | **Mellanblå** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11272 | `component::light::selector::color_name::options::mediumorchid` | Medium orkidé | **Mellanorkidé** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11273 | `component::light::selector::color_name::options::mediumpurple` | Mediumlila | **Mellanlila** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11274 | `component::light::selector::color_name::options::mediumseagreen` | Medium havsgrön | **Mellanhavsgrön** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11275 | `component::light::selector::color_name::options::mediumslateblue` | Medium skifferblå | **Mellanskifferblå** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11276 | `component::light::selector::color_name::options::mediumspringgreen` | Medium vårgrön | **Mellanvårgrön** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11277 | `component::light::selector::color_name::options::mediumturquoise` | Medium turkos | **Mellanturkos** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11278 | `component::light::selector::color_name::options::mediumvioletred` | Medium lilaröd | **Mellanviolettröd** | Ersätter det oöversatta medium med termbankens svenska prefix mellan-. |
| 11295 | `component::light::selector::color_name::options::palevioletred` | Blek lilaröd | **Blek violettröd** | Preserves violet as the source hue; lila changes it to purple and is not the same color family. |
| 11296 | `component::light::selector::color_name::options::papayawhip` | Papayagrädde | **Papayavisp** | Följer termbankens svenska sammansättning för namnet på denna ljusa papayafärg. |
| 11301 | `component::light::selector::color_name::options::powderblue` | Puderblå | **Pulverblå** | The Swedish-FOSS terminology corpus uses pulverblå for Powder blue. |
| 11304 | `component::light::selector::color_name::options::rosybrown` | Rosig brun | **Rosenbrun** | Rosig brun beskriver en persons hy; rosenbrun är en etablerad svensk färgbeteckning för rosy brown. |

## Terminologi och verktyg

- CSS-färgnamn jämfördes med de granskade svenska färgpaletterna i [Inkscape 1.4](https://github.com/yeager/translations/blob/28f276ff844b67262c73ea7d582b4540244a440e/Inkscape/inkscape-1.4-sv.po) och Svensk-FOSS-termbanken. Termbanken styrde särskilt `kornblå`, `karmosinröd`, `Mörkcyan`, `Mörk kaki`, `Kaki`, de nio `Mellan…`-färgerna, `Lavendelrodnad`, `Mellanturkos`, `Mellanviolettröd`, `Limegrön`, `Papayavisp` och `Rosenbrun`. Cyan översätts till `Turkos`, samma val som Aqua i föregående batch.
- Några källnamn är tekniska CSS-färgidentifierare med specifika RGB-värden; termbanksförslag granskades mot palettkontexten och infördes inte automatiskt.
- Hunspell-SV saknade flera svenska färgsammansättningar. **Blomvit, Dimrosa, Djuprosa, Gainsboro-grå, Mellanlila, Papayavisp, Rosenbrun** och **gullrisgul** (med små bokstäver där de ingår i sammansättningar) lades till i båda ordlistorna och i regressionstester.

## Validering och minne

- Svenska mål: 120/120 ifyllda; tomma 0; pluralposter 0; platshållare 120/120. Källtextmatchning 120/120.
- `svlang skrivregler` och `svlang svengelska`: inga fynd.
- Hunspell-SV: inga okända ord i måltexterna; 20 testfall passerar. Ordlistan är uppdaterad på `codex/ha-core-terms-20261129` (`c1d2c0c`); ingen paketrelease skapades.
- Home Assistant-kanonisk TMX uppdaterades för alla 120 nycklar; XML, unika TUID, engelska/svenska segment och lokaliserade värden verifierades. **{len(alltu)}** poster, {added} nya och {updated} uppdaterade/återverifierade. SHA-256 `{sha}`.
- Lokalise-texterna är sparade och återlästa. `is_reviewed`-flaggan är inte tillgänglig med aktuell API-roll (tidigare HTTP 403).

Nästa position: **11318**. Core-granskningen fortsätter.
