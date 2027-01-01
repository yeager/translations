# Luft – Meet Luft, svenska problemflaggor

29 automatiskt flaggade poster granskades mot källtext och kommentarer. Tre formuleringar förbättrades och sparades i Babblebird. 26 behölls eftersom de motsvarar källan, bland annat tangentnamn och rena Fluent-variabler. Problemflaggor kan därför finnas kvar.

Alla 29 måltexter matchade vid API-återläsning. Källorna var oförändrade och posterna hade status translated utan stale. Formellt godkännande och införande i huvudgrenen är inte verifierade.

changes.json innehåller beslut och skäl per rad. build.py kontrollerar Fluent-syntax och variabler. verify.py jämför med tjänsten.

Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och två interpunktionsvarningar för samma text. Svensk slutpunkt används i den fullständiga meningen.
