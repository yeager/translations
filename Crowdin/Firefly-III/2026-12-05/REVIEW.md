# Firefly III — svensk Crowdin-granskning

Datum: 2026-12-05 · projekt 143875 · språk `sv-SE`.

## Utfört

- Hämtade och granskade källsträngar och svensk Crowdin-export lokalt.
- Skickade tidigare verifierade förslag och ytterligare **1 122 nya förslag** och **9 rättningsförslag** i manuella och terminologigranskade batchar. Nya batchar omfattar filtervillkor, datum, konton, bilagor och transaktionsmetadata.
- Rättade `Page settings` till **Sidinställningar**.
- Kontrollerade batcharna med Crowdin Cloud QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi. Alla nya förslag verifierades genom API-avläsning. Batch 13 innehåller 44 förslag. Batch 14–21 och rättningen av sträng 17676 har granskats. Batch 21 tillförde 65 förslag, batch 22 tillförde 33 och batch 23 tillförde 33 och batch 24 tillförde 27 och batch 25 tillförde 20; samtliga har 0 l10n-lint-fel/varningar och verifierades via API. QA-notiserna gäller produktnamn, facktermer och platshållare. Rättningen av sträng 17676 återför Authy och Google Authenticator som exempel enligt källtexten.

## Aktuell status

- Crowdin har 4 033 källsträngar. API:t visar **3 854 strängar med svenskt förslag** och **179 utan förslag**.
- `l10n-lint` för aktuell export: **0 fel, 335 varningar** över 4 033 enheter. Varningarna gäller befintligt innehåll och saknade översättningar; se `l10n-lint.json`.
- Crowdin QA:s återstående notiser i nya filterbatchar är stavningsflaggor för `:value` / `:trigger_value`-platshållare och IBAN. Platshållare verifierades mot källtext.
- Granskningen fortsätter; kvarvarande strängar behöver översättas och förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF, API-avläsningar, batchar, QA, lint och verifieringar finns i samma katalog.
