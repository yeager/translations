# Home Assistant Core – granskning 0285

Datum: 2026-12-01 · Lokalise-positioner 34 718–34 837 · Core-källa `/home/yeager/Dokument/ChatGPT/l10n/sources/home-assistant-core-current` revision `45570187c1096169efe67aad1dcf0890aef6f935`.

## Granskning och kontroll

- 120/120 poster granskade rad för rad mot tidigare rapporter, aktuell Core-källögonblicksbild och livevärden från Lokalise. Alla 120 fanns i tidigare rapportmaterial; dubbelgranskning gjordes för att stämma av senare förändringar.
- Källutfall: 111 exakta källmatchningar, 4 referenser och 5 äldre nycklar utan exakt aktiv källsökväg. Alla fyra referensmål jämfördes via Lokalise API; samtliga engelska och svenska värden matchade.
- Alla 120 mål hämtades tillbaka från API efter granskningen: 120/120 `is_unverified=false`; tomma mål 0, pluralformer 0, platshållaravvikelser 0.
- Åtta ändringar sparades i Lokalise och verifierades med API-readback. 112 strängar behölls; de fem äldre sökvägsfallen dokumenteras som uppföljningar.
- Jämförelse med den tidigare rapporten för position 34 697–34 816 gav 26 värdeskillnader. Av dessa var 19 redan dokumenterade som sparade i den tidigare rapporten. De sju tidigare markerade `needs-review` granskades på nytt och samtliga sju ändrades nu. En ytterligare tidigare sparad etikett för aprikoser fick en grammatisk förfining. Nyckeln för bröddumplingar och matlagningssätt är översatt till svensk verbfras. Full jämförelse finns i `historical-differences.json`.
- `svlang`: inga anglicismer eller skrivregelfel. Naturlighetsanalysens längdvarning berodde på en fil med korta etiketter separerade som löptext; enskild radgranskning fann inget meningslängdsproblem. Hunspell flaggade produktnamn, främmande maträttsnamn, akronymer och tekniska sammansättningar; inga säkra stavfel hittades. FOSS-terminbanken bekräftar `artichoke → kronärtskocka`.
- TMX uppdaterades i repo-roten: åtta befintliga enheter korrigerade, fem äldre sökvägsfall tillagda med tydlig uppföljningsstatus och samtliga 120 enheter daterade/återverifierade. Validering: 64 398 poster; 63 215 Lokalise-ID:n och 1 183 äldre nyckel-ID:n. SHA-256: `a67179b6f8373cfae3328a2848ce5851fb3266a669314effbb5d14e0a8292935`.
- Verifierat att HA- och MA-TMX-filerna ligger direkt i roten av `yeager/swedish-tm`; inga HA/MA-TMX-filer ligger i produktundermappar. Ingen verktygsändring eller release behövdes.
- Nästa råindexposition: **34 838**. Core-granskningen fortsätter och är inte färdig.

## Sparade ändringar

| Lokalise-position | Fullständig nyckel | Före | Efter | Kommentar |
|---:|---|---|---|---|
| 34740 | `component::miele::entity::sensor::program_id::state::apples_diced` | Äpplen (i tärningar) | Äpplen (tärnade) | Ändrad och återläst från Lokalise API. Ändrat till samma kompakta adjektivform som övriga programnamn: tärnade. |
| 34741 | `component::miele::entity::sensor::program_id::state::apples_halved` | Äpplen (halvor) | Äpplen (halverade) | Ändrad och återläst från Lokalise API. ”Halvor” var en ofullständig fras; halverade är naturlig programetikett. |
| 34747 | `component::miele::entity::sensor::program_id::state::apricots_halved_skinning` | Aprikoser (halvor, skalning) | Aprikoser (halverade, skalade) | Ändrad och återläst från Lokalise API. Källans tillagningssätt återges med parallella particip: halverade, skalade. |
| 34748 | `component::miele::entity::sensor::program_id::state::apricots_halved_steam_cooking` | Aprikoser (halvor, ångkokas) | Aprikoser (halverade, ångkokta) | Ändrad och återläst från Lokalise API. Källans tillagningssätt återges med parallella particip: halverade, ångkokta. |
| 34750 | `component::miele::entity::sensor::program_id::state::apricots_wedges` | Aprikoser (klyftor) | Aprikoser (i klyftor) | Ändrad och återläst från Lokalise API. ”I klyftor” gör pluralformen idiomatisk och fullständig. |
| 34751 | `component::miele::entity::sensor::program_id::state::artichokes_large` | Kronärtskockor stora | Kronärtskockor (stora) | Ändrad och återläst från Lokalise API. Parentesform synkad med intilliggande medelstora artiskocker. |
| 34753 | `component::miele::entity::sensor::program_id::state::artichokes_small` | Kronärtskockor små | Kronärtskockor (små) | Ändrad och återläst från Lokalise API. Parentesform synkad med intilliggande medelstora artiskocker. |
| 34790 | `component::miele::entity::sensor::program_id::state::bread_dumplings_boil_in_the_bag` | Bröddumplings (koka-i-påse) | Bröddumplingar (kokas i påse) | Ändrad och återläst från Lokalise API. Ersätter engelsknära bindestreckskonstruktion med svensk verbfras; bröddumplingar används konsekvent i programnamnet. |

## Källuppföljning

- `component::shelly::options::abort::zigbee_enabled` — aktuell källsökväg saknas; strängen behålls och ingen källuppdatering antas.
- `component::miele::entity::binary_sensor::door::name` — aktuell källsökväg saknas; strängen behålls och ingen källuppdatering antas.
- `component::miele::entity::sensor::program_id::state::1_tray` — aktuell källsökväg saknas; strängen behålls och ingen källuppdatering antas.
- `component::miele::entity::sensor::program_id::state::2_trays` — aktuell källsökväg saknas; strängen behålls och ingen källuppdatering antas.
- `component::miele::entity::sensor::program_id::state::baking_tray` — aktuell källsökväg saknas; strängen behålls och ingen källuppdatering antas.

## Rad för rad

Se [`rows.md`](rows.md) för alla 120 poster med källa, måltext, status och anmärkning. Alla fullständiga nycklar och API-ID:n finns i [`0285-details.json`](0285-details.json).
