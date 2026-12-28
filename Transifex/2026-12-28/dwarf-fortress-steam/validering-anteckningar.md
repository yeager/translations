# Validering

API-återläsning finns per ändrad sträng i readback.json. Tekniska Lua-namn, FMOD-sökvägar, C++-signaturer och referensnamn i rådata har i förekommande fall behållits oförändrade. De måste stämma med programmets referenser.

msgfmt kontrollerar PO-syntax. l10n-lint kördes utan --gtk. Dess varningar om dubbla ord i rådata avser bland annat singular- och pluralfält med samma värde. Varningar om NAME och andra taggar måste bedömas enligt Dwarf Fortress rådatasyntax. Varningar om skiljetecken och blanksteg kan förekomma i sammansatta textfragment. De är inte generellt godkända undantag. Se lint-verifierade.json för posterna. Helhetsfilen innehåller fortfarande tomma poster och validerar därför inte som komplett.

Hunspell-kandidaterna omfattar bland annat tekniska identifierare, namn och speltermer. TBX-kandidater finns i tbx-kandidater.json. De kräver kontextuell bedömning.
