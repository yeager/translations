# Jämförelse med verifierat översättningsminne

Kontrollen jämförde aktuella råvärden från Lokalise med HA Core- och MA-minnena genom översättnings-ID, nyckel och exakt engelsk text. Avvikande svenska värden kan vara senare ändringar från andra översättare.

För fortsatt kontroll valdes poster utan granskningsmarkering eller lokal granskning under de senaste två månaderna, med källtext som matchade aktuell kod. l10n-lint med terminologi, hunspell-sv och svlangs skrivregler kördes på urvalet. Lint rapporterade sju längdvarningar och inga fel. Inga svenska värden skrevs över i denna kontroll.

Resultat och avgränsning finns i audit.json.
