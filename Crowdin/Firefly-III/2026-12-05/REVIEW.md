# Firefly-III — svensk Crowdin-granskning

Datum: 2026-12-05 · språk `sv-SE`.

## Utfört

- Hämtade projektets källsträngar och svenska Crowdin Cloud-förslag lokalt för granskning.
- Radgranskade tillgängliga översättningar, rättade och kompletterade strängar i kontextuella batchar.
- Kontrollerade Crowdin QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi.
- Skickade förslagen via Crowdin Cloud API och verifierade nya strängar via efterföljande API-avläsning.
- Arkiverade strängurval, batchar, QA-resultat, API-verifieringar och aktuella exporter.

## Aktuell status

- 2,732 av 4,033 källsträngar har minst ett svenskt förslag; 1,301 saknar fortfarande förslag.
- `l10n-lint` för aktuell XLIFF-export: 0 fel och 731 varningar över 4,033 enheter. Se `l10n-lint.json` för detaljer; äldre och ej granskade innehåll påverkar resultatet.
- Nya manuella batchar har separata lint- och Crowdin QA-resultat. Förslag som skickats in kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF före/efter, Crowdin Cloud API-avläsningar, batchar, QA, lint och manifest finns i samma katalog.
