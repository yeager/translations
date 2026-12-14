# Actual Budget – svensk Weblate-granskning

Datum: 2026-12-14  
Komponent: [Actual Budget / actual / Svenska](https://hosted.weblate.org/projects/actualbudget/actual/sv/)

## Aktuellt läge

Weblate-API:t har 3 115 enheter: 2 962 översatta, 147 tomma och 6 fuzzy. Jämförelse av faktiska engelska källformer mot den tidigare källexporten från 2026-11-16 visar 147 nya källformer och 50 gamla former som inte längre förekommer. De 147 nytillkomna raderna har samtliga ett befintligt förslag.

De första 120 av de 147 nya raderna har granskats rad för rad i komponentordning. Granskningen kontrollerade källa, kontext, terminologi, singular/plural, svenska formuleringar, platshållare och markup. Tolv förbättrade förslag i batch 1, sju i batch 2, fyra i batch 3, sju i batch 4 och fem i batch 5 och två i batch 6 skickades genom Weblates förslags-API. De övriga 83 raderna behöll ett befintligt förslag efter granskning. Samtliga 120 källor och förslag lästes tillbaka från API:t. En post är pluralformad med två tomma målsträngar; förslaget behåller båda pluralpositionerna.

Förslagen är fortfarande oöversatta i huvudmålet tills de godkänns i Weblates röstningsflöde. Den aktuella komponentinställningen kräver två röster. De nytillagda förslagen har en röst från förslagsställaren; ingen röst har lagts av samma konto en andra gång.

## QA

- `msgfmt --check`: de sex förenklade PO-batcherna kompilerar (20 poster per batch; pluralposter visas en gång i PO-kontrollen).
- `l10n-lint`: 0 fel och 0 varningar i batch 3–6; batch 1–2 redovisas i respektive rapportfil.
- `svlang skrivregler`: inga skrivregelfel i någon batch.
- `svlang svengelska`: inga anglicismer i någon batch.
- `hunspell-sv` expanded-ordlista användes. Okända former i QA-filerna är kontrollerade platshållare, produkt-/tekniknamn eller tekniska sammansättningar; de är loggade i respektive fil.
- Källor, markup och variabler jämfördes före API-inlämning.

## Underlag

- `actual-sv-units-live.json`, `actual-sv-live.po`, `actual-sv-stats.json`: färsk komponentexport.
- `actual-sv-new-untranslated-147.json` och `actual-sv-delta-suggestions.json`: radvis lista över nytillkomna tomma rader samt befintliga förslag.
- `actual-sv-reviewed-batch-001.*`, `actual-sv-reviewed-batch-002.*` , `actual-sv-reviewed-batch-003.*` , `actual-sv-reviewed-batch-004.*` , `actual-sv-reviewed-batch-005.*` och `actual-sv-reviewed-batch-006.*`: beslut, PO och verktygsrapporter för de första 40 raderna.
- `actual-sv-reviewed-40-live-readback.json` och `actual-sv-reviewed-batch-003-live-readback.json`: färsk API-readback `actual-sv-reviewed-batch-004-live-readback.json` och `actual-sv-reviewed-batch-005-live-readback.json` och `actual-sv-reviewed-batch-006-live-readback.json`: färsk API-readback för samtliga 120.
- `actual-component-config.json`: verifierad röstningsinställning.

Återstående av den tomma nysträngsdelen: **27/147**. Fortsätt med raderna 121–140 i Weblate-komponentordning. Därutöver ska befintliga översatta rader granskas mot terminologin; en systematisk kontroll har identifierat poster där `transaction` felaktigt blivit `överföring` i stället för `transaktion`. Dessa rättelser ska också skickas som förslag och godkännas genom röstning.
