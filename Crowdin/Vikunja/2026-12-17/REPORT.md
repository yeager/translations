# Vikunja – svensk översättning, 2026-12-17

## Release och komponent

Senaste stabila versionen vid kontrollen var [Vikunja 2.8.0](https://github.com/go-vikunja/vikunja/releases/tag/v2.8.0), släppt 2026-11-05. Release- och changelog-kontrollerna finns i `release-check.json`.

Projektet har tre aktiva filer. `en.json` (ID 4) var den enda med saknade svenska strängar. `en-api.json` (ID 16) och `app_en.arb` (ID 29) var redan 100 % översatta. Arbetsflöde saknas (`workflowId: null`).

## Resultat

- Före: 1 641/1 669 fraser och 8 945/9 175 ord översatta (28 saknade); Crowdin visade 97 % ordöversättning.
- Efter: 1 669/1 669 fraser och 9 175/9 175 ord översatta (100 %); 0 saknade.
- Nya strängar: 28. Rättade befintliga strängar: 0.
- Uppladdade värden: 28. Alla 28 lästes tillbaka från Crowdin API och stämde exakt.
- Svensk godkännandestatus var oförändrad på 996/1 669 (55 %); bidraget har skickats som översättningar, inte godkännanden.

## Granskning och validering

- Källor och UI-sammanhang granskades från GitHub `main`, commit `2a7aaef8ae9b3379c3a4be3e720f8ab5733f268a`. `bucket` kontrollerades i flyttdialogen och översattes enligt befintlig UI-term `kolumn`.
- `l10n-lint` för ändringsmängden: 0 fel, 0 varningar. En informationsnotis om singularfrasen `All {count} task selected` börjar med `{count}` i svensk grammatik; pluralavgränsaren ` | ` och båda formerna är bevarade.
- JSON-parsning, variabler, pluralavgränsare, markup och radbrytningar: godkända.
- Hunspell `sv_SE`: 0 okända ord med ett dokumenterat undantag `webhookar`.
- svlang naturlighetspoäng: 8,1/10. Enda frekvensflaggan är den avsiktliga svenska böjningen `webhookar`. Skrivregler: 0 fel.
- TBX: 7 termer, 0 missar efter kontroll mot strängkontext.
- Crowdin förhands-QA: 6 stavningsflaggor, samtliga enbart för etablerade formerna `webhooks`, `webhookar` och `webhooken`. Inga andra QA-kategorier hade problem. Undantagen är dokumenterade och matchar befintlig svensk produktterminologi.
- TM: `sv-crowdin.tmx` granskades (enhetsantal och kandidatresultat finns i `tm-audit.json`); inga exakta kandidater godkändes automatiskt.

## Tillgänglighetsbegränsning

Crowdin returnerade HTTP 403 för full källfilsnedladdning och översättningsbygge. Därför hämtades kompletta `en.json` och `sv-SE.json` från projektets publika GitHub-`main` för lokal kontext. GitHub-filen `sv-SE.json` innehåller 996 strängar, medan live-Crowdin hade 1 641 översatta fraser före arbetet; den äldre filen skickades inte upp. Endast de 28 validerade ändringarna överfördes via sträng-API:t. Fullfils-lint på GitHub-snapshoten visar 645 saknade katalogposter på grund av denna skillnad; ändringsmängden har separat 0 fel och 0 varningar.

## Arkiv

`en.json` och `sv-SE.json` är oförändrade GitHub-original. `sv-SE-reviewed.json` är lokal sammansatt arbetsfil; `sv-SE-reviewed.diff` och `reviewed-delta.json` innehåller enbart de granskade ändringarna. API-förkontroller, QA-svar, kvitton, release, källa, TBX, TM- och formatkontroller finns bredvid.
