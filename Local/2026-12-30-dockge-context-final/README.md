# Dockge – kontextgranskning

Fyra svenska etiketter och instruktioner förtydligades mot gränssnittets källkod på master 0329dabb5003f206d4fd9f7403a6af26d7138497. Nätverksavsnittet ligger under containerlistan, så hänvisningen till höger sida togs bort. Användar- och värdnamn samt kommandot för att söka igenom stackmappen förtydligades.

review.patch gäller hela den svenska katalogen mot upstream. Omvänd tillämpningskontroll och git diff --check passerade. Vue I18n renderade 150 nycklar i 158 varianter utan varningar. Frontendbygget passerade.

Msgfmt, l10n-lint, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes på ändringarna. L10n-lint rapporterade en skiljeteckenvarning eftersom den svenska värdnamnstexten saknar källans kolon. Formuleringen bedömdes fungera som platshållare.

Weblate kräver autentisering. Ingen uppladdning eller PR gjordes.
