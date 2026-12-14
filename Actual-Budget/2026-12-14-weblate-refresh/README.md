# Actual Budget – svensk Weblate-granskning

Datum: 2026-12-14  
Komponent: [Actual Budget / actual / Svenska](https://hosted.weblate.org/projects/actualbudget/actual/sv/)

## Granskade nya strängar

Den färska Weblate-exporten innehåller 3 115 enheter: 2 962 översatta, 147 tomma och 6 fuzzy. Jämförelse av engelska källformer mot exporten från 2026-11-16 visade 147 nytillkomna källformer och 50 äldre källformer som inte längre förekommer.

Samtliga 147 nytillkomna tomma enheter har granskats rad för rad mot källa, sammanhang, terminologi, singular/plural, svenska formuleringar, platshållare och markup. För varje enhet finns ett granskat förslag i Weblate och API-readback. 42 förslag har förbättrats och skickats in via Weblates förslags-API; 105 redan befintliga förslag har granskats och behållits.

## Befintliga transaktionsöversättningar

En terminologigranskning identifierade 85 accepterade enheter där engelska `transaction` återgivits med `överföring` i stället för projektets term `transaktion`. Samtliga 85 har kontextgranskats och fått ett korrigerat förslag, med pluralformer, platshållare och markup kontrollerade. 45 korrigerade förslag skickades in via API:t och 40 redan befintliga förslag med granskad formulering behölls. API-readback bekräftar att de ursprungligt accepterade målen fortfarande är oförändrade och att alla 85 korrigeringsförslag finns tillgängliga.

## Weblates röstning

Terminologi i Actual Budget: använd **röstning** för *polling* i betydelsen att användare röstar på översättningsförslag.

Komponenten har förslagsröstning aktiverad och autoaccept-gränsen är två röster. Förslagen finns därför kvar som förslag och påverkar inte de accepterade målen förrän röstningskravet uppfylls. Ingen andra röst har lagts från förslagsställarens konto. Aktuell komponentstatistik är fortfarande 2 962 översatta, 147 tomma och 6 fuzzy.

## Kvalitetskontroller

- `msgfmt --check`: samtliga åtta nya-strängsdiagnostikbatcher och fem terminologibatcher kompilerar.
- `l10n-lint`: körd per batch; varningar och informationsnotiser om platshållare, längd och markup finns i respektive rapport.
- `svlang skrivregler` och `svlang svengelska`: körda per batch.
- `hunspell-sv` expanded-ordlista användes på översättningstexterna. Okända former verifierades som platshållare, produkt-/tekniknamn eller sammansättningar; listorna finns per batch.
- API-readback verifierar samtliga 147 tomma rader samt de 85 befintliga enheternas korrigeringsförslag och oförändrade accepterade mål.

## Underlag

- `actual-sv-units-live.json`, `actual-sv-live.po`, `actual-sv-stats.json` och `actual-sv-stats-latest.json`: komponentexport och statistik.
- `actual-sv-new-untranslated-147.json` och `actual-sv-delta-suggestions.json`: nytillkomna tomma strängar och tidigare förslag.
- `actual-sv-reviewed-batch-001.*` till `actual-sv-reviewed-batch-008.*`: granskning, QA, förslagsåtgärder och readback för de 147 nya strängarna.
- `actual-sv-transaction-terminology-85.json` och `actual-sv-transaction-terminology-85-reviewed-readback.json`: de 85 avvikande målen, granskade förslag och verifierad readback.
- `actual-sv-transaction-review-batch-001.*` till `actual-sv-transaction-review-batch-005.*`: radvisa beslut, QA, API-åtgärder och readback för termkorrigeringarna.
- `actual-component-config.json`: verifierad röstningsinställning.

Den tidigare granskningen från 2026-11-16 finns i `Actual-Budget/2026-11-16-weblate-review/` i samma backup-repo.
