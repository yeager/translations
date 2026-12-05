# Firefly III — svensk Crowdin-granskning

Datum: 2026-12-05 · projekt 143875 · språk `sv-SE`.

## Utfört

- Hämtade och granskade källsträngar och svensk Crowdin-export lokalt.
- Skickade tidigare verifierade förslag och ytterligare **1 123 nya förslag** och **9 rättningsförslag** i manuella och terminologigranskade batchar. Nya batchar omfattar filtervillkor, datum, konton, bilagor och transaktionsmetadata.
- Rättade `Page settings` till **Sidinställningar**.
- Kontrollerade batcharna med Crowdin Cloud QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi. Alla nya förslag verifierades genom API-avläsning. Batch 13 innehåller 44 förslag. Batch 14–21 och rättningen av sträng 17676 har granskats. Batch 21–25 tillförde sammanlagt 178 förslag; alla verifierades via API och varje batch hade 0 l10n-lint-fel/varningar. I batch 26 granskades 35 strängar: 34 hade redan ett identiskt Crowdin-förslag, och en befintlig formulering rättades genom ett alternativt förslag för sträng 18240. Batch 26 hade 0 l10n-lint-fel/varningar. Dubblettnotiser från QA användes för att undvika att skicka identiska förslag. Rättningen av sträng 17676 återför Authy och Google Authenticator som exempel enligt källtexten.

## Aktuell status

- Crowdin har 4 033 källsträngar. API:t visar **3 889 strängar med en aktuell översättning i språklistan**; ytterligare **144 strängar saknas i den aktuella språklistan**. Batch 26:s 35 strängar hade redan förslag i Crowdin, vilket visar att saknade rader i språklistan ändå kan ha väntande förslag.
- `l10n-lint` för aktuell export: **0 fel, 335 varningar** över 4 033 enheter. Varningarna gäller befintligt innehåll och saknade översättningar; se `l10n-lint.json`.
- Crowdin QA:s återstående notiser i nya filterbatchar är stavningsflaggor för `:value` / `:trigger_value`-platshållare och IBAN. Platshållare verifierades mot källtext.
- Granskningen fortsätter; kvarvarande strängar behöver översättas och förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF, API-avläsningar, batchar, QA, lint och verifieringar finns i samma katalog.
