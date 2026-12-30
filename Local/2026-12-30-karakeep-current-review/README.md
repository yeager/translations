# Karakeep – svensk uppföljning

Aktuell main-revision finns i upstream/revision.txt. De fyra engelska och svenska katalogerna är byte för byte oförändrade sedan förra kontrollen.

Elva formuleringar har förbättrats, bland annat versionsinformation, API-nycklar och listtyper. followup.patch appliceras efter förslaget i karakeep-sv-followup-20261230/proposed/. Patchens resultat verifierades byte för byte.

msgfmt och l10n-lint passerade utan fel eller varningar. Svlang, Hunspell, FOSS-terminologibanken och svenska TMX-minnen användes som stöd. i18next renderade 1 572 webbsträngar och 884 mobilsträngar utan upptäckta interpolationsfel. Fullständig UI- och enhetstestning saknas.

Förslaget är lokalt. Ingen PR eller extern kontakt gjordes. Projektets bidragsregler kräver samordning med underhållarna och personlig granskning av bidragsgivaren.
