# Firefly III — svensk Crowdin-granskning

Datum: 2026-12-05 · Projekt 143875 · språk `sv-SE`.

## Utfört

- Hämtade samtliga engelska källsträngar och aktuell svensk export lokalt före granskning.
- Radgranskade budget-, webhook-, prenumerations-, transaktions-, konto-, rapport- och administrationssträngar mot källtext och sammanhang.
- Skickade och API-verifierade **150 förslag** i granskningens batcher. Den senaste omgången omfattade kontextgranskade TM-förslag och rättningen `Page settings` → `Sidinställningar`.
- Kontrollerade Crowdin QA, `l10n-lint`, `hunspell -d sv_SE`, svensk TM och FOSS-terminologi. Tekniska termer som `webhook` bedömdes i sammanhang.

## Aktuell status

- Crowdin-projektet har 4 033 källsträngar. Exporten innehåller 2 722 översatta enheter och 1 311 `needs-translation`. API-avläsningen bekräftar 2 722 strängar med minst ett svenskt förslag.
- `l10n-lint`: 0 fel och 740 varningar. Varningarna gäller främst strängar som fortfarande saknar svensk översättning, samt term-/skiftlägesnotiser.
- Crowdin QA och `l10n-lint` för de nya batcherna hittade inga fel i platshållare, symboler eller skiljetecken. Förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF före/efter, Crowdin Cloud API-avläsningar, batchar, QA, lint och manifest finns i samma katalog.
