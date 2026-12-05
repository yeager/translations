# JabRef — svensk Crowdin-granskning

Datum: 2026-12-05 · projekt 294858 · språk `sv-SE`.

## Utfört

- Hämtade och granskade källsträngar och svensk Crowdin-export lokalt.
- Skickade tidigare verifierade förslag och ytterligare **861 nya förslag** i manuella och terminologigranskade batchar. Nya batchar omfattar grupper, PDF-import, BibTeX, sökning, inställningar, dataskydd och integritetskontroller.
- Kontrollerade batcharna med Crowdin Cloud QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi. Alla nya förslag verifierades genom API-avläsning. Batch 13 innehåller 64 förslag. Batch 14–21 har granskats. Batch 21 tillförde 64 förslag, batch 22 tillförde 30 och batch 23 tillförde 35 och batch 24 tillförde 28 och batch 25 tillförde 22; samtliga har 0 l10n-lint-fel/varningar och verifierades via API. QA-notiserna gäller produktnamn och tekniska termer.

## Aktuell status

- Crowdin har 6 033 källsträngar. API:t visar **4 082 strängar med svenskt förslag** och **1 951 utan förslag**.
- `l10n-lint` för aktuell export: **2 fel, 21 varningar** över 1 216 enheter. Se `l10n-lint.json` för detaljer om befintliga poster.
- Crowdin QA:s notiser i batcharna gäller främst produktnamn och BibTeX-termer; en särskild symbolnotis beror på att svensk plural inte använder källans `(s)`-konstruktion. Platshållare kontrollerades.
- Granskningen fortsätter; kvarvarande strängar behöver översättas och förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF, API-avläsningar, batchar, QA, lint och verifieringar finns i samma katalog.
