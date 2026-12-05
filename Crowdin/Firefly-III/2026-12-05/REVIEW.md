# Firefly III — svensk Crowdin-granskning

Datum: 2026-12-05 · projekt 143875 · språk `sv-SE`.

## Utfört

- Hämtade och granskade källsträngar och svensk Crowdin-export lokalt.
- Skickade tidigare verifierade förslag och ytterligare **448 nya förslag** och **8 rättningsförslag** i manuella och terminologigranskade batchar. Nya batchar omfattar filtervillkor, datum, konton, bilagor och transaktionsmetadata.
- Rättade `Page settings` till **Sidinställningar**.
- Kontrollerade batcharna med Crowdin Cloud QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi. Alla nya förslag verifierades genom API-avläsning.

## Aktuell status

- Crowdin har 4 033 källsträngar. API:t visar **3 180 strängar med svenskt förslag** och **853 utan förslag**.
- `l10n-lint` för aktuell export: **0 fel, 458 varningar** över 4 033 enheter. Varningarna gäller befintligt innehåll och saknade översättningar; se `l10n-lint.json`.
- Crowdin QA:s återstående notiser i nya filterbatchar är stavningsflaggor för `:value` / `:trigger_value`-platshållare och IBAN. Platshållare verifierades mot källtext.
- Granskningen fortsätter; kvarvarande strängar behöver översättas och förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF, API-avläsningar, batchar, QA, lint och verifieringar finns i samma katalog.
