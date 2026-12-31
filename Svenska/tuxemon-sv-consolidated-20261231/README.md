# Tuxemon – sammanhållen svensk katalog

Leveransfilen finns under delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po.
Den innehåller 5 400 unika nycklar från utvecklingsrevision
30b0514c9d451343e23980ba5baef4fd4d7545e9. Källan har 5 403 poster.
Två nycklar har motstridiga engelska värden, tm_all_in_description och
crystal_town. De behöver separata nycklar i källprojektet. Katalogen använder
det första värdet för respektive nyckel.

Tjugonio riktade korrigeringar av unika nycklar dokumenteras i corrections.json. Två ovanliga
formatfält i dialogen har återställts till källans exakta form och en avslutande
radbrytning har återställts. Ortnamnet Crystal och två texter för tangentbindningar har korrigerats.
Tre dialograder och fem artbeskrivningar har fått tydligare och mer idiomatisk svenska. Tekniknamnen
Analys och Solsyntes används konsekvent i handböcker och dialog.
terminology.tsv och check-terminology.py dokumenterar och kontrollerar detta.
Två par identiska engelska texter har också fått enhetliga svenska värden.
check-duplicate-text.py söker efter olika översättningar av identiska källtexter
längre än 20 tecken. Inga sådana skillnader återstår i katalogen.

## Verifiering

Projektets egen språkläsare och Babel-kompilator laddade alla 5 400 värden.
Formatfält jämfördes med samtliga engelska källvärden utan avvikelser.
Full spelkörning har inte verifierats.

context-qa/catalog.po kopplar varje nyckel till engelsk källtext för språkverktygen.
Där passerade msgfmt och l10n-lint rapporterade 0 fel och 3 varningar.
Den ursprungliga nyckelbaserade PO-filen får ett GNU msgfmt-fel eftersom
dialogens översättning slutar med radbrytning medan nyckeln saknar den.
Projektets egen Babel-baserade kompilator accepterar filen, vilket
test-delivery.py verifierar. Den engelska upstream-filen innehåller också
dubbla nycklar och ett PO-syntaxfel vid direkt GNU-validering.

Svlang, hunspell-sv, swedish-foss-terminology och 15 svenska
översättningsminnen kördes. context-qa innehåller term- och minnesträffar.
De är granskningsstöd. En oberoende manuell radgranskning av alla texter
återstår. Gitleaks fann inga träffar i den slutliga leveransen.

fetch-source.py hämtar de fixerade källfilerna med gh. Kör sedan
verify-source.py och test-delivery.py med sökvägen
~/.cache/tuxemon-runtime-sv-20261231 som argument till det senare.
make-context-qa.py återskapar den engelskt kontextualiserade QA-katalogen.

Ingen fil skickades till Weblate. Den tidigare kontrollen fick HTTP 403 vid
aktivering och Weblates engelska export skiljde sig från utvecklingsgrenen.

Kör bash run-qa.sh för att upprepa de automatiska kontrollerna och projektets katalogtest.

## Fördjupad dialoggranskning

Sju ytterligare rättningar har gjorts efter jämförelse med engelsk dialog.
De omfattar bland annat talet vid Omnichannels jubileum, radioprogrammet
och dialogen om Drokoron. Rättningarna finns i corrections.json och
refine-dialogue.py. Projektets språkläsare laddade åter alla 5 400 värden.
Automatisk granskning gav 0 lintfel och 3 varningar. En oberoende manuell
granskning av samtliga 5 400 poster återstår.
