# Django-dokumentationen – svensk Transifex-l10n

Datum: 2026-12-11
Projekt: `o:django:p:django-docs`
Språk: `l:sv`

## Första kompletteringsbatchen

Hämtade alla 12 aktuella svenska PO-filer från Transifex och arbetade lokalt med dem. Före ändringen hade projektet 33 436 översatta strängar av 33 777; 341 saknade svensk text. Den första batchen fyller i 18 strängar i resursen `releases`, från Django 5.2.18:s säkerhetsnotiser. De lokala översättningarna skickades via Transifex API och lästes sedan tillbaka oberoende. Alla 18 måltexter matchar exakt.

Efter batchen visar API-statistiken 33 454/33 777 översatta strängar och 323 tomma. Kvarvarande tomma mål finns i `releases` (186), `reference` (77) och `internals` (60). Samtliga andra resurser är helt översatta.

Kontot har rollen `translator`. Därför är Transifex `reviewed`-flaggan fortsatt avstängd för de 18 strängarna; den manuella radgranskningen och API-readbacken är dokumenterade lokalt.

## Kvalitetskontroller

- `msgfmt --check --check-format`: godkänt för alla 12 fullständiga PO-filer och den separata batchfilen. Två andra, oförändrade PO-filer ger varningar om befintliga headerfält.
- `l10n-lint --language sv --terminology`: 0 fel. Sex varningar gäller CVE-nummer och versionsnummer med bindestreck; dessa identifierare måste bevaras oförändrade.
- `svlang svengelska` och `svlang skrivregler --enable-interpunktion`: inga träffar.
- `svlang check`: naturlighet 10/10. Ovanliga ord och stavningsverktygets träffar är Django-/Python-identifierare, CVE-id:n och tekniska termer; de granskades manuellt.
- Sphinx-roller, korsreferensmål, inline-kod och escaped radbrytningar verifierades mot källtexten.

## Underlag

De 12 resursfilerna (`contents.sv.po`, `faq.sv.po`, `glossary-1.sv.po`, `howto.sv.po`, `index.sv.po`, `internals.sv.po`, `intro.sv.po`, `misc.sv.po`, `reference.sv.po`, `releases.sv.po`, `topics.sv.po` och `website-strings.sv.po`) är fullständiga lokala nedladdningar från Transifex. `releases.sv.po` har uppdaterad revisionsdatumstämpel och innehåller de 18 inskickade texterna. `batch-001-review.sv.po` är den isolerade radgranskade delmängden. API-förslaget, preflight, PATCH-svar, oberoende readback, full aktuell lista över 323 återstående tomma mål och resursstatistiken sparas bredvid.

Batchens 18 granskade käll-/målpar lades även till i `yeager/swedish-tm` i den generella Transifex-TMX-filen och i en daterad Django-TMX-fil.
