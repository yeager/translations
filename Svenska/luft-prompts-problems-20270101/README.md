# Luft – appförfrågningar, problemflaggor

22 poster granskades mot källtext och kommentarer. Två formuleringar rättades i Babblebird. Övriga behölls, bland annat tangentmärkningar och pappersformatens namn.

Alla 22 måltexter matchade vid API-återläsning med oförändrade källor och status translated utan stale. Formellt godkännande och införande i huvudgrenen är inte verifierade.

changes.json innehåller beslut och skäl per rad. build.py kontrollerar Fluent-syntax och variabler. verify.py jämför med tjänsten.

Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och två interpunktionsvarningar för frågan ”Vad innehåller den?”. Frågetecknet behålls i svenskan.
