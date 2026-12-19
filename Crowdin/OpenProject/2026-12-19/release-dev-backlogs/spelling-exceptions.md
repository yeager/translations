# Stavningsundantag — OpenProject dev/backlogs

Hunspell kördes på samtliga 116 ändrade översättningar efter att `%{…}`-variabler och HTML-taggar tagits bort. Följande flaggor har granskats och behålls:

- `Burndown-diagram`, `Burndown-diagrammet`, `burndown-diagrammet`, `Burnup-diagram`, `Burnup-diagrammet`, `burnup-diagrammet`: etablerade namn på diagram i OpenProject; böjda sammansättningar.
- `backlogggrupp`, `backlogggruppen`, `backlogggrupper`, `backlogggrupperna`, `backloggmodul`, `backloggmodulen`: projektets funktionstermer. `backlogggrupper` innehåller tre g efter leden *backlogg* + *grupp*; detta är en korrekt sammansättning men flaggas som stavning/konsonantsekvens av generella verktyg.
- `Enterprise-abonnemang`: OpenProjects abonnemangsnivå.
- `sprintrapport`, `sprintrapporten`, `sprintrapporter`, `sprintrapporterna`, `sprintdatum`, `sprintplaneringen`, `sprintdelning`, `sprintdelningen`, `Sprintdatum`: korrekta sammansättningar och böjningar.
- `start-`: korrekt förled i konstruktionen *start- och slutdatum*.

L10n-lint-varningarna om identiska singular-/pluralformer gäller svenska oböjliga sammansättningar som *arbetspaket* och *berättelsepoäng*. Varningarna om talet `1` gäller *ettårsgräns*. Kolonvarningen kommer från den engelska förklaringen `including:`; svenskan anger exemplen i löpande text och kräver inget kolon.

## Ytterligare QA-flaggor i den fullständiga filen

Crowdins QA efter uppladdningen flaggar också följande korrekta sammansättningar, produktnamn och tekniska värden (61 stavningsflaggor totalt; samma termer förekommer på flera rader): `Sprinttavla`, `Sprintmål`, `Sprintnamn`, `Sprintåtgärder`, `arbetspaketstyper`, `SAFe`, `sprintplaneringen`, `sprintdelningen`, `Sprintdelning`, `Ursprungsvärd`, `backlogginställningar`, `Sprintdatum`, `Inkorgsåtgärder`, `Sprintrapport`, `sprintrapport`, `sprintrapporter`, `sprintrapporterna`, `Backloggmodul`, `Backlogggrupp` och böjningar. De sex ID-värdena i `list_type`, `backlog_bucket`, `sprint` och `inbox` är avsiktligt oförändrade kodvärden.

QA flaggar dessutom två dubbletter som inte ändrades: samma svenska måltext används för `Backlogs` på två skilda etiketter, och en statusfeltext är identisk med en annan giltig översättning.


## Språkverktyg efter sista helfilskorrigeringarna

`svlang skrivregler` flaggar `backlogggrupp` och böjningar 21 gånger på grund av följden `gggr`. Det är korrekt stavning av sammansättningen *backlogg* + *grupp* och har behållits konsekvent som OpenProjects funktionsterm. `svlang svengelska` gav inga flaggor. Hunspell med den fullständiga svenska granskningsordlistan rapporterade 70 okända ord i helfilen; det är huvudsakligen samma produkt-, funktions- och tekniska sammansättningar som listas ovan.

Den slutliga Crowdin-rapporten visar 64 QA-rader: 61 stavningsflaggor, två dubblettförslag på orörda texter och en versalvarning för `activerecord.errors.models.project.receiving_sprints`. Den engelska källan är en gemensam attributfelstump med liten begynnelsebokstav; den svenska måltexten görs till en fullständig mening och börjar därför med versal.
