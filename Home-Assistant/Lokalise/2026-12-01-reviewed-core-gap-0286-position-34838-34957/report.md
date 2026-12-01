# Home Assistant Core – granskning 0286

Datum: 2026-12-01 · Lokalise-positioner 34 838–34 957 · Core-källa `/home/yeager/Dokument/ChatGPT/l10n/sources/home-assistant-core-current` revision `45570187c1096169efe67aad1dcf0890aef6f935`.

## Granskning och kontroll

- 120/120 poster granskade rad för rad mot tidigare rapport, Core-källa och Lokalise API. Alla 120 hade tidigare rapportspår; tidigare arbete jämfördes och redan sparade ändringar upprepades inte.
- Källutfall: 118 exakta källmatchningar och 2 äldre nycklar utan exakt aktiv källsökväg. Referenser: 0. Alla engelska texter och svenska mål jämfördes; platshållaravvikelser 0.
- Alla 120 mål hämtades tillbaka efter granskningen: 120/120 `is_unverified=false`; tomma mål 0, pluralformer 0.
- Nio tydliga förbättringar sparades i Lokalise och verifierades med API-readback. 111 mål behölls.
- Jämförelse med rapporten 34 817–34 936 från 2026-11-26 gav 32 skillnader mot dess ursprungliga ögonblicksbild. 27 var redan markerade som sparade och kontrollerades utan att skrivas om. Fyra `needs-review` och ett äldre källavvikelsefall omprövades; samtliga fem korrigerades. Fyra ytterligare programetiketter förfinades efter att deras tidigare korrigeringar bekräftats. Full nyckelvis jämförelse finns i `historical-differences.json`.
- Språkverktyg: `svlang` fann inga anglicismer eller skrivregelfel. Filkontrollens längdvarning beror på att 120 separata programetiketter sammanfogades som en löptextmening. Hunspell markerade främmande maträtts-/sortnamn och fackord; inga säkra stavfel hittades. FOSS-termbanken gav ingen direkt post för dessa programtermer. Mieles svenska material använder *strykfri tvätt* för motsvarande programkategori och *Varmluft plus* för ugnsfunktionen; [Miele om textilvård](https://www.miele.se/c/textilier-och-textilvard-4128.htm) och [Mieles svenska ugnsmanual](https://www.miele.se/media/domestic_se/media/files/download/brochures/H626x-H646x-H6660-H6860-H6890.pdf#page=14). Kålrabbi är en egen svensk grödgrupp, skild från kålrot; se [Jordbruksverkets sortgrupper](https://jordbruksverket.se/vaxter/odling/utsade-och-registrering-av-vaxtsorter/registrering-av-nya-sorter-och-vaxtforadlarratter).
- TMX i repots rot uppdaterades: 9 enheter korrigerade, 2 äldre källuppföljningar tillagda, samtliga 120 återverifierade. Validering: 64 400 poster; 63 217 Lokalise-ID:n och 1 183 äldre källnyckel-ID:n. SHA-256: `c1692c3e169dd88539b5b5e4d07c5933df2b3eecd673222901066cebc219c53b`.
- HA- och MA-TMX ligger direkt i roten av `yeager/swedish-tm`; inga HA/MA-TMX-filer ligger i produktundermappar. Ingen verktygsändring eller release behövdes.
- Nästa råindexposition: **34 958**. Core-granskningen fortsätter och är inte färdig.

## Sparade ändringar

| Lokalise-position | Fullständig nyckel | Före | Efter | Kommentar |
|---:|---|---|---|---|
| 34847 | `component::miele::entity::sensor::program_id::state::christmas_pudding_cooking` | Julpudding (kokning) | Julpudding (tillagning) | ”Cooking” betyder tillagning, inte specifikt kokning. |
| 34895 | `component::miele::entity::sensor::program_id::state::endive_quartered` | Endivie (i fjärdedelar) | Endiv (i fjärdedelar) | Standardiserat till svensk huvudform ”endiv” i hela syskongruppen. |
| 34900 | `component::miele::entity::sensor::program_id::state::express_20` | Express 20' | Express 20 min | Skriver ut tidsenheten på svenska i stället för engelsk apostrofnotation. |
| 34904 | `component::miele::entity::sensor::program_id::state::fennel_halved` | Fänkål (halvor) | Fänkål (halverad) | ”Halvor” var ofullständigt; participformen anger tydligt beredningen. |
| 34906 | `component::miele::entity::sensor::program_id::state::fennel_strips` | Fänkål (strimlor) | Fänkål (strimlad) | Strimlad är en grammatisk beredningsbeskrivning som motsvarar källans strips. |
| 34914 | `component::miele::entity::sensor::program_id::state::gentle_minimum_iron` | Skonsamt strykfritt | Skonsam strykfri tvätt | Mieles svenska benämning för Minimum iron är strykfri tvätt; skonsam beskriver programvarianten. |
| 34915 | `component::miele::entity::sensor::program_id::state::gentle_smoothing` | Skonsam utjämning | Skonsam utslätning | Utslätning passar textilvård; utjämning betyder att göra jämnt/likvärdigt. |
| 34917 | `component::miele::entity::sensor::program_id::state::german_turnip_sliced` | Tysk kålrot (skivad) | Kålrabbi (skivad) | German turnip är kålrabbi, inte kålrot; samma rättelse finns redan för systernyckeln. Äldre sträng saknar exakt aktiv Core-källsökväg; följ upp i nästa källsynk. |
| 34930 | `component::miele::entity::sensor::program_id::state::green_cabbage_cut` | Vitkål (strimlad) | Vitkål (skuren) | Green cabbage motsvarar vitkål i detta sammanhang; ”skuren” bevarar källans allmänna cut. |

## Källuppföljning

- `component::miele::entity::sensor::program_id::state::german_turnip_sliced` — aktuell aktiv källsökväg saknas; strängen är livekontrollerad men följs upp mot nästa Core-källsync.
- `component::miele::entity::sensor::program_id::state::heat_crockery` — aktuell aktiv källsökväg saknas; strängen är livekontrollerad men följs upp mot nästa Core-källsync.

## Rad för rad

Se [`rows.md`](rows.md) för alla 120 poster. [`0286-details.json`](0286-details.json) innehåller fullständiga nycklar, API-ID:n och granskningsstatus.
