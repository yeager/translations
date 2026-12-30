# Peach – samlat svenskt granskningsunderlag

Fyra lokala kandidater jämfördes med de sparade Weblate-exporterna för catalog, manage, server och dev. Underlaget bygger på källrevision 945ae9bbcc3f6fb3a98271d8ac22a6a347497041.

Av 8 955 poster föreslås 5 478 ändringar. 3 248 värden är oförändrade. 220 pluralposter har lämnats kvar för separat hantering av singular och plural. Sex poster har avvikande radbrytningsgränser och tre har avvikande kod, flaggor, URL eller HTML. Se summary.json och skipped.json.

candidates/ innehåller PO-filer med förslag. delta.json visar föreslagen ändring per nyckel. sources/ innehåller underlaget för build.py. Exporternas källtexter och kontext bevaras i kandidatfilerna.

Msgfmt passerade för alla fyra kandidater, med varningar för exporterade standardvärden i huvudena. L10n-lint gav noll fel och 1 332 varningar för ändringarna. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Träffarna kräver kontextuell bedömning.

Detta är ett lokalt jämförelseunderlag. Alla förslag har inte granskats oberoende i sitt gränssnitt. Weblates API svarade HTTP 429 med Retry-After. Ingen samlad uppladdning har gjorts. Kontrollera aktuell Weblate-status och nyare ändringar före eventuell publicering.
