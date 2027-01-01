# JASP Desktop – sammanhållet datasetmeddelande

Utifrån revision 7cd6048ac144dc1e06a72e794955aed47f8e7c4d i PR 6531 har ett lokalt förslag tagits fram för diagnostiken vid ogiltiga datasetval. Det befintliga R-felet fogar samman flera strängar. Förslaget använder gettextf med positionsargument så att hela meddelandet kan översättas.

proposed.patch innehåller källändringen och catalog.po innehåller det svenska förslaget. build.py återskapar förslaget från source.cpp. Ingen ändring har skickats till upstream.

## Kontroller
- verify.py tillämpade patchen på källfilen och jämförde resultatet med den föreslagna filen.
- Msgfmt och två körningar av det genererade R-uttrycket med svensk katalog passerade.
- L10n-lint gav 0 fel och varningar. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen användes. Inga exakta minnesträffar hittades.
- Fullständig C++-byggnad och integration i Desktop har inte testats. Förslaget kräver ordinarie katalogextraktion och granskning före integration.
