# Salesforce main — kvalitetsnoteringar

- Crowdin-komponent: project 142, branch 662, filer `client.yml` (664) och `server.yml` (666).
- Slutstatus 2026-11-29: 469/470 fraser översatta (99 %); 18 fraser/59 ord godkända. 1 sträng avsiktligt oöversatt; se `blocker.json`.
- Före arbetet: 63/470 översatta, 18 godkända; 407 saknade översättningar.
- Arbetet lade till 406 översatta strängar och 4 extra pluralformer. Åtta egna befintliga förslag förbättrades som nya förslag (sju i batch 001 och termrättelsen i `term-correction-271392.json`). Crowdin godkännanden ändrades inte.
- Slutlig Crowdin QA: 356 passerade, 113 flaggade av Crowdin. Flaggorna gäller främst produktnamn (`Salesforce`, `HubSpot`, `Discourse`), CRM-objektetiketten `Lead`, API-/kodidentifierare, platshållare och tekniska sammansättningar. Varje flagga bedömdes manuellt; inga kända olösta format- eller stavfel återstår. Crowdin QA är stavningskontroll och flaggantalet är inte antalet felaktiga översättningar.
- Verktyg kördes batchvis: `msgfmt --check --check-format`, `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell samt egna kontroller av platshållare och tre identiska bokstäver i följd. Kontrollerna passerade före uppladdning.
- TM-underlag: lokal `sv-crowdin.tmx` kontrollerades. Den gav direkt träff `Company` → `Företag`; den granskade CRM-/segmentterminologin saknade direkta frasträffar och avgjordes med hjälp av aktuell strängkontext och konsekvent termlista.
- Pluralnot: källans singularformer för 278114, 278116, 278118 och 278120 innehåller en utskriven `1` men ingen `%{count}`. Därför bevarades källans platshållarformat i singular och `%{count}` i plural; att lägga till en platshållare i singular skulle ha brutit formatkontrollen.
- Ordmärkes-/stavningsundantag: `Lead` är Salesforce UI-etiketten; `Salesforce`, `HubSpot`, `Discourse`, `CRM`, `API`, `UTC`, gruppnamn och CRM-fältnamn bevaras enligt sammanhang. Hunspellutslag för dessa och för metavariabler som `count`, `name`, `property`, `value`, `object` är väntade.
- Verktygsreleaser: inga behövdes; aktuell `svlang`-version 0.3.1 användes.

## Batchöversikt

För varje batch finns källsnapshot, beslut, förslag, granskad PO/POT, Hunspell-underlag, Crowdin QA-förkontroll, uppladdningskvitton, verifierad återläsning och före-/efterlista för godkännanden. Batch 001–012 återfinns i denna katalog. Batch 001 korrigerade också sju tidigare översättningar; batch 008 har den separata, återlästa rättelsen av `Sync direction` till `Synkroniseringsriktning`.


## Uppdaterad granskning 2026-11-30 — batch 013

Salesforce `main` har nu 491 synliga fraser: 490 översatta, 18 godkända (89 % översatt, 1 % godkänt). Batch 013 granskade och skickade 36 nya CRM-hämtningssträngar. Alla 36 former verifierades via Crowdin API; antalet godkännanden är fortfarande 18. QA visar 374 passerade och 116 flaggade former; batchens 10 nya flaggor gäller enbart Discourse-namnet och etablerade sammansättningar med det. Den enda saknade strängen är produktnamnet `Discourse Salesforce`, som källkommentaren säger ska lämnas oöversatt. Underlag finns i `reviews/salesforce-main/2026-11-30/`.
