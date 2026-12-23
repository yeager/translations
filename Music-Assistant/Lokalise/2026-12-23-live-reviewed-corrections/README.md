# Music Assistant – livegranskning och verifierade korrigeringar

Datum: 2026-12-23
Kontroll: färsk Lokalise API-export efter sparning och API-readback

## Omfattning

Liveexporten innehöll 3 436 frontendnycklar, 774 mobilnycklar, 3 438 servernycklar och 180 aktiva desktopnycklar. Samtliga hade svenska värden; inga tomma, fuzzy eller unverified mål hittades.

## Verifierade ändringar

Tio svenska värden uppdaterades i Lokalise. Varje post förkontrollerades mot nyckel-ID, engelsk källtext, translation-ID och befintligt svenskt värde. Efter PUT lästes det nya värdet tillbaka från API:t och matchade exakt.

| Nyckel | Före | Efter |
|---|---|---|
| `queue_clear` | Rensa kö | Rensa kön |
| `provider.airplay.config_entries.mrp_pairing_pin.label` | Ange den fyrsiffriga parkopplingskod som visas på enheten | Ange den fyrsiffriga parningskoden som visas på enheten |
| `provider.playlist_metadata.config_entries.fallback_template.options.album_fan` | Album Fan | Albumsolfjäder |
| `provider.playlist_metadata.config_entries.fallback_template.options.album_grid` | Album Rutnät | Albumrutnät |
| `provider.playlist_metadata.config_entries.fallback_template.options.album_grid_tilted` | Album Rutnät snett | Lutat albumrutnät |
| `provider.playlist_metadata.config_entries.fallback_template.options.artist_banner` | Artist Banner | Artistbanderoll |
| `provider.playlist_metadata.config_entries.fallback_template.options.artist_grid` | Artist Rutnät | Artistrutnät |
| `provider.playlist_metadata.config_entries.fallback_template.options.artist_mosaic` | Artist Mosaik | Artistmosaik |
| `provider.playlist_metadata.config_entries.fallback_template.options.artist_radio` | Artist Radio | Artistradio |
| `core.webserver.config_entries.verify_ssl.label` | Verifiera SSL certifikat | Verifiera SSL-certifikatet |

Playlist Metadata Provider dokumenterar de sju omslagslayouterna som album-/artistbaserade mallar. `fallback_template` väljer samma mallar som `template`, så etiketterna synkades med motsvarande befintliga svenska mallnamn. [Källbeskrivning och layoutkontext](https://www.music-assistant.io/metadata-providers/playlist-metadata/).

## Verktygskontroller

- `l10n-lint` kördes mot de fyra fullständiga livekatalogerna med MA:s kanoniska TM-underlag och FOSS-terminologikontroll: frontend 3 436 poster, 0 fel/12 varningar; mobile 774, 0/10; server 3 438, 0/45; desktop 180, 0/0.
- Separat lint av de tio ändrade värdena: 10 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: rent för samtliga kataloger och för ändringsmängden. `svlang svengelska`: inga flaggor i de tio ändrade texterna. `svlang natural`: 10/10 för var och en.
- `svlang consistency`: de ändrade posterna är konsekventa. Fulljämförelsen visar två kvarvarande appkontextskillnader för “End of chapter” och “Playback finished”; de ändrades inte.
- `hunspell-sv`: inga träffar i de tio ändrade värdena. Fullkatalogskörningen gav 2 038 kandidatord för manuell kontextbedömning; listan innehåller produktnamn och tekniska former.
- `swedish-tm`: kontrollerade exakta källtextsmatchningar i MA-katalogen. MA:s kanoniska TMX innehöll ingen exakt träff för dessa källtexter; motsvarande syskonnycklar i livekatalogen gav direkta måltexter för de verifierade ändringarna.
- `swedish-foss-terminology`: kontrollerade termerna för kö, rutnät, mosaik och banderoll. `Rensa kön` stöds för “Clear queue”; rutnät, mosaik och banderoll följer termposterna. `Artist` behölls som etablerad musikterm och `Albumsolfjäder` beskriver layoutens roterade, staplade kort.

Lintvarningarna gäller bland annat skiljetecken och gränstecken, svensk decimal-/enhetsformatering, källsträngar som redan är namn eller värden, och kontextberoende formuleringar. De behandlades inte som automatiska fel.

## Underlag

API-status, före/efter/readback, TM-/terminologikontroll, fullständiga lintresultat, `svlang`-resultat och Hunspell-kandidater ligger i samma katalog. Katalogerna kontrollerades igen efter de tio sparningarna.
