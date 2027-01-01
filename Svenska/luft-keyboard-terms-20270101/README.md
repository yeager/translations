# Luft – dödtangenter i tangentbordsredigeraren

14 poster med termen ”dead key” kontrollerades mot Babblebird. I 13 poster ersattes varierande benämningar med dödtangent eller dess böjningsformer. En redan korrekt post behölls. Ändringarna sparades i Babblebirds gränssnitt.

verification.json visar att samtliga 14 måltexter matchade vid återläsning, att källorna var oförändrade och att ingen post var inaktuell. Formellt godkännande och införande i en systemutgåva har inte verifierats.

Fluent-syntax och variabler kontrollerades i build.py. Msgfmt, l10n-lint, svlang, skrivregler, svengelska, hunspell-sv, svenska översättningsminnen och Swedish FOSS Terminology kördes. L10n-lint gav 0 fel och 0 varningar. Hunspell flaggade flera böjningar av dödtangent samt platshållare och Compose. Termbanken gav ingen direkt träff på dead key. Terminologivalet är en språklig bedömning.
