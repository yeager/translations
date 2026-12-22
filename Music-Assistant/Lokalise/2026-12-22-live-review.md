# Music Assistant – Lokalise-granskning 2026-12-22

## Resultat

Tomma svenska mål i MA Frontend och MA Server granskades mot Lokalise och Music Assistant-källan. 7/7 Frontend-nycklar och 12/12 Server-nycklar skrevs till Lokalise och lästes tillbaka. Mobile och Desktop hade inga tomma mål.

- Före varje skrivning verifierades exakt key ID, key name, English-källtext, svensk translation ID och tomt mål.
- Alla 19 mål återlästes via Lokalise API efter skrivning. Platshållarna `{0}` är oförändrade.
- l10n-lint: 0 fel, 0 varningar. msgfmt --check --check-format: godkänd.
- svlang skrivregler: inga fynd; consistency: konsekvent. Svengelska flaggar ”taggad/taggade” och ”Community”. Tagg-termerna behålls eftersom MA-källan uttryckligen avser genre tags; Community Catalog är ett produktnamn.
- Hunspell-sv flaggar produkt- och tekniknamn samt MA-termerna genretagg och ljudövertagning; dessa bedömdes i kontext.
- Swedish TM användes för exakta matchningar; ingen av dessa nytillkomna MA-källor hade en exakt TM-match.

## Granskade och verifierade Lokalise-värden

| Projekt | Key | English source | Svenska | Readback |
|---|---|---|---|---|
| ma_frontend | `settings::dsp::applying` | Applying | Tillämpar | Tillämpar |
| ma_frontend | `player_channel_layout::stereo_with_subwoofer` | Stereo with subwoofer | Stereopar med subwoofer | Stereopar med subwoofer |
| ma_frontend | `settings::multi_channel::main_speaker` | Speaker | Högtalare | Högtalare |
| ma_frontend | `settings::full_restore_genres_as_is_description` | Deletes all genres and aliases and rebuilds the genres from the genre tags of your media items, without adding the default genres. Use with caution! | Tar bort alla genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt, utan att lägga till standardgenrer. Använd med försiktighet! | Tar bort alla genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt, utan att lägga till standardgenrer. Använd med försiktighet! |
| ma_frontend | `settings::genre_tags_as_is_notice` | Genres are kept exactly as tagged, so aliases, merging genres and restoring missing defaults are unavailable. | Genrerna behålls exakt som de är taggade. Därför går det inte att använda alias, slå ihop genrer eller återställa standardgenrer som saknas. | Genrerna behålls exakt som de är taggade. Därför går det inte att använda alias, slå ihop genrer eller återställa standardgenrer som saknas. |
| ma_frontend | `settings::confirm_full_restore_as_is` | This will DELETE ALL existing genres and aliases and rebuild the genres from the genre tags of your media items. | Detta TAR BORT ALLA befintliga genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt. | Detta TAR BORT ALLA befintliga genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt. |
| ma_frontend | `settings::full_restore_as_is_success` | Full restore complete. Genres were rebuilt from your genre tags. | Fullständig återställning klar. Genrerna har byggts upp från dina genretaggar. | Fullständig återställning klar. Genrerna har byggts upp från dina genretaggar. |
| ma_server | `provider.hue_entertainment.config_entries.z2m_url.label` | Extension address | Tilläggsadress | Tilläggsadress |
| ma_server | `core.music.config_entries.use_genre_tags_as_is.description` | When enabled, every genre tag becomes a genre exactly as it is tagged, instead of being folded into the curated genre catalog, and aliases, merging genres and restoring the default genres are unavailable. Changing this setting deletes all genres, including your own genres, aliases, manual genre assignments, exclusions, favorites, dislikes, custom images and descriptions, and rebuilds them from your tags in the background. | När inställningen är aktiverad blir varje genretagg en egen genre, exakt som den är taggad, i stället för att infogas i den kuraterade genrekatalogen. Då går det inte att använda alias, slå ihop genrer eller återställa standardgenrer. Om du ändrar inställningen tas alla genrer bort, även dina egna genrer, alias, manuella genreindelningar, undantag, favoriter, sådant du ogillar, anpassade bilder och beskrivningar. Därefter byggs genrerna upp på nytt från dina taggar i bakgrunden. | När inställningen är aktiverad blir varje genretagg en egen genre, exakt som den är taggad, i stället för att infogas i den kuraterade genrekatalogen. Då går det inte att använda alias, slå ihop genrer eller återställa standardgenrer. Om du ändrar inställningen tas alla genrer bort, även dina egna genrer, alias, manuella genreindelningar, undantag, favoriter, sådant du ogillar, anpassade bilder och beskrivningar. Därefter byggs genrerna upp på nytt från dina taggar i bakgrunden. |
| ma_server | `core.music.config_entries.use_genre_tags_as_is.label` | Keep genres exactly as tagged | Behåll genrerna exakt som de är taggade | Behåll genrerna exakt som de är taggade |
| ma_server | `core.music.errors.genre_tags_as_is_active` | This is not available while genres are kept exactly as tagged. | Det här är inte tillgängligt när genrerna behålls exakt som de är taggade. | Det här är inte tillgängligt när genrerna behålls exakt som de är taggade. |
| ma_server | `provider.alexa.setup_flow.abort.provider_retired` | The Alexa provider built into Music Assistant has been retired. Add the Alexa Devices provider from the Community Catalog instead. | Alexa-leverantören som ingår i Music Assistant har tagits bort. Lägg i stället till Alexa Devices-leverantören från Community Catalog. | Alexa-leverantören som ingår i Music Assistant har tagits bort. Lägg i stället till Alexa Devices-leverantören från Community Catalog. |
| ma_server | `provider.yandex_station.config_entries.intercept_mute_station.description` | Mute the Station while the intercept target plays the same track. Turn this off to keep the Station audible, for example when the Station and the target player are in different rooms. When off, the Station keeps its own volume and is not muted or restored during intercept. | Tysta Station medan målet för ljudövertagningen spelar samma spår. Stäng av detta om du vill att Station ska höras, till exempel när Station och målet är i olika rum. När alternativet är av behåller Station sin egen volym och varken tystas eller återställs under ljudövertagningen. | Tysta Station medan målet för ljudövertagningen spelar samma spår. Stäng av detta om du vill att Station ska höras, till exempel när Station och målet är i olika rum. När alternativet är av behåller Station sin egen volym och varken tystas eller återställs under ljudövertagningen. |
| ma_server | `provider.yandex_station.config_entries.intercept_mute_station.label` | Mute the Station during intercept | Tysta Station under ljudövertagning | Tysta Station under ljudövertagning |
| ma_server | `provider.spotify.media.recommendations.genres_and_moods.name` | Genres & Moods | Genrer och stämningar | Genrer och stämningar |
| ma_server | `provider.spotify.media.recommendations.new_releases.name` | New Releases | Nya utgåvor | Nya utgåvor |
| ma_server | `provider.sendspin.config_entries.speaker_channel.options.front_left\|\|front_right` | Left + right | Vänster + höger | Vänster + höger |
| ma_server | `provider.sendspin.errors.multi_channel_speaker_channels` | {0} can play one channel, or left and right together. | {0} kan spela upp en kanal eller vänster och höger tillsammans. | {0} kan spela upp en kanal eller vänster och höger tillsammans. |
| ma_server | `provider.sendspin.errors.multi_channel_speaker_one_channel` | {0} plays one channel only, so it can not play left and right together. | {0} spelar bara upp en kanal och kan därför inte spela upp vänster och höger tillsammans. | {0} spelar bara upp en kanal och kan därför inte spela upp vänster och höger tillsammans. |

## Källor och spårbarhet

- Lokalise livekontroll: 2026-12-22.
- Music Assistant Server arbetskälla: `2a1cd21adb375c980206e879523b2a8bcb23b9fd`.
- Music Assistant Frontend arbetskälla: `da6a06857f1bccf45a950d99ecd620ce39b9b614`.
- Ändringarna är Lokalise-målöversättningar. Denna fil är granskningskopia.
