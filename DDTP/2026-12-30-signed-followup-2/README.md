# DDTP – ytterligare källjämförelse

Sju signerade svenska beskrivningar har stycken utan motsvarighet i den signerade engelska texten. Förslagen tar bort dessa stycken och bevarar de övriga, inklusive aptitude:s skämtsamma avslutning. Se proposals.json för källtext och förslag.

Strukturkontroll och msgfmt passerade. L10n-lint rapporterade noll fel och en skiljeteckenvarning för aptitude. Svlang, Hunspell, FOSS-termbanken och svenska TMX-minnen användes som stöd. Termträffar behöver bedömas i sammanhanget.

Den publicerade revisionen kunde inte verifieras för alla berörda paket. Förslagen är lokala och har inte skickats in. Kontrollera aktuell publicerad text och paketets fullständiga källbeskrivning före eventuell ändring.

## Verifiering mot Debian

Den lokala engelska översättningsfilens SHA-256 matchar den signerade InRelease-filen. Signaturen verifierades med Debians arkivnyckelring. Samtliga nio förslags källtexter och Description-md5 matchar det verifierade underlaget. Se index-verification.json. Kirigamis kortbeskrivning har också justerats för att utelämna det obelagda tillägget ”data”.
