# F-Droid-webbplatsen – svensk byggverifiering

Källrevision [d191fea](https://gitlab.com/fdroid/fdroid-website/-/commit/d191fea4ff34483ce4526d756d414e59dca4826c). Svenska aktiverades lokalt i _config.yml med bifogad patch. [MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) var fortfarande ett öppet utkast vid kontrollen. Ingen ändring av MR eller publicering har gjorts.

## Filer
- website-docs.sv.po, website-pages.sv.po och website-posts.sv.po är hela svenska PO-filer för Weblate.
- strings.sv.json och tutorials.sv.json motsvarar _data/sv/strings.json respektive _data/sv/tutorials.json.
- fix-build-docs.py rättar tio textsträngar och bevarar tre kodexempel efter po4a:s regenerering. reviewed-changes.json visar de granskade texterna.
- complete-data.py kompletterar två webbsträngar och 20 Taler-handledningsfält. verify-build.py kontrollerar kataloger och renderade sidor.

## Resultat
Projektets i18n.sh kördes i en isolerad miljö. Testet upptäckte att den incheckade dokumentationsmallen låg efter källan. Före rättningen utelämnade po4a Inclusion_Policy.md. Efter rättningen genererades 42 svenska dokumentationssidor. PO-filerna innehåller 2 030 dokumentationsposter, 270 sidposter och 4 890 nyhetsposter utan tomma eller fuzzy-markerade poster.

Jekyll-bygget för engelska och svenska lyckades med projektets låsta Git-pluginrevisioner och lokalt extraherade distributionspaket. Jekyll-versionen var 4.4.1. Den svenska startsidan, policysidan och Taler-handledningen verifierades i den genererade HTML-koden. Bygget loggade 15 804 destinationskonflikter, huvudsakligen paketadresser, och dessa är inte utredda. Det är ett lokalt byggtest med språkbegränsning, ingen verifierad produktionsdistribution.

Msgfmt godkände PO-filerna. L10n-lint gav 0 fel och 2 varningar om avslutande punkt i den riktade kontrollen av 32 texter. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Fullständig oberoende manuell granskning av alla äldre texter har inte verifierats.

Weblate-uppladdning återstår. Tidigare försök att skapa de tre svenska PO-översättningarna nekades med HTTP 403. Uppladdning och aktivering måste verifieras i respektive officiellt system.
