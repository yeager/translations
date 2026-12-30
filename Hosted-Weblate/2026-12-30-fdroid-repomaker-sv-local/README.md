# F-Droid Repomaker – lokal svensk översättning

224 Django-poster och 65 JavaScript-poster har översatts och språkgranskats lokalt. Pluralformer, platshållare och HTML-taggar bevaras. Källnycklarna jämfördes med Weblates aktuella engelska exporter och stämde för båda komponenterna.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-foss-terminology och 15 svenska TMX-minnen användes. Lint rapporterade 0 fel och 16 varningar. Term- och minnesträffar är underlag för bedömning. Verktygen verifierar inte hela den språkliga innebörden.

Weblate nekade skapande av svenska språkfiler med HTTP 403. Översättningarna är därför lokala och har inte skickats till Weblate. Se även fdroid-missing-language-activation.

build-django.py och build-js.py bygger respektive svensk PO-fil från de medföljande källfilerna.
