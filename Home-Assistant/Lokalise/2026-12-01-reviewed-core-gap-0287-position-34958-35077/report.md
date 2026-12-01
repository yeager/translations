# Home Assistant Core – batch 0287

- **Positioner:** 34 958–35 077 (120/120). Nästa position: **35 078**.
- **Lokalise:** projekt `130246255a974bd3b5e8a1.51616605`; alla 120 poster API-lästes tillbaka efter ändringarna och har `is_unverified=false`.
- **Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.
- **Index:** uppdaterad Lokalise-ordning 2026-12-01, 77 927 nycklar; 42 849 positioner återstår före full indextäckning. Detta är indexpositioner, inte antal unika ogranskade strängar.
- **Källkontroll:** 119 direkta källträffar, 1 referens; samtliga 120 hade tidigare rapport-/snapshotspår. Inga tomma mål, pluralposter eller platshållarmissar.
- **Ändringar:** 26 sparade och API-lästlästa; 93 direkta värden verifierade utan ändring; 1 referensägare live-verifierad.
- **Kvarstående osäkerhet:** `component::miele::entity::sensor::program_id::state::meat_for_soup_back_or_top_rib` behölls som `Kött till soppa (rygg eller revbensspjäll)`. ”Top rib” motsvarar inte entydigt en svensk styckningsdetalj i tillgängliga svenska källor; följ upp med Miele-produktkontext innan ändring.

## Ändringar som sparades

Alla fullständiga nycklar, befintliga texter, API-lästlästa värden och motiveringar finns i [`rows.md`](rows.md) och [`review-rows.json`](review-rows.json). Ändringarna avser Mieles programnamn, ingrediensformer, benämningen `parisermorötter`, serien med kokpäron, frukt-/grönsaksformer, paella-versalisering och kongruensen i polentaetiketter.

## Tidigare granskning och dubblettkontroll

Jämförelse gjordes med rapporterna `2026-11-26-reviewed-core-34937-35056.json` och `2026-11-26-reviewed-core-35057-35176.json`, samt den aktuella Lokalise-snapshoten. Alla 120 poster har befintligt granskningsspår. Historiska värdeskillnader finns i [`historical-differences.json`](historical-differences.json); tidigare `saved-and-read-back`-poster skrevs inte över en gång till. Raden för halverade nektariner/persikor var redan ändrad efter tidigare rapport men förbättrades eftersom den aktuella texten fortfarande var grammatiskt ojämn.

## Verktygs- och terminologikontroll

- `svlang svengelska` och `svlang skrivregler`: inga anglicism- eller skrivregelsträffar i ändringsförslagen. `svlang check` noterade endast att `parisermorötter` saknas i sin frekvenslista; ordet stöds av svensk foodservice-användning och Hunspell-ordlistan kompletterades.
- Hunspell flaggade först `Parisermorötter`; ordet lades till i både huvud- och utökad ordlista med regressionstest. `test_build.py`: 13 testfall passerade, däribland 14 subtester för stavningsordlistorna. Hunspell flaggar nu inga ord i ändringslistan. Ingen paketrelease gjordes.
- `swedish-foss-terminology` Home Assistant-TBX har ingen direkt termpost för de Miele-specifika programnamnen i detta intervall; Mieles svenska produkt- och supportsidor användes för sådana etiketter.
- Svensk Miele-källa: [Menytillagning](https://www.miele.se/product/12091760/handtagslos-kompakt-angugn-med-farsk-och-spillvattenanslutning-dgc-7845-hcx-pro-obsidiansvart), [mjölkledning och rengöring](https://www.miele.se/support/customer-assistance/kaffe-939/alla_kategorier/mjoelkskummet_inte_varmt_eller_flytande-92126315915), [Varmluft plus och Över- och undervärme](https://www.miele.se/support/customer-assistance/ugn-930/alla_kategorier/maten_foer_torr-91168745355). Svensk foodservice-listning använder [parisermorötter](https://slideum.com/doc/4947346/ladda-ned-r%C3%A4tt-7--2012---dafg%C3%A5rd-restauranggrossisten). Styckningsreferens: [Svenskt Kött](https://svensktkott.se/kottskolan/att-valja-styckningsdetalj/).

## TMX

Uppdaterad TMX är enbart i `yeager/swedish-tm`-roten: `sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx`. Alla 120 befintliga enheter fick ny verifieringsmetadata; 26 svenska segment rättades. Ingen enhet saknades i TMX. Validator: **64 400 poster**, varav 63 217 Lokalise-ID:n och 1 183 äldre källnyckel-ID:n. SHA-256: `d1d69ab946a3f91ba6baa093712cbef4b7b8d808dcb8af0cc4d95deb813cdd5c`. Alla HA/MA TMX ligger kvar i repositoryts rot; inga nya TMX placerades i undermappar.

## Status

Granskningen fortsätter. Detta block täcker inte hela Home Assistant Core. Nästa råindexposition är **35 078**. Uppföljning krävs för köttstycket ovan; resterande block fortsätter rad för rad mot den uppdaterade indexlistan.
