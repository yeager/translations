# Home Assistant – svensk Lokalise-granskning

Senast uppdaterad: 2026-12-02

Senast slutförda komplettering: [404 nya HA Core-strängar i Lokalise (2026-12-06)](Lokalise/2026-12-06-core-untranslated-404/report.md). Översättningarna sparades och återlästes; Lokalise nekade reviewer-status via API-behörighet. Termminnet är uppdaterat i [yeager/swedish-tm, rotfilen](https://github.com/yeager/swedish-tm/blob/main/sv-home-assistant-core-lokalise-verified-canonical.tmx).

**Aktuell Core-granskning pågår.** Senaste arbete: [batch 0345 (120 rader, 14 rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0345-next-120/report.md), [batch 0344 (120 rader, 52 rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0344-next-120/report.md), [batch 0343 (120 rader, 42 rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0343-next-120/report.md), [batch 0342 (120 rader, 16 rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0342-next-120/report.md), [batch 0341 (120 rader, nio rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0341-next-120/report.md), [batch 0340 (120 rader, sju rättelser)](Lokalise/2026-12-02-reviewed-core-uncovered-0340-next-120/report.md), [batch 0339 (120 rader, 12 rättelser)](Lokalise/2026-12-01-reviewed-core-uncovered-0339-next-120/report.md), [batch 0338 (120 rader, tre rättelser)](Lokalise/2026-12-01-reviewed-core-uncovered-0338-next-120/report.md), [batch 0337 (120 rader, en rättelse)](Lokalise/2026-12-01-reviewed-core-uncovered-0337-first-120/report.md) och [batch 0336 (88 rader, fyra rättelser)](Lokalise/2026-12-01-reviewed-core-uncovered-0336-mixed-integration-keys/report.md). Se [aktuell status](CURRENT-STATUS-2026-12-02.md), den senaste [fullinventeringen och korrigeringen av tomma mål](Lokalise/2026-12-01-reviewed-core-gap-0333-current-empty-targets/report.md), [liveavstämningen av felaktiga nyckelnamn och saknad LaMetric-nyckel](Lokalise/2026-12-01-current-core-key-name-reconciliation/report.md), [radgranskningen 77 867–77 969](Lokalise/2026-12-01-reviewed-core-gap-0332-position-77867-77969/report.md), [föregående radgranskning 77 747–77 866](Lokalise/2026-12-01-reviewed-core-gap-0331-position-77747-77866/report.md), [granskningen av nya nycklarna](Lokalise/2026-12-01-reviewed-core-new-tail-77970-77990/report.md) och den separata [återgranskningen av äldre mål](Lokalise/2026-12-01-reviewed-core-gap-0326-position-39638-39757/report.md). Positionsmarkörer kommer från olika indexögonblicksbilder och är inte i sig ett kvarantal.

## Historisk sammanfattning från 2026-11-16

Följande avsnitt beskriver statusen vid den äldre kontrollen och ska inte läsas som dagens Core-status.

Den svenska Lokalise-kön granskades rad för rad där källtext fanns.
Ändringarna är sparade via Lokalise API och varje ändring har lästs tillbaka
från API:t efter sparningen.

Slutkontrollen returnerar 33 poster i Lokalises filter för oöversatta
översättningar, men ingen av dem innehåller översättningsbar källtext:

- 24 aktiva nycklar har tom källtext eller en avsiktligt tom pluralstruktur.
- 9 översättningsposter saknar sin nyckel; respektive nyckel ger HTTP 404 i
  Lokalise API och kan bara städas av projektadministrationen.

En senare API-kontroll med Lokalises språk-ID-filter visade 47 markerade
Core-poster och 11 markerade frontendposter. Frontendposterna hade verklig
källtext och är nu sparade samt återlästa. Coreposterna med verklig engelsk
källtext är också sparade och återlästa. De 33 återstående Coreposterna har
tom källtext eller tomma pluralstrukturer och ska inte översättas. Android,
iOS och frontend har 0 oöversatta svenska poster i den nya kontrollen.

Detaljer om den äldre slutgranskningen och den senare avvikelsen finns i
[slutgranskningen](Lokalise/2026-11-16/core-empty-source-audit/README.md)
och [API-kontrollen](Lokalise/2026-11-16/correct-language-filter-audit/README.md).
En senare livekontroll bekräftar att Frontend har 100 % svenska och 0
återstående ord; se [frontendstatusen](Lokalise/2026-11-16/frontend-live-status.md).
Samma dags kontroll bekräftar även 100 % och 0 ord kvar för Companion för
Android och iOS. Core-projektet är synligt i projektlistan men returnerar
HTTP 403 för den aktuella API-tokenen; den nya kontrollen gör därför inget
anspråk på aktuell Core-status. Se
[komponentstatusen](Lokalise/2026-11-16/companion-live-status.md).

## Kontroller

Varje ändringsbatch har arkiverats med källtext och svensk måltext. Där har
`l10n-lint`, Hunspell-sv, svlang, git-diffkontroll och Gitleaks körts.
`msgfmt` är inte tillämpligt på Lokalises JSON-poster.

## Upstreamstatus

Ändringarna är inskickade direkt till den etablerade Lokalise-komponenten via
API och verifierade genom efterföljande läsning. Det finns ingen separat
upstream-granskning eller mergekö för dessa API-sparningar.
