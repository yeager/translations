# Unvanquished – svenska återkomstpunkter

Källrevision 4581983b1133143d14c6689382f9c81c2f254804 räknar återkomstbyggnader via SpawnerComponent och visar antalet i kön. Två svenska poster använde ”startpunkt” respektive ”återkomstplats”. De använder nu ”återkomstpunkt”, i linje med befintliga speltexter.

Hela PO-filen skickades via Weblate. Båda posterna, inklusive pluralformerna, verifierades genom återläsning. changes.json och result.json dokumenterar arbetet.

Alla 1 268 poster kontrollerades för spelmarkörer, färgkoder och hakparentesmarkörer. Msgfmt passerade för de ändrade posterna. För hela filen ger msgfmt och l10n-lint två befintliga fel vid källsträngarnas c-format-markeringar. Speltexten använder $3$ följt av ett bokstavligt procenttecken. Lint rapporterar också 12 varningar. Källmallens markeringar har lämnats oförändrade.

Svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd för de ändrade texterna. Spelet kördes inte.
