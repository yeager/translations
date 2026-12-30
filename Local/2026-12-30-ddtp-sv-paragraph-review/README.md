# DDTP – granskning av styckeindelning

Tre lokala förslag för gcc-17, php8.6-imagick och clamav-doc har jämförts med de engelska källtexterna i den signerade inventeringen. Tidigare kandidater innehöll extra stycken som inte hörde till respektive källtext. Förslagen tar bort dessa och bevarar de avsedda styckena.

proposals.json innehåller källtext, tidigare kandidat, nytt förslag och källans identifierare. build.py återskapar förslagen från inventeringen. delta.po är ett granskningsunderlag.

msgfmt och l10n-lint passerade. Svlang, Hunspell, svenska TMX-minnen och FOSS-terminologibanken användes som stöd.

Förslagen har inte publicerats eller godkänts. De aktiva DDTP-jobbens filer och köer har lämnats oförändrade.
