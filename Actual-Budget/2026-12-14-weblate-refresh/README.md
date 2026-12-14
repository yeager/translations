# Actual Budget – svensk Weblate-granskning

Datum: 2026-12-14  
Komponent: [Actual Budget / actual / Svenska](https://hosted.weblate.org/projects/actualbudget/actual/sv/)

## Resultat: nya strängar

Den färska Weblate-exporten innehöll 3 115 enheter: 2 962 översatta, 147 tomma och 6 fuzzy. Jämförelse av engelska källformer mot exporten från 2026-11-16 visade 147 nytillkomna källformer och 50 äldre källformer som inte längre förekommer.

Samtliga 147 nytillkomna tomma enheter har nu granskats rad för rad mot källa, sammanhang, terminologi, singular/plural, svenska formuleringar, platshållare och markup. För varje enhet finns ett granskat förslag i Weblate och API-readback. 42 förslag har förbättrats och skickats in via Weblates förslags-API; 105 redan befintliga förslag har granskats och behållits. Singular- och pluralformer har kontrollerats var för sig.

Förslagen är fortfarande tomma i huvudmålet tills de godkänns i Weblates röstningsflöde. Den aktuella komponentinställningen kräver två röster. Förslagen har en röst från förslagsställaren. Jag har inte lagt en andra röst från samma konto.

## Kvalitetskontroller

- `msgfmt --check`: samtliga åtta PO-diagnostikbatcher kompilerar.
- `l10n-lint`: kontrollerat per batch; eventuella informationsnotiser om platshållare, längd och markup finns i respektive rapport.
- `svlang skrivregler` och `svlang svengelska`: körda per batch.
- `hunspell-sv` expanded-ordlista användes på översättningstexterna. Okända former verifierades som platshållare, produkt-/tekniknamn eller sammansättningar; listorna finns per batch.
- API-readback verifierar samtliga 147 tomma målrader och att varje granskat förslag finns i Weblate.

## Underlag

- `actual-sv-units-live.json`, `actual-sv-live.po`, `actual-sv-stats.json`: komponentexport och statistik.
- `actual-sv-new-untranslated-147.json` och `actual-sv-delta-suggestions.json`: nya tomma strängar och tidigare förslag.
- `actual-sv-reviewed-batch-001.*` till `actual-sv-reviewed-batch-008.*`: granskning, QA, förslagsåtgärder och readback.
- `actual-sv-reviewed-40-live-readback.json`: tidigare readback för de första 40; batch-readbacks finns separat för batch 3–8.
- `actual-component-config.json`: verifierad röstningsinställning.

## Fortsatt granskning

En separat kontroll av redan översatta rader identifierade 85 fall där `transaction` verkar ha översatts som `överföring` i stället för `transaktion`. Dessa rader återstår att kontextgranska och vid behov föreslå rättelser för, liksom övriga befintliga översatta och fuzzy enheter.
