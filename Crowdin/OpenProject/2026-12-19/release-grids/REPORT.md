# OpenProject — `/release/grids/config/locales/en.yml`

Kontrollerad 2026-12-19 via Crowdin API; projekt 36223, komponent 8769, branch `release`. Projektet är öppet och komponenten aktiv; projekt- och komponentarbetsflöde saknas (`workflowId: null`). Senaste OpenProject-version kontrollerad via [officiella releases](https://github.com/opf/openproject/releases/latest): **18.0.2**, släppt 9 december 2026.

## Resultat

- Före: 0/2 synliga strängar och 0/21 ord; 30 befintliga översättningar i filen var dolda i Crowdin och lämnades orörda.
- Efter: 2/2 synliga strängar och 21/21 ord (100%).
- Tillagda: 2; rättade befintliga strängar: 0.
- `reference a query that does not belong to you and the project.` → `referera till en fråga som varken tillhör dig eller projektet.`
- `cannot have their query replaced once it is set.` → `frågan kan inte bytas ut när den väl har angetts.`
- Crowdin QA: båda klarade samtliga kontroller (2/2 passed, 0 failed).
- API: båda nya översättningarna återlästes exakt. Samtliga 32 strängrader, även de 30 dolda, jämfördes sedan mot den granskade fullfilen; allt matchade.

## Källor och sammanhang

Crowdins källfilsendpoint svarade HTTP 403. Den fullständiga engelska filen hämtades en gång från officiella taggen `v18.0.2`; den aktiva Crowdin-källfilen och `dev`-filen hade samma SHA-256. Den fullständiga svenska Crowdin-exporten hämtades en gång (YAML, 1 862 byte). Källnycklarna hör till ActiveRecord-valideringsfel för `grids/grid`. Befintlig svensk OpenProject-UI använder `fråga` för sparade frågor/filter, till exempel `The query can only be modified by its owner.` → `Frågan kan endast ändras av dess ägare.` Översättningarna följer den användningen.

## Validering

- YAML för officiell engelska källfil och full granskad svensk fil: parsad utan fel; alla existerande värden bevarade.
- PO-format: `msgfmt --check --check-format` passerade för delta och fullfil.
- `l10n-lint` utan `--gtk`: delta 0 fel/0 varningar; fullfil 0 fel/1 dokumenterad varning (`same-plurals` för korrekt svensk böjning `Rutnät`/`Rutnät`). Terminologikörningen på delta: 0 fel/0 varningar.
- Hunspell `sv_SE`: enda okända ordet i fullfilen är det tekniska sammansatta uttrycket `Gantt-schema`, dokumenterat i `spelling-exceptions.md`.
- TBX: `query` → `fråga`, `work package query` → `arbetspaketsfråga`; 0 termmissar.
- `svlang`: 2/2 naturlighet 10/10; inga stilproblem eller anglicismer.
- Egna jämförelser: alla 30 befintliga dolda värden och källans exakta struktur bevarade; delta saknar pluraler/markup/platshållare och behåller avslutande punkt.

## Projektstatus efteråt

Projektet gick från 34 aktiva ofärdiga filer och 1 164 saknade strängar till **32 filer och 1 161 saknade strängar**. Totalt 11 152/12 313 strängar och 68 867/78 415 ord är översatta. Båda tillagda strängarna väntar på godkännande; godkännandegrad är 0% för komponenten.

Källfilskvittot, den kompletta originalexporten, granskad fullfil, delta, API-rader, QA, QA-resultat, releasekontroll och verktygsrapporter finns bredvid denna rapport. Ingen token eller tidsbegränsad nedladdningslänk sparas.
