# MA Frontend och Server – granskning av fuzzy-strängar

- Datum: 2026-12-22
- Locale: `sv_SE`
- Frontend-källa: `1523fd9a57235dc83201520cf70d079005b4050b`
- Server-källa: `56ebb6c8d970810d0e2c15260f2a58929fce3d01`
- Granskning: 24 fuzzy/overifierade mål kontrollerades mot aktuell engelsk källa och komponentkontext. 14 översättningar förbättrades; 10 befintliga översättningar verifierades utan textändring. Alla 24 lästes tillbaka från Lokalise och har `is_unverified=false`, `is_fuzzy=false`.

## Ändrade översättningar

| Projekt | Nyckel | Före | Efter |
|---|---|---|---|
| frontend | `player_channel_layout::stereo_with_subwoofer` | Stereopar med subwoofer | Stereo med subwoofer |
| frontend | `settings::full_restore_genres_as_is_description` | Tar bort alla genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt, utan att lägga till standardgenrer. Använd med försiktighet! | Tar bort alla genrer och alias och bygger upp genrerna utifrån genremärkningarna i dina medieobjekt, utan att lägga till standardgenrer. Använd med försiktighet! |
| frontend | `settings::genre_tags_as_is_notice` | Genrerna behålls exakt som de är taggade. Därför går det inte att använda alias, slå ihop genrer eller återställa standardgenrer som saknas. | Genrerna behålls exakt enligt märkningen. Därför kan du inte använda alias, slå ihop genrer eller återställa standardgenrer som saknas. |
| frontend | `settings::confirm_full_restore_as_is` | Detta TAR BORT ALLA befintliga genrer och alias och bygger upp genrerna från genretaggarna i dina medieobjekt. | Detta TAR BORT ALLA befintliga genrer och alias och bygger upp genrerna utifrån genremärkningarna i dina medieobjekt. |
| frontend | `settings::full_restore_as_is_success` | Fullständig återställning klar. Genrerna har byggts upp från dina genretaggar. | Fullständig återställning klar. Genrerna har byggts upp utifrån dina genremärkningar. |
| server | `common.config_entries.enable_icy_metadata.description` | Skicka låtinformation tillsammans med ljudet så att spelaren kan visa vad som spelas i en kontinuerlig ström. Alla spelare hanterar inte detta väl: om uppspelningen krånglar kan du byta till ”Grundläggande” eller stänga av funktionen. | Skicka spårinformation tillsammans med ljudet så att spelaren kan visa vad som spelas. Det gäller kontinuerliga strömmar, radiostationer och livespelning från källor som Spotify Connect och AirPlay-mottagare. Alla spelare visar inte informationen, och vissa hanterar den dåligt: om uppspelningen krånglar kan du välja ”Grundläggande” eller stänga av funktionen. |
| server | `common.config_entries.enable_icy_metadata.option_descriptions.disabled` | Skicka ingen spårinformation, så visar spelaren inte vad som spelas upp under en kontinuerlig ström. | Skicka ingen spårinformation. Då kanske spelaren inte visar vilket spår som spelas. |
| server | `provider.teddycloud.config_entries.url.description` | Bas-URL:en till din TeddyCloud-server, till exempel http://teddycloud.local, http://192.168.1.50 eller https://teddycloud.example.com | Bas-URL för din TeddyCloud-server, till exempel http://teddycloud.local, http://192.168.1.50 eller https://teddycloud.example.com |
| server | `provider.yandex_station.config_entries.intercept_enabled.description` | När den här Station-enheten börjar spela musik själv, till exempel när du ber Alice, stängs ljudet av på Station och samma låt spelas upp på spelaren du väljer nedan. Funktionen för uppfångning måste vara aktiverad i leverantörsinställningarna och Yandex Music måste vara konfigurerat. | När Station börjar spela musik själv, till exempel när du ber Alice att spela musik, spelas samma låtar även på spelaren du väljer nedan. Som standard stängs ljudet av på Station medan uppspelningen tas över. Funktionen för ljudövertagning måste vara aktiverad i leverantörsinställningarna och Yandex Music måste vara konfigurerat. |
| server | `provider.airplay.errors.connection_refused` | Enheten avvisade anslutningen. Kör installationsprogrammet för den här spelaren för att para ihop den igen. | Enheten avvisade anslutningen. Tillåt åtkomst till högtalaren för alla i samma nätverk i Apple Hem-appen, eller kör spelarens konfiguration igen för att para ihop den på nytt. |
| server | `provider.yandex_station.config_entries.intercept_mirror_volume.description` | Kopiera volymändringar på Station, via dess knappar, Yandex-appen eller ”Алиса, громче”, till mottagarspelaren. När alternativet är avstängt ställer du in mottagarspelarens volym i Music Assistant. Stationen är ljudlös medan uppspelningen fångas upp, och volymen återställs efteråt. | Kopiera volymändringar på Station (med knapparna, Yandex-appen eller röstkommandot ”Алиса, громче”) till mottagarspelaren. Om det här alternativet är avstängt ställer du in mottagarens volym i Music Assistant. Stationens volym återställs efteråt endast om ljudet stängdes av under ljudövertagningen. |
| server | `core.music.config_entries.use_genre_tags_as_is.description` | När inställningen är aktiverad blir varje genretagg en egen genre, exakt som den är taggad, i stället för att infogas i den kuraterade genrekatalogen. Då går det inte att använda alias, slå ihop genrer eller återställa standardgenrer. Om du ändrar inställningen tas alla genrer bort, även dina egna genrer, alias, manuella genreindelningar, undantag, favoriter, sådant du ogillar, anpassade bilder och beskrivningar. Därefter byggs genrerna upp på nytt från dina taggar i bakgrunden. | När inställningen är aktiverad skapar varje genremärkning en egen genre med samma namn, i stället för att införlivas i den kuraterade genrekatalogen. Då kan du inte använda alias, slå ihop genrer eller återställa standardgenrer. Om du ändrar inställningen tas alla genrer bort, även dina egna, liksom alias, manuella genreindelningar, undantag, favoriter, markeringar som ogillade, anpassade bilder och beskrivningar. Genrerna byggs sedan upp på nytt i bakgrunden utifrån dina genremärkningar. |
| server | `core.music.config_entries.use_genre_tags_as_is.label` | Behåll genrerna exakt som de är taggade | Behåll genrerna exakt enligt märkningen |
| server | `core.music.errors.genre_tags_as_is_active` | Det här är inte tillgängligt när genrerna behålls exakt som de är taggade. | Det här är inte tillgängligt när genrerna behålls exakt enligt märkningen. |

## Verktyg och QA

- `l10n-lint`: 0 fel, 0 varningar på de 24 granskade paren.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: en träff på `Community` i produktnamnet `Community Catalog`; namnet är avsiktligt bevarat enligt MA-källans UI-term.
- `hunspell-sv` (`sv_SE_expanded`): kontrollerat. Kvarvarande träffar är produkt-/egennamn (bland annat AirPlay, TeddyCloud, Music Assistant och Yandex), röstkommando på ryska och tekniskt motiverade sammansättningar.
- `swedish-tm`: MA:s verifierade TMX granskades för relevanta befintliga termer. `Spårinformation` stöds av TM/FOSS-termbanken för “Track Information”; befintlig MA-terminologi för spelare/volym beaktades.
- `swedish-foss-terminology`: termbanken kontrollerades för spårinformation, genre/taggning och ljud-/spelarrelaterad terminologi. Termbanken använder bland annat `Track Information` → `Spårinformation` och `Genre Tag` → `Genre`; kontexten avgjorde formuleringarna för MA:s genreinställning.
- Platshållare bevarade: `{0}` i båda Sendspin-felmeddelandena.

## Aktuell Lokalise-status

Liveinventering efter ändringarna: MA Frontend 3 436/3 436 mål översatta, 0 tomma, 0 fuzzy och 0 overifierade; MA Server 3 438/3 438, 0 tomma, 0 fuzzy och 0 overifierade. Mobile MA (774) och Desktop (180) har också 0 tomma, 0 fuzzy och 0 overifierade mål. Lokalise API-rollen kan inte sätta `is_reviewed=true`; alla granskade mål har däremot `is_unverified=false` efter readback.
