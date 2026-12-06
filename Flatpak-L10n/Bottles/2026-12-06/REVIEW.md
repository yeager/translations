# Bottles – svensk l10n-granskning

Datum: 2026-12-06

## Omfattning och källor

- Full svensk katalog hämtad från `bottlesdevs/Bottles` `main`: `po/sv.po` (676 aktiva poster; 676 översatta, 0 fuzzy, 0 tomma; 510 obsolete poster lämnas orörda).
- Källmall: `po/bottles.pot`.
- Git HEAD vid hämtning: `c8bd80504492d8b1c8707fd10ab2afb9de5961d8`.
- Hosted Weblate visar 696/696 poster. Den aktuella Weblate-exporten gick inte att hämta via exportlänk/curl (403), alltså skiljer webbprojektets katalog 20 poster från GitHub-kopian. Påståenden om komplett Weblate-katalog bör därför inte dras från den lokala PO-filen.
- Upstreamsvägen har redan använts: Daniel Nylanders fullständiga svenska granskning PR [#4944](https://github.com/bottlesdevs/Bottles/pull/4944) slogs samman 2026-11-17. Detta arbete kompletterar endast de tre interpunktionsförslagen nedan; ingen ny uppströms-PR skapas.

## Ändringar

Tre interpunktionsförbättringar identifierades lokalt:

| Källtext | Nuvarande svenska | Förslag |
|---|---|---|
| `New state [{0}] created successfully!` | `Det nya tillståndet [{0}] skapades.` | `Det nya tillståndet [{0}] skapades!` |
| `States list retrieved successfully!` | `Tillståndslistan hämtades.` | `Tillståndslistan hämtades!` |
| `State {0} restored successfully!` | `Tillståndet {0} återställdes.` | `Tillståndet {0} återställdes!` |

Weblate-gränssnittet tog emot förslagen men lade felaktigt in både punkt och utropstecken med extra mellanrum (`… . !`). Alla tre förslagen avvisades i Weblate med förklaring. Den aktiva översättningen är låst eftersom den automatiska arkivsammanslagningen misslyckas. Den lokala `sv-reviewed.po` är en granskningskopia med de tre korrekta rättelserna; den ska skickas via API när skrivbehörighet/synk åter fungerar.

## Kvalitetskontroller

- `msgfmt --check --statistics`: giltig PO; 676 översatta meddelanden.
- `l10n-lint`: 0 fel. En varning gäller `Direct3D 8/9/10/11`, vilket är produkt-/API-versioner, inte lokaliserbara datum. Övriga rapporterade punkter är tekniska namn, korrekt svensk översättning av menykommandon inom hakparenteser, skrivna tal, svensk citattypografi eller förväntade längdskillnader.
- `svlang skrivregler --enable-interpunktion`: en falsk positiv på avsiktligt emotikonmellanslag i `Du är offline :(`.
- Hunspell `sv_SE`: granskade träffar; inga tydliga felstavningar i aktiva strängar. Flera träffar är produktnamn, API:er, mnemonics eller kodfragment. Obsolete innehåll har inte ändrats.
- `yeager/swedish-tm`: 32 exakta källtextträffar jämförda; de flesta stämmer med översättningsminnet. Avvikelser granskas i kontext och innebär inte automatiskt att den etablerade Bottles-terminologin ska ersättas.
- `yeager/swedish-foss-terminology`: termbanken kontrollerad manuellt för bland annat backup/säkerhetskopia och runner/körprogram. Den automatiska substrängsrapporten gav falska träffar på korta engelska ord och behandlas därför inte som lista över fel.

## Status

- Weblate: gränssnittet sparade tre felaktigt formatterade förslag; alla tre avvisades. Inga förslag kvarstår och ingen aktiv post ändrades på grund av projektlås. API-token hittades inte i Secret Service eller miljön under den här körningen.
- Upstream GitHub: ingen ny PR, eftersom fullgranskningen redan finns i sammanslagna PR #4944.
- Lokal granskning: 3 förslag i `sv-reviewed.po`; inga andra källposter ändrade.
