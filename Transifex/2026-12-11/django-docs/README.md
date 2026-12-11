# Django-dokumentationen – svensk Transifex-l10n

Datum: 2026-12-11
Projekt: `o:django:p:django-docs`
Språk: `l:sv`

## Resultat

Hämtade alla 12 aktuella svenska PO-filer från Transifex. Tretton batcher har radgranskats, översatts och skickats in via API: 18 strängar i Django 5.2.18, 18 i 5.2.19, 23 i 5.2.20, 23 i Django 6.1.3–6.1.5, 35 i säkerhetsnotiserna från 2 december, 29 från 3 november, 24 från 6 oktober och 34 övriga releaseposter. Oberoende API-readback bekräftade samtliga 341 måltexter. De 77 batcherna i `reference` och 60 i `internals` fyllde projektets sista tomma strängar. Samtliga 12 fullständiga PO-filer hämtades därefter på nytt från API:t och fick uppdaterade `PO-Revision-Date`-datum.

Efter batch 13 visar Transifex 33 777/33 777 översatta strängar; alla 12 resurser är kompletta.

Kontot har rollen `translator`, så Transifex `reviewed`-flaggan är avstängd för de 341 strängarna. Radgranskning och readback dokumenteras i batchunderlagen.

## Kvalitetskontroller

- `msgfmt --check --check-format` godkänt för de 12 fullständiga PO-filerna och alla 13 batchfilerna. Två oförändrade PO-filer har befintliga header-varningar.
- `l10n-lint --language sv --terminology`: noll fel i alla batcher. Varningar: batch 1 sex, batch 2 fem, batch 3 nio, batch 4 noll, batch 5 sju, batch 6 sex, batch 7 fyra och batch 8 tre. De gäller främst CVE-id:n, datumgränser och tekniska identifierare som ska bevaras.
- `svlang svengelska` och `svlang skrivregler --enable-interpunktion`: inga skrivregelfel i batcherna. Enstaka markeringar för etablerade tekniska termer och länkroller har granskats manuellt.
- Hunspell-träffar och ovanliga ord granskades manuellt; de är tekniska identifierare och termer. Sphinx-roller, korsreferensmål, inline-kod, länkar och escaped radbrytningar kontrollerades mot källtexten.

## Arkiv

De 12 fullständiga resursfilerna är `contents.sv.po`, `faq.sv.po`, `glossary-1.sv.po`, `howto.sv.po`, `index.sv.po`, `internals.sv.po`, `intro.sv.po`, `misc.sv.po`, `reference.sv.po`, `releases.sv.po`, `topics.sv.po` och `website-strings.sv.po`. `batch-001-review.sv.po` till `batch-013-review.sv.po` innehåller granskningarna. Här finns också API-förslag, preflight, svar och readback, QA-resultat, aktuell blanklista och statistik.

Alla 13 batchers käll-/målpar finns i `yeager/swedish-tm` i den generella Transifex-TMX-filen och i separata daterade Django-TMX-filer.
