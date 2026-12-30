# DDTP – granskning av signerade svenska beskrivningar

Två signerade svenska texter innehåller ett extra stycke som saknar stöd i den signerade engelska källtexten. För gcc-17 beskriver stycket ett beroendepaket för en korskkompilator. För php8.6-imagick påstår det att paketet är ett tomt metapaket. proposals.json innehåller förslag med de extra styckena borttagna.

Den publicerade texten kunde inte hämtas via DDTP vid kontrollen. Förslagen är därför lokala och har inte skickats in. Kontrollera aktuell publicerad revision före eventuell ändring.

Strukturkontroll, msgfmt och l10n-lint passerade. Svlang, Hunspell, FOSS-termbanken och installerade svenska TMX-minnen användes som stöd. review.py kontrollerar källans hash och bygger förslagen från den lokala signerade inventeringen.
