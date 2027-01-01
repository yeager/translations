# Luft – svenska skyddsinställningar

31 poster i granskningskön radgranskades mot aktuell engelsk källa och sparades i Babblebird. API-återläsningen visade 31 matchande översättningar, oförändrade källor och status translated utan stale. Formellt godkännande och införande i huvudgrenen är inte verifierade.

inventory.json bevarar ursprungsläget. translations.txt och build.py bygger changes.json och catalog.po. verify.py läser tillbaka tjänstens värden.

Fluent-syntax och variabler kontrollerades. Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och 4 interpunktionsvarningar för två texter. Svenskan använder slutpunkt i fullständiga meningar. Stavnings- och termträffar behöver kontextuell bedömning.
