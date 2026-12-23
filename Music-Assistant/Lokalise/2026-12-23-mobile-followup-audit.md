# Music Assistant Mobile – uppföljande svensk Lokalise-granskning

## Lägg till i en spellista

- Granskade `action_add_to_playlist` (key ID `857351105`, translation ID `10318685260`) och `playlist_add_to_title` (key ID `857351148`, translation ID `10318685303`) mot aktuell MA Mobile-källkod, commit `999195c874b9f09c54eccb32f10d910702fe326d`.
- Båda engelska strängarna är `Add to playlist`. `ItemAction.kt` och `CollapsibleQueue.kt` använder åtgärdstexten; `AddToPlaylistDialog.kt` visar den andra strängen som rubrik över väljardialogen. Den svenska måltexten `Lägg till i spellista` saknade artikel och lät ofullständig. Uppdaterade båda till `Lägg till i en spellista`, vilket tydligt beskriver att användaren väljer en spellista.
- `swedish-tm` har äldre motsvarigheter med både `Lägg till i spellista` och `Lägg till i spellistan`; ingen är exakt facit för dialogkontexten. FOSS-termbanken stöder `spellista` som term.
- Lokalise precondition-GET kontrollerade båda key IDs, translation IDs, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback för båda; exakt nya mål bekräftades med `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. Full aktuell sv_SE `strings.xml`-lint: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Anslutningsstatus och beskrivning av egen drift

- Granskade `reconnect_dialog_message` (key ID `958011195`, translation ID `10318685682`) mot `ConnectionStatusOverlay.kt`. Rättade kommaskarven till `Anslutningen till servern har brutits. Försöker återansluta`.
- Granskade `settings_about_description` (key ID `857351227`, translation ID `10318685382`). Ersatte det vaga `drivs på egen server` med `som du kör på din egen server`, samma klara formulering som redan används i MA Mobiles nyare `settings_about_music_assistant_description`.
- Lokalise precondition-GET kontrollerade båda aktuella nycklarna, språk `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakta nya mål och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Spelliste- och köåtgärder

- Granskade `action_remove_from_playlist` (857351106 / translation 10318685261), `action_add_to_queue` (857351114 / 10318685269), `cd_add_playlist` (857351140 / 10318685295), `playlist_create_title` (857351150 / 10318685305), `playlist_add_button` (879241261 / 10318685520) och `queue_transfer` (857351215 / 10318685370) mot MA Mobile-källkod commit `999195c874b9f09c54eccb32f10d910702fe326d`.
- Rättade objektsformer till `Ta bort från spellistan`, `Lägg till i kön` och `Överför kön`. Koden visar att båda `Add playlist`-åtgärderna skapar en ny spellista; översatte dem konsekvent som `Skapa en spellista`. Dialogrubriken `Create new playlist` blev `Skapa en ny spellista`.
- Första fokuserade linten upptäckte att två identiska engelska källor `Add playlist` fick olika svenska mål. Korrigerade båda till samma text och körde linten igen; slutresultat 0 problem.
- Lokalise precondition-GET verifierade samtliga key/translation IDs, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback för alla sex. Även den efterföljande konsekvensrättningen verifierades med separat GET; alla slutmål exakta och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem efter konsekvensrättningen. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Köknappens tillgänglighetsbeskrivning

- Granskade `cd_toggle_queue` (key ID `857351126`, translation ID `10318685281`) mot `CollapsibleQueue.kt`. Ikonen expanderar eller fäller ihop kön; den växlar inte själva kön. Ersatte den missvisande `Växla kö` med `Visa eller dölj kön`.
- Lokalise precondition-GET bekräftade aktuell nyckel, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt ny text och `is_unverified=false`.
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Mediasessionens uppspelningsstatus

- Granskade `media_queue_now_playing` (key ID `877665095`, translation ID `10318685516`) och `media_toast_playing_players` (key ID `877665096`, translation ID `10318685517`) mot `MediaSessionStrings.kt`, `SharedMediaSessionManager.kt` och `MainMediaPlaybackService.kt`.
- Mediasessionskön använde den ofullständiga rubriken `Nu spelar`; den är nu `Spelas nu`. Toasten visas när minst en berättigad spelare fortfarande spelar efter att uppspelningsnotisen stängts; ändrade `Du har spelande spelare` till `Uppspelning pågår på en eller flera spelare`.
- Tog bort den nya toastens slutpunkt efter att `l10n-lint` visat att källan saknar avslutande skiljetecken.
- Lokalise precondition-GET kontrollerade båda aktuella key/translation IDs, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback för båda; exakt sluttext och `is_unverified=false` bekräftade.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Kövalen för att lägga till nästa objekt

- Granskade `action_insert_next` (key ID `857351098`, translation ID `10318685254`), `action_insert_next_and_play` (`857351097` / `10318685253`) och `action_replace_next` (`964992459` / `10318685729`) mot `ItemAction.title()` och mappningen till `QueueOption.NEXT`, `PLAY` och `REPLACE_NEXT`.
- Rättade den tvetydiga `Lägg till nästa`-familjen till `Lägg till härnäst`, `Lägg till härnäst och spela upp` och `Lägg till härnäst och ersätt resten`. Samma svenska konstruktion uttrycker nu att det valda medieobjektet placeras efter den aktuella uppspelningen.
- Lokalise precondition-GET verifierade samtliga key/translation IDs, `sv_SE`, tidigare mål och `is_unverified=false`. GET-readback efter PUT bekräftade exakt alla tre mål och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## iOS – tillstånd för lokalt nätverk

- Granskade `settings_local_network_onboarding_body_ios` (key ID `930148566`, translation ID `10318685620`) mot MA Mobile-källtext. Förenklade den omständliga konstruktionen `kommer iOS att be om tillstånd att få åtkomst` och det vaga `utan detta`.
- Måltexten är nu: `Första gången du ansluter till servern ber iOS om tillåtelse att komma åt det lokala nätverket. Tryck på ”Tillåt” – annars kan appen inte hitta eller ansluta till din server.`
- Lokalise precondition-GET kontrollerade aktuell källa, mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt ny text och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Import av spellista – matchning av låtar

- Granskade `playlist_import_matching` (key ID `978467579`, translation ID `10318685843`) mot `ImportPlaylistDialog.kt`, där rubriken står över matchningspolicyerna `EXACT`, `SAME_RECORDING` och `BEST_EFFORT`.
- Ersatte den svårtolkade sammansättningen `Låtmatchning` med `Matchning av låtar`, som tydligt beskriver att importerade låtar paras ihop med katalogposter.
- Lokalise precondition-GET kontrollerade aktuell nyckel, `sv_SE`, tidigare mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt ny text och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Volymknappar – valt ljudmål

- Granskade `settings_volume_keys_control_player_hint` (key ID `977698363`, translation ID `10318685832`) i MA Mobile-inställningarna. Den nuvarande formuleringen hade en felaktig kommaavgränsning efter den inledande bisatsen, skrev `istället` ihop och upprepade `volymen på`.
- Ändrade till `När appen är öppen och en annan spelare än den här enheten är vald ändrar volymknapparna den spelarens volym i stället för telefonens.` och bevarade källans slutpunkt.
- Lokalise precondition-GET verifierade aktuell källa, mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt sluttext och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar; Hunspell-SV: inga flaggade ord.

## Delning av enhetens ljud – introduktion

- Granskade `device_audio_intro_body` (key ID `984689727`, translation ID `10399983860`) mot `DeviceAudioShareDialog.kt`, `DeviceAudioShareLauncher.android.kt` och `DeviceAudioShareService.kt`. Android ber om mikrofonbehörighet och separat användarsamtycke via MediaProjection-systemdialogen; fångsten använder bara ljud. Därför var `behörighet till mikrofonen och skärminspelning` grammatiskt oklar och förklaringen av fördröjningen svår att tolka.
- Skrev om måltexten så behörighetsstegen framgår, bara ljudanvändningen uttrycks tydligt och fördröjningen kopplas till ljud/video: `Music Assistant skickar ljudet från andra appar på den här enheten till spelaren. Därefter ber Android om mikrofonbehörighet och tillstånd att starta skärminspelning. Appen använder bara ljudet. Uppspelningen på spelaren är fördröjd med cirka 2 sekunder, så ljudet synkroniseras inte med videon. Vissa appar blockerar ljudinsamlingen, vilket gör att det blir tyst.`
- Lokalise precondition-GET kontrollerade aktuell källa, mål och `is_unverified=false`. PUT följdes av GET-readback som bekräftade exakt nytt mål och `is_unverified=false`.
- Fokuserad `l10n-lint`: 0 problem. `svlang natural`: 10/10; skrivregler och svengelska: inga träffar. Hunspell-SV flaggade endast produktnamnet `Music`, som ska behållas.

## MA Mobile – statusmeddelanden och allmän lint, färsk Lokalise-inventering

- Hämtade alla 774 aktiva MA Mobile-nycklar direkt från Lokalise. Alla har svenska mål och `is_unverified=false`.
- Full `l10n-lint` före ändringar visade fem skiljeteckenavvikelser i korta status-/hjälptexter. Granskade dem mot MA Mobile-checkout `999195c874b9f09c54eccb32f10d910702fe326d` och källorna `MainNavRoot.kt`, `PlayersPager.kt`, `AnnouncementDialog.kt` och `SendspinSettingsScreen.kt`. Tog bort de extra slutpunkterna i `deep_link_no_player_selected`, `deep_link_player_not_found`, `device_audio_blocked_local_playing`, `announcement_custom_volume_unavailable` och `settings_server_volume_hint`, så måltexterna följer källornas skiljetecken.
- `svlang` markerade `identifiera titeln` i `toast_error_favorite_stream_track` som anglicismpåverkat och tungt här. Ändrade till `Servern kanske inte kan hitta titeln` och ersatte `till favoritlistan` med idiomatiskt `i favoritlistan`.
- Alla sex PUT-anrop hade precondition-GET med verifiering av key ID, translation ID, engelska källan, sv_SE-målet och `is_unverified=false`; separata GET-anrop bekräftade sedan varje ny svensk text och samma flagga.
- Fokuserad slutkontroll på de sex ändringarna: `l10n-lint` 0 fel/varningar; `svlang skrivregler` inga fynd; `svlang svengelska` inga fynd; `svlang check` inga problem; `svlang natural` 10/10. Hunspell-SV flaggade bara produktnamnet `Music`.
- Ny fullkontroll av samtliga 774 aktiva poster: `l10n-lint` 0 fel och 0 varningar; fyra informationsnotiser återstår (längdförhållande för `Mute` och `URL`, samt gränstecken för `filter_selected_count`). `svlang skrivregler` och `svlang svengelska` ger inga fynd; `svlang natural` ger 10/10. `svlang check` listar 32 sällsynta eller tekniska ord, däribland produktnamn och formatnamn.
- `filter_selected_count` ändrades inte: Lokalise-källan `[%1$i] selected` avviker från MA Mobile-källan `filter_selected_count` i checkouten (`%1$d selected`). Det kräver en källsynk; måltexten lämnades orörd för att bevara Lokalise-källans placeholder.

## MA Mobile – tryckåtgärder och anslutningsetiketter

- Granskade 12 poster mot MA Mobile-checkout `999195c874b9f09c54eccb32f10d910702fe326d`, särskilt `TapSettingsScreen.kt`, `ConnectScreen.kt` och `DiscoveredServersList.kt`.
- Ändrade inställningsrubriken `Tap & play` till `Tryckåtgärd`. Raderna för album, artist, genre, spellista, poddavsnitt, radiostation och låt använder nu den parallella formen `När du trycker på …`. Alternativen ändrades från `Öppna den` / `Spela den` till `Öppna` / `Spela upp`, eftersom raderna avser både en- och ett-ord och därför inte kan dela samma pronomen.
- Rättade `Home Assistant appar` till `Home Assistant-tillägg`; servern förklaras som ett Home Assistant-tillägg i upptäcktslistan. Swedish TM stöder termen `Home Assistant-tillägg` i samma produktkontext.
- Förtydligade hjälpen för reverse-proxy-sökvägen till `Om servern är tillgänglig via en underkatalog.`; fältet gäller serverns basväg när servern exponeras under en underliggande sökväg.
- Lokalise precondition-GET verifierade alla 12 nycklar, translation IDs, aktuella engelska källor, svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta nya texten och samma granskningsflagga.
- Fokuserad kontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang natural` 10/10 för varje sträng; Hunspell-SV inga flaggade ord. Full kontroll av 774 aktiva MA Mobile-strängar efter denna och föregående omgång: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.

## MA Mobile – favorit-, grupp- och sökåtgärder

- Granskade sex strängar mot `ItemAction.kt`, `GroupSettings.kt`, `ItemHeader.kt`, `ProviderIcon.kt` och felhanteringen för den lokala spelaren i samma MA Mobile-checkout.
- Ändrade åtgärdsverbet `Favorite` från substantivet `Favorit` till `Lägg till i favoriter`, i par med `Ta bort från favoriter`. Ändrade gruppknapparnas tillgänglighetsnamn till `Lägg till i gruppen` och `Ta bort från gruppen`, eftersom de gäller den aktuella gruppen.
- Ändrade `Find on your music services` till `Sök efter objektet på dina musiktjänster`; åtgärden finns i objektets detaljmeny och söker efter det öppnade objektet. Ändrade `Provider Icon` till `Musiktjänstikon` för appens musikleverantörsikon. Förtydligade `Local player is not enabled` till `Den lokala spelaren är inte aktiverad`.
- Lokalise precondition-GET verifierade de sex aktuella key IDs, translation IDs, källtexterna, svenska målen och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta nya måltexten och flaggan.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för alla sex; Hunspell-SV inga flaggade ord. Full kontroll av alla 774 aktiva MA Mobile-strängar efter uppdateringen: `l10n-lint` 0 fel/varningar och fyra informationsnotiser; svlang skrivregler/svengelska inga fynd.

## MA Mobile – spellisteimportens matchningsalternativ

- Granskade tre längre beskrivningar mot `ImportPlaylistDialog.kt` och dess tre policyval `EXACT`, `SAME_RECORDING` och `BEST_EFFORT`.
- Gjorde terminologin konsekvent: `Best effort`-beskrivningen använder nu `matchning` i stället för `träff`, och `Same recording`-beskrivningen använder samma verb `Godta` som best-effort-valet. Texterna beskriver fortsatt exakt utgåva, samma inspelning från annan utgåva och närmaste tillgängliga matchning som skilda strategier.
- Ändrade reservkällbeskrivningen till `De valda musikkällorna fungerar som reservkällor när låtens ursprungliga källa inte är tillgänglig.` Den aktiva formuleringen förklarar hur valda tjänster används när låtens ursprungskälla saknas.
- Lokalise precondition-GET verifierade alla tre källtexter, key IDs, translation IDs, nuvarande svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta texten och oförändrad granskningsflagga.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för alla tre; Hunspell-SV inga flaggade ord. Full kontroll av alla 774 aktiva MA Mobile-strängar: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.

## MA Mobile – låttexter, poddar och kapitel

- Granskade åtta texter mot `LyricsSheet.kt`, `PlayerItems.kt`, `ItemHeader.kt` och MA Mobiles episodformatkod.
- Standardiserade `Lyrics`-familjen från `sångtext` till `låttext`: `Låttexter`, `Stäng låttexten`, `Visa låttexten senare/tidigare` och `Inga låttexter`. Compose-koden skiljer uttryckligen en låttext från en poddtranskription; Swedish FOSS-termbanken har stödda MA-lämpliga poster som `Show Lyrics` → `Visa låttexter` och `Song Lyrics` → `Låttexter`.
- Förtydligade poddåtgärden `Play from here to latest` till `Spela härifrån till det senaste avsnittet`. Koden väljer en särskild `ClickContext.PODCAST`-etikett för uppspelning från den valda episoden fram till den senaste.
- Gjorde kapitelväxlarens tillgänglighetsnamn kortare: `Visa förlopp per kapitel` → `Visa kapitelförlopp`. `PlayerItems.kt` visar att växlaren skiftar tidslinjen mellan aktuellt kapitel och hela ljudboken.
- Lokalise precondition-GET verifierade alla åtta key IDs, translation IDs, aktuella källtexter, svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta nya texten och flaggan.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för alla åtta; Hunspell-SV inga flaggade ord. Full kontroll av alla 774 aktiva MA Mobile-strängar: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.

## MA Mobile – anslutningsstatus och adresshjälp

- Granskade tre anslutningssträngar mot `ConnectScreen.kt` och MA Mobiles aktuella anslutningsresurser.
- Ändrade `Connecting to [%1$s]:[%2$s]…` från nominalfrasen `Anslutning till …` till statusformen `Ansluter till …`, i linje med intilliggande anslutningsstatusar.
- Förtydligade porttipset till `Home Assistant använder port 8123. Music Assistant använder en egen port, som standard 8095.`
- Kortade det redundanta felmeddelandet om offline/nätverk till att enheten ska vara ansluten till samma nätverk som servern; behöll kravet att kontrollera adressen och försöka igen.
- Lokalise precondition-GET verifierade de tre nycklarna, translation IDs, aktuella källtexter, svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta nya texten och oförändrad granskningsflagga.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för alla tre. Full kontroll av samtliga 774 aktiva MA Mobile-strängar: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.

## MA Mobile – statusetiketter för autoplay, crossfade och timer

- Granskade statusetiketter mot `PlayerBadgesRow.kt` och `SleepTimerBadge.kt`. Autoplay- och crossfade-strängarna läses både upp som status för tillgänglighet och visas som toast efter knapptryckning; shuffle använder redan formatet `Slumpvis ordning: av/på`.
- Standardiserade autoplay- och crossfade-statusarna till `Automatisk uppspelning: av/på` respektive `Övertoning: av/på`. Rättade även avstängt läge för insomningstimern från `Insomningstimer av` till `Insomningstimer avstängd` och omgivningsljudets status till `Omgivningsljud: på`.
- Lokalise precondition-GET verifierade samtliga sex nycklar, translation IDs, aktuella engelska källor, svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET exakt sluttext och oförändrad granskningsflagga.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för alla sex; Hunspell-SV inga flaggade ord. Full kontroll av alla 774 aktiva MA Mobile-strängar: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.

## MA Mobile – skapa spellista och samarbetsredigering

- Granskade två etiketter mot `ItemListContent.kt`, `PlaylistAccess.kt` och `ItemMetadata.kt`.
- Ändrade knappen `Add new` i spellistbiblioteket till `Skapa en spellista`; knappens callback öppnar skapandedialogen och den står bredvid knappen `Importera`.
- Ändrade åtkomstmetadata `Collaborative` från `Samarbetsinriktad` till `Samarbetsredigering`. Källkoden visar att fältet betyder att delade användare också får redigera spellistan; Swedish TM och FOSS-termbanken stöder `Collaborative editing` → `Samarbetsredigering`.
- Lokalise precondition-GET verifierade båda aktuella nycklarna, translation IDs, källtexterna, svenska mål och `is_unverified=false`. Efter varje PUT bekräftade separat GET den exakta nya texten och oförändrad granskningsflagga.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; svlang skrivregler och svengelska inga fynd; `svlang check` inga problem; `svlang natural` 10/10 för båda; Hunspell-SV inga flaggade ord. Full kontroll av alla 774 aktiva MA Mobile-strängar: `l10n-lint` 0 fel/varningar (4 informationsnotiser), svlang skrivregler/svengelska inga fynd.


## MA Mobile – ångra ogilla-markering

- Granskade `action_dislike` och `action_remove_dislike` mot `ItemAction.kt` och `ItemActionResolver.kt`. `RemoveDislike` återställer objektets ogillandestatus; appens svenska knapptext `Ogilla` är ett verb.
- Förtydligade `Remove dislike` från `Ta bort ogilla-markering` till `Ta bort ogilla-markeringen`, så knappåtgärden får naturlig svensk nominalfras. `Ogilla` behölls.
- Lokalise precondition-GET verifierade aktuell svensk text, engelska källan, key ID `961336608`, translation ID `10318685691` och `is_unverified=false`. PUT följdes av separat GET-readback som bekräftade exakt `Ta bort ogilla-markeringen` och `is_unverified=false`.
- Fokuserad slutkontroll: `l10n-lint` 0 fel/varningar; `svlang skrivregler` inga fynd; `svlang svengelska` inga fynd; `svlang check` inga problem; `svlang natural` 10/10; Hunspell-SV flaggade inga ord. Lokal MA-TM innehåller `ogillade objekt` för statusbeskrivning men ingen exakt åtgärdsfras. Inget separat `swedish-tm` eller `swedish-foss-terminology` CLI finns i miljön.


## MA Mobile – biblioteksåtgärder i objektmenyn

- Hämtade tio åtgärder live från Lokalise och jämförde `ItemAction.kt`, `ItemActionResolver.kt`, `ActionsViewModel.kt` och `BrowsableItemWithMenu.kt`. Alla strängar var ifyllda, aktiva och verifierade (`is_unverified=false`).
- Kontexten bekräftar att `Lägg till i en spellista` öppnar dialogen för val av spellista, `Ta bort från spellistan` gäller den aktuella spellistan och spelad/ospelad gäller ljudböcker och poddavsnitt. Biblioteks- och favoritåtgärderna är också tydliga. Endast ogilla-frasen behövde rättas; de övriga nio texterna lämnades oförändrade.
- `l10n-lint` för alla tio: 0 fel/varningar. `svlang skrivregler`, `svengelska` och `check`: inga fynd. `svlang natural`: 10/10 för varje fras. Hunspell-SV: inga flaggade ord.
- Den nya ogilla-texten `Ta bort ogilla-markeringen` verifierades separat med Lokalise GET-readback; övriga nio livevärden stämdes av i samma uppdaterade readback.
