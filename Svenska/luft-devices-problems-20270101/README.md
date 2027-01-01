# Luft – enhetsinställningar, problemflaggor

24 flaggade poster granskades mot källtext och kommentarer. Två tangentbordsfraser förtydligades i Babblebird. 22 behölls. Tangentnamnen följer märkningen på tangentbordet enligt källkommentaren.

API-återläsningen visade 24 matchande måltexter, oförändrade källor och status translated utan stale. Problemflaggor för identiska tangentnamn kan kvarstå. Formellt godkännande och införande i huvudgrenen är inte verifierade.

changes.json innehåller beslut och skäl per rad. build.py kontrollerar Fluent-syntax och variabler. verify.py jämför med tjänsten.

Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och 0 varningar. Minnesträffar på korta tangentnamn är inte oberoende bevis på översättningens riktighet.
