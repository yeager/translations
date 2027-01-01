# Luft – Schelf, problemflaggor

24 poster granskades mot källtext och kommentarer. Tre rättades i Babblebird. Övriga behölls, bland annat produktnamn, etablerade svenska ord och exempeladresser.

Alla 24 måltexter matchade vid API-återläsning med oförändrade källor och status translated utan stale. Formellt godkännande och införande i huvudgrenen är inte verifierade.

changes.json innehåller beslut och skäl per rad. build.py kontrollerar Fluent-syntax och variabler. verify.py jämför med tjänsten.

Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och tre interpunktionsvarningar för CLI-texten. Fullständiga svenska meningar har slutpunkt.
