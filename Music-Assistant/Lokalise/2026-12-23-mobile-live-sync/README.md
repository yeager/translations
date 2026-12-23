# Music Assistant Mobile — Lokalise- och locale-synk

Kontrollerad 2026-12-23. Officiell appkälla: `music-assistant/mobile-app` commit `999195c874b9f09c54eccb32f10d910702fe326d`.

## Svensk locale och omfattning

Källträdet innehåller `composeApp/src/commonMain/composeResources/values-sv-rSE/strings.xml` med 774 resurser inklusive pluralformer. Lokalise-projektet har 774 motsvarande nycklar; inga saknas i någon riktning. Alla svenska mål är ifyllda och har `fuzzy=false`, `unverified=false`.

Androids `generateLocalesConfig` hämtar språken från `values-*`-mapparna och manifestet använder den genererade konfigurationen. iOS `Info.plist` listar `sv-SE`; `scripts/sync-ios-localizations.py` bygger listan från samma locale-mappar. Därmed är svenska aktiverat för båda apparna i källan.

## Live-jämförelse

Jämförelsen normaliserade Compose/Lokalise-formatet för placeholders (`[%1$i]` mot `%1$d`) och radbrytningar. Sju svenska texter skiljer sig från den incheckade resursfilen: fyra tidigare granskade förbättringar (`settings_server_host` och tre shuffle-statusar) samt tre skillnader som redan noterats i granskningen 2026-12-22 (`settings_app_version_info`, `settings_about_music_assistant_description`, `settings_server_volume_hint`). De live-målen i Lokalise saknar fuzzy- och unverified-flaggor. Källdumpen följer Lokalise synkflödet; den har inte ändrats här.

## Granskningsverktyg

- `l10n-lint`: 785 singular- och pluralposter, 0 fel och 8 varningar. Fyra varningar gäller slutpunkt i kompletta svenska meningar där engelskan saknar punkt; de är accepterade som svensk interpunktion. Övriga är informationsnivå.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang consistency`: inga interna konsistensfel.
- Hunspell markeringar gäller huvudsakligen produkt- och tekniknamn (`Music`, WebRTC, Sendspin, FLAC, URI med flera).
- `swedish-tm` och `swedish-foss-terminology` konsulterades; appens domänspecifika ”Slumpvis ordning” behålls konsekvent.

Ingen Lokalise-text ändrades i denna avstämning.
