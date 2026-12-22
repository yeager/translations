# Music Assistant – Lokalise-granskning 2026-12-22

Granskning av tomma svenska mål i MA Frontend och MA Server. Ändringarna är skrivna direkt i Lokalise och alla värden har lästs tillbaka från API:t. Inga nycklar eller översättningar skapades i repot; detta är granskningskopian.

## Resultat

- MA Frontend: 7/7 verifierade mål ifyllda.
- MA Server: 12/12 verifierade mål ifyllda.
- MA Mobile och MA Desktop: inga tomma svenska mål i livekontrollen.
- Lokalise-identitet (nyckel-ID, engelsk källtext och svensk översättnings-ID) kontrollerades före varje skrivning.
- Samtliga 19 API-skrivningar verifierades med GET-readback.
- Platshållare: inga mismatchar; `{0}` bevaras i båda Sendspin-felen.
- `l10n-lint`: 0 fel, 0 varningar. `msgfmt --check --check-format`: godkänd.
- `svlang skrivregler`: inga fynd. `svlang consistency`: konsekvent.
- `svlang svengelska` flaggar ”taggad/taggade” och ”Community”. ”Tagg/tagga” är avsiktlig svensk MA-terminologi för genre tags; ”Community Catalog” är ett produktnamn och behålls.
- Hunspell flaggar produktnamn, MA-/API-termer och nybildningarna ”genretagg” och ”ljudövertagning”; inga vanliga svenska ord flaggades.

## Ändrade nycklar

### MA Frontend

| Nyckel | English | Svenska |
|---|---|---|
| `settings::dsp::applying` | Applying | Tillämpar |
| `player_channel_layout::stereo_with_subwoofer` | Stereo with subwoofer | Stereopar med subwoofer |
| `settings::multi_channel::main_speaker` | Speaker | Högtalare |
| `settings::full_restore_genres_as_is_description` | Deletes all genres and aliases and rebuilds the genres from the genre tags of your media items, without adding the default genres. Use with caution! | Tar bort alla genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt, utan att lägga till standardgenrer. Använd med försiktighet! |
| `settings::genre_tags_as_is_notice` | Genres are kept exactly as tagged, so aliases, merging genres and restoring missing defaults are unavailable. | Genrerna behålls exakt som de är taggade. Därför går det inte att använda alias, slå ihop genrer eller återställa standardgenrer som saknas. |
| `settings::confirm_full_restore_as_is` | This will DELETE ALL existing genres and aliases and rebuild the genres from the genre tags of your media items. | Detta TAR BORT ALLA befintliga genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt. |
| `settings::full_restore_as_is_success` | Full restore complete. Genres were rebuilt from your genre tags. | Fullständig återställning klar. Genrerna har byggts upp från dina genretaggar. |

### MA Server

| Nyckel | English | Svenska |
|---|---|---|
| `provider.hue_entertainment.config_entries.z2m_url.label` | Extension address | Tilläggsadress |
| `core.music.config_entries.use_genre_tags_as_is.description` | Genre tags are used exactly as tagged; enabling this deletes all genre data and rebuilds it in the background. | När inställningen är aktiverad blir varje genretagg en egen genre, exakt som den är taggad, i stället för att infogas i den kuraterade genrekatalogen. Då går det inte att använda alias, slå ihop genrer eller återställa standardgenrer. Om du ändrar inställningen tas alla genrer bort, även dina egna genrer, alias, manuella genreindelningar, undantag, favoriter, sådant du ogillar, anpassade bilder och beskrivningar. Därefter byggs genrerna upp på nytt från dina taggar i bakgrunden. |
| `core.music.config_entries.use_genre_tags_as_is.label` | Keep genres exactly as tagged | Behåll genrerna exakt som de är taggade |
| `core.music.errors.genre_tags_as_is_active` | This is not available while genres are kept exactly as tagged. | Det här är inte tillgängligt när genrerna behålls exakt som de är taggade. |
| `provider.alexa.setup_flow.abort.provider_retired` | The built-in Alexa provider was retired; add Alexa Devices from Community Catalog. | Alexa-leverantören som ingår i Music Assistant har tagits bort. Lägg i stället till Alexa Devices-leverantören från Community Catalog. |
| `provider.yandex_station.config_entries.intercept_mute_station.description` | Mute Station while the intercept target plays the same track; explain off behavior and room example. | Tysta Station medan målet för ljudövertagningen spelar samma spår. Stäng av detta om du vill att Station ska höras, till exempel när Station och målet är i olika rum. När alternativet är av behåller Station sin egen volym och varken tystas eller återställs under ljudövertagningen. |
| `provider.yandex_station.config_entries.intercept_mute_station.label` | Mute the Station during intercept | Tysta Station under ljudövertagning |
| `provider.spotify.media.recommendations.genres_and_moods.name` | Genres & Moods | Genrer och stämningar |
| `provider.spotify.media.recommendations.new_releases.name` | New Releases | Nya utgåvor |
| `provider.sendspin.config_entries.speaker_channel.options.front_left||front_right` | Left + right | Vänster + höger |
| `provider.sendspin.errors.multi_channel_speaker_channels` | {0} can play one channel, or left and right together. | {0} kan spela upp en kanal eller vänster och höger tillsammans. |
| `provider.sendspin.errors.multi_channel_speaker_one_channel` | {0} plays one channel only, so it can not play left and right together. | {0} spelar bara upp en kanal och kan därför inte spela upp vänster och höger tillsammans. |

## Spårbarhet

- Lokalise API-kontroll: 2026-12-22.
- Music Assistant Server arbetskälla: commit `2a1cd21adb375c980206e879523b2a8bcb23b9fd`.
- Music Assistant Frontend arbetskälla: commit `da6a06857f1bccf45a950d99ecd620ce39b9b614`.
- Ändringar avser endast målsträngar som fanns i Lokalise. Granskningsfilen återger den svenska texten som skrevs och lästes tillbaka.
