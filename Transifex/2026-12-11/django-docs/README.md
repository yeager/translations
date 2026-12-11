# Django-dokumentationen – svensk Transifex-l10n

Datum: 2026-12-11
Projekt: `o:django:p:django-docs`
Språk: `l:sv`

## Resultat hittills

Hämtade alla 12 aktuella svenska PO-filer från Transifex och arbetade lokalt med dem. Två batcher med säkerhetsnotiser i resursen `releases` är nu granskade, översatta och inskickade via API:t. Batch 1 omfattar 18 strängar i Django 5.2.18; batch 2 omfattar 18 strängar i Django 5.2.19. Oberoende API-readback bekräftade exakt måltext för samtliga 36.

Efter batch 2 visar API-statistiken 33 582/33 777 översatta strängar och 195 tomma. Kvarvarande tomma mål finns i `releases` (168), `reference` (77) och `internals` (60). Övriga resurser är helt översatta.

Kontot har rollen `translator`. Transifex `reviewed`-flaggan är därför fortsatt avstängd för de 36 strängarna; den manuella radgranskningen och API-readbacken är dokumenterade lokalt.

## Kvalitetskontroller

- `msgfmt --check --check-format`: godkänt för alla 12 fullständiga PO-filer och alla tre batchfilerna. Två andra, oförändrade PO-filer ger varningar om befintliga headerfält.
- `l10n-lint --language sv --terminology`: 0 fel. Batch 1 har sex, batch 2 fem och batch 3 nio varningar om CVE-/versionsnummer eller identifierargränser; dessa tekniska identifierare måste bevaras. Batch 4 gav inga lintfel eller varningar. Batch 5 gav 0 lintfel och 7 varningar på datum/CVE-gränser, och batch 6 gav 0 lintfel och 6 motsvarande varningar; CVE-identifierarna har bevarats.
- `svlang svengelska` och `svlang skrivregler --enable-interpunktion`: inga träffar i någon av batcherna.
- `svlang check`: naturlighet 10/10 för alla sex batcherna. Ovanliga ord och Hunspell-träffar är Django-/Python-identifierare, CVE-id:n och tekniska termer; de granskades manuellt.
- Sphinx-roller, korsreferensmål, inline-kod och escaped radbrytningar verifierades mot källtexten.

## Underlag

De 12 resursfilerna (`contents.sv.po`, `faq.sv.po`, `glossary-1.sv.po`, `howto.sv.po`, `index.sv.po`, `internals.sv.po`, `intro.sv.po`, `misc.sv.po`, `reference.sv.po`, `releases.sv.po`, `topics.sv.po` och `website-strings.sv.po`) är fullständiga lokala nedladdningar från Transifex. `releases.sv.po` har uppdaterad revisionsdatumstämpel och innehåller de 146 inskickade texterna. `batch-001-review.sv.po` och `batch-002-review.sv.po` , `batch-003-review.sv.po` och `batch-004-review.sv.po` och `batch-005-review.sv.po` och `batch-006-review.sv.po` innehåller radgranskningarna. API-förslagen, preflight, PATCH-svar, oberoende readbacks, aktuella listor över tomma mål och resursstatistiken sparas bredvid.

Alla sex batchernas käll-/målpar lades även till i `yeager/swedish-tm` i den generella Transifex-TMX-filen och i separata daterade Django-TMX-filer.
