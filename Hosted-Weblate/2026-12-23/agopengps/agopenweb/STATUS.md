# AgOpenGPS / AgOpenWeb — svenska

Kontroll och ändring 2026-12-23. [Komponent i Hosted Weblate](https://hosted.weblate.org/projects/agopengps/agopenweb/sv/).

## Före arbetet

- Senaste AgOpenGPS-release: 6.8.6, 2026-08-17. AgOpenWeb-repot är aktivt; komponentens senaste commit var 2026-12-22 (`148aeab7da18b2470485eabb19be48b289a4f677`).
- Källfilen är JSON med 1 234 nycklar; grenen är `develop`. Projektets översättningsgranskning krävs, komponenten var olåst.
- Svenska före: 1 232/1 234 översatta (99,8 %), 0 fuzzy, 31 felkontroller, 5 förslag.

## Ändringar

- 2 nya översättningar: `+ = right, - = left` → `+ = höger, - = vänster`; `Distance from centerline` → `Avstånd från mittlinjen`.
- 3 befintliga översättningar rättade: `Differential` → `Differentiell` (A/D-omvandlare), `Lat/Lon Centre` → `Centrum (lat/long)`, `Texture Moves` → `Flytta texturen` (inställning som låter marktexturen följa med).
- Serverns läsning av samtliga fem ändrade enheter matchade exakt. Uppdateringen av `Latitude` till `Latitud` blockerades eftersom enheten är godkänd: Weblate svarade 403 (“Only reviewers can change approved strings”). Ett befintligt förslag `Latitud` finns från 2026-12-04; röstning svarade 403 eftersom förslagsröstning är avstängd.

## Efter arbetet

- 1 234/1 234 översatta (100 %), 0 fuzzy, 28 felkontroller, 5 förslag.
- Full fil byggdes från sparad komplett API-enhetssnapshot före arbetet och den granskade deltafilen. Fullständig fil hämtades bara en gång i dag; serververifiering gjordes per ändrad enhet och genom uppdaterad statistik.

## Validering

- JSON-parsning, 1 234 käll- och målnycklar, exakt deltajämförelse: godkänt.
- `l10n-lint` utan `--gtk`, med terminologiläge och engelsk referens: 1 233 fyllda poster, 0 fel, 0 varningar.
- `svlang svengelska` och `svlang skrivregler` på hela svenska filen: inga träffar.
- Hunspell `sv_SE`: 235 okända förekomster/149 unika kandidater i hela filen granskades och dokumenteras i `hunspell-exceptions.md`; deltafilen har 0 träffar.
- Hela filen: 0 platshållar-, markup-, radbrytnings-, accelerator- eller pluralformatsavvikelser. 7 skillnader i bokstavliga `&` är textlig konjunktion, inte acceleratorer.
- TBX: API-enheterna innehåller inga TBX-termer; ingen ordlistejämförelse var möjlig.

## Arkiv

Katalogen innehåller API-original och metadata, fullständig käll- och svensk fil, granskad fil, delta, diff, före-/efterstatistik, API-läsningar och valideringsresultat.
