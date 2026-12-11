# Django-dokumentationen – svensk Transifex-l10n

Datum: 2026-12-11
Projekt: `o:django:p:django-docs`
Språk: `l:sv`

## Resultat hittills

Hämtade alla 12 aktuella svenska PO-filer från Transifex och arbetade lokalt med dem. Fyra batcher i resursen `releases` är nu granskade, översatta och inskickade via API:t: 18 strängar i Django 5.2.18, 18 i 5.2.19, 23 i 5.2.20 samt 23 i Django 6.1.3–6.1.5. Oberoende API-readback bekräftade exakt måltext för samtliga 82 strängar.

Efter batch 4 visar API-statistiken 33 518/33 777 översatta strängar och 259 tomma. Kvarvarande tomma mål finns i `releases` (122), `reference` (77) och `internals` (60). Övriga resurser är helt översatta.

Kontot har rollen `translator`. Transifex `reviewed`-flaggan är därför fortsatt avstängd för de 82 strängarna; den manuella radgranskningen och API-readbacken är dokumenterade lokalt.

## Kvalitetskontroller

- `msgfmt --check --check-format`: godkänt för alla 12 fullständiga PO-filer och alla fyra batchfilerna. Två andra, oförändrade PO-filer ger varningar om befintliga headerfält.
- `l10n-lint --language sv --terminology`: 0 fel. Batch 1 har sex, batch 2 fem och batch 3 nio varningar om CVE-/versionsnummer eller identifierargränser; dessa tekniska identifierare måste bevaras. Batch 4 gav inga lintfel eller varningar.
- `svlang svengelska` och `svlang skrivregler --enable-interpunktion`: inga träffar i alla fyra batcherna.
- `svlang check`: naturlighet 10/10 för alla fyra batcherna. Ovanliga ord och Hunspell-träffar är Django-/Python-identifierare, CVE-id:n och tekniska termer; de granskades manuellt.
- Sphinx-roller, korsreferensmål, inline-kod och escaped radbrytningar verifierades mot källtexten.

## Underlag

De 12 resursfilerna (`contents.sv.po`, `faq.sv.po`, `glossary-1.sv.po`, `howto.sv.po`, `index.sv.po`, `internals.sv.po`, `intro.sv.po`, `misc.sv.po`, `reference.sv.po`, `releases.sv.po`, `topics.sv.po` och `website-strings.sv.po`) är fullständiga lokala nedladdningar från Transifex. `releases.sv.po` har uppdaterad revisionsdatumstämpel och innehåller de 82 inskickade texterna. `batch-001-review.sv.po`, `batch-002-review.sv.po`, `batch-003-review.sv.po` och `batch-004-review.sv.po` innehåller radgranskningarna. API-förslagen, preflight, PATCH-svar, oberoende readbacks, aktuella listor över tomma mål och resursstatistiken sparas bredvid.

Alla fyra batchernas käll-/målpar lades även till i `yeager/swedish-tm` i den generella Transifex-TMX-filen och i separata daterade Django-TMX-filer.
