# OpenProject Backlogs — svensk Crowdin-granskning

Komponenten är kompletterad via Crowdin API den 2026-12-19. Senaste OpenProject-versionen kontrollerades: **18.0.2**, publicerad 2026-12-09 ([GitHub Releases](https://github.com/opf/openproject/releases/latest), [officiella versionsanteckningar](https://www.openproject.org/docs/release-notes/18-0-2/)). De 29 synliga engelska strängarna stämmer med källan i v18.0.2.

## Resultat

Komponent `release/backlogs/config/locales/en.yml`, fil-ID 8701, gren `release` (8225), aktiv och olåst. Före granskningen var 7/29 strängar och 57/217 ord översatta. Efteråt är **29/29 strängar och 217/217 ord översatta (100 %)**. Vi lade till 22 översättningar och rättade 0 befintliga. Alla sju befintliga synliga översättningar radgranskades och behölls. Varje ny översättning lästes tillbaka exakt via API; de 231 befintliga målposterna bevarades och komponentens 29 synliga API-värden överensstämmer med den granskade fullfilen.

Projektets svenska statistik före komponenten var 11 184/12 313 strängar och 69 035/78 415 ord. Efteråt: **11 206/12 313 strängar och 69 195/78 415 ord**. Aktiva ofärdiga filer minskade från 28 till **27**, och saknade strängar från 1 129 till **1 107**. Översättningarna väntar på godkännande (0/29 godkända i komponenten).

## Terminologi och sammanhang

Kontrollerade OpenProjects källkod i sprint- och diagramkomponenterna och etablerade svenska måltexter i samma projekt. Använder `arbetspaket`, `sprint`, `epik`, `berättelsepoäng` och `uppskattad tid`. Projektets tidigare term `Burndown-diagram` behölls; `Burnup-diagram` följer samma diagramnamngivning. Chartserierna `Created` och `Resolved` blev `Skapade` och `Lösta`, eftersom de är etiketter för arbetspaket som skapats respektive lösts. Programvariabler som `%{percentage}`, `%{heading}`, `%{added}`, `%{divider}` och `%{removed}` är oförändrade. De två strängar som enbart består av variabler och notation behölls exakt.

Sökning i 283 lokala TMX-filer gav fyra exakta källsträffar. De bedömdes i sitt sammanhang; ingen osäker TM-träff godkändes automatiskt. `swedish-tm`-kommandot finns inte installerat här. Global Swedish FOSS TBX hade inga exakta poster för de efterfrågade termerna; en komponent-TBX med tio kontextuella termer sparades och XML-validerades.

## QA och validering

- Crowdin QA före uppladdning flaggade fem stavningskontroller för `Burndown-diagram` och `Burnup-diagrammet`. Efter uppladdningen visar komponenten 24/31 godkända kontroller och 7 misslyckade stavningskontroller: dessa fem nya diagramnamn samt de två tidigare flaggorna `OpenProject` och `Scrum-projekt`. Alla är manuellt kontrollerade namn eller etablerade tekniska termer; inga andra QA-problem hittades.
- `l10n-lint` utan `--gtk`: delta 0 fel/0 varningar; full synlig komponent 0 fel/0 varningar.
- `msgfmt --check --check-format`: delta med 22 och full synlig komponent med 29 översättningar godkända.
- Kontroller av platshållare, markup, URL:er, radbrytningar, acceleratorer och pluralstatus: 22/22 nya och 29/29 synliga strängar godkända; fullfilens API-projektion stämmer med den granskade YAML-filen.
- `svlang`: 0 skrivregelfynd och 0 svengelska träffar. Naturlighetsanalysen flaggade enbart engelska variabelnamn och diagramtermer; de granskades manuellt som tekniskt nödvändiga.
- Hunspell `sv_SE`: efter att programvariabler tagits bort flaggades endast `Burndown-diagram`, `Burndown-diagrammet` och `Burnup-diagrammet`. De är dokumenterade och kontrollerade manuellt i `spelling-exceptions.md`.

Den kompletta svenska filen hämtades en gång före arbetet; efter uppladdningen hämtades den inte igen. Efterkontrollen använde direkta API-återläsningar och komponentens fullständiga översättningsprojektion.

## Arkiv

Originalexport, källkodskontext, API-snapshots före/efter, granskad YAML, delta- och full-PO, diff, TBX/TM-granskning, QA-svar, format- och språkverktygsresultat samt uppladdningskvitton ligger i den här katalogen.
