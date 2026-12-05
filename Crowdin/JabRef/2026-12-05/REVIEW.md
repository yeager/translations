# JabRef — svensk Crowdin-granskning

Datum: 2026-12-05 · språk `sv-SE`.

## Utfört

- Hämtade projektets källsträngar och svenska Crowdin Cloud-förslag lokalt för granskning.
- Radgranskade tillgängliga översättningar, rättade och kompletterade strängar i kontextuella batchar.
- Kontrollerade Crowdin QA, `l10n-lint`, `hunspell -d sv_SE`, svensk översättningsminnesmatchning och svensk FOSS-terminologi.
- Skickade förslagen via Crowdin Cloud API och verifierade nya strängar via efterföljande API-avläsning.
- Arkiverade strängurval, batchar, QA-resultat, API-verifieringar och aktuella exporter.

## Aktuell status

- 2,326 av 6,033 källsträngar har minst ett svenskt förslag; 3,707 saknar fortfarande förslag.
- `l10n-lint` för aktuell XLIFF-export: 2 fel och 19 varningar över 1,216 enheter. Se `l10n-lint.json` för detaljer; äldre och ej granskade innehåll påverkar resultatet.
- Nya manuella batchar har separata lint- och Crowdin QA-resultat. Förslag som skickats in kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF före/efter, Crowdin Cloud API-avläsningar, batchar, QA, lint och manifest finns i samma katalog.
