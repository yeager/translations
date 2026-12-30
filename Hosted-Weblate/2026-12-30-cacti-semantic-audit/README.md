# Cacti – semantisk kontroll

Tre aktiva katalogposter fick korrigeringsförslag. Två förekomster av beskrivningen av RRD-säkerhetskopiering saknade villkoret om att katalogen inte är tom. En REST API-beskrivning hade fel genus och otydlig meningsbyggnad. source-evidence.json binder förslagen till källkodens revisioner och filer.

En äldre post ”Not Authorized” hade måltexten ”Auktoriserad”, men var markerad som föråldrad i den sparade PO-filen. Den har därför uteslutits från förslagen.

Msgfmt och l10n-lint passerade. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Underlaget bygger på sparade kataloger. Weblates API svarade HTTP 520, så aktuella måltexter kunde inte verifieras och förslagen har inte skickats in.
