# Music Assistant Frontend – riktad svensk granskning

## Åtgärd för att flytta spellista

- Källan `Migrate playlist` finns som `migrate_playlist::action` och `migrate_playlist::title`. I aktuell frontend-källkod används åtgärdsnyckeln som etikett i spellistans snabbmeny (`src/layouts/default/ItemContextMenu.vue`); titelnyckeln visas som dialogrubrik (`src/layouts/default/MigratePlaylistDialog.vue`).
- Uppdaterade åtgärdsetiketten från `Flytta spellista` till `Flytta spellistan`, så menyalternativet får ett naturligt svenskt direkt objekt och stämmer med dialogrubriken.
- Lokalise-live-GET bekräftade nyckel, engelsk källtext och tidigare svenska före ändringen. Separat GET-readback bekräftade `Flytta spellistan` och `is_unverified=false` (translation ID `9659048912`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Villkorsfältet Last played i smartspellistor

- Källkoden använder `smart_playlist.field_last_played` som etikett för villkorsfält i `SmartPlaylistRuleRow.vue`. Frontendens sorteringsetikett med samma källtext (`sort.last_played`) är `Senast spelad`.
- Ändrade villkorsfältets `Senast spelade` till `Senast spelad` för korrekt och konsekvent form.
- Lokalise-live-GET kontrollerade källa och tidigare mål före PUT. Separat GET-readback bekräftade `Senast spelad` och `is_unverified=false` (translation ID `9020661968`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## DSP-etiketten Filter Type

- Granskade två nycklar som båda används som fältetikett för val av DSP-filtertyp: `settings.dsp.filter.type` i `EditPlayerDsp.vue` (dialogen Lägg till filter) och `settings.dsp.parametric_eq.filter_type` i `DSPParametricEQ.vue` (bandkontrollerna).
- Ändrade `Typ av filter` till `Filtertyp`, så båda motsvarande fältetiketter använder samma naturliga svenska term.
- Lokalise-live-GET kontrollerade källa och tidigare mål före PUT. Separata GET-readbacks bekräftade båda värdena `Filtertyp` och `is_unverified=false` (translation IDs `5005897766` och `5005897969`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Contextkontroll av Currently playing-varianterna

- Lint-rapporten visar två svenskor för `Currently playing`: `Spelas just nu` (`currently_playing`) och `Spelar just nu` (`currently_playing_players`). Sökning i aktuell frontend-källkod hittade inget direkt UI-anrop för dessa nycklar; träffen på `currently_playing` avsåg API-kommandot `players/currently_playing_track`.
- Eftersom användningskontexten för de två lokaliseringsnycklarna inte kunde beläggas i den aktuella källrevisionen lämnades båda oförändrade. De ska inte harmoniseras utan säker kontext.

## Only favorites i listfilter och smartspellister

- Källan har två UI-etiketter med samma innebörd: `listing_filters.favorites_only` används som ett filter som slår på/av listning av favoriter i `useListingFilters.ts`; `smart_playlist.favorites_only` är operatorvalet `is` i `SmartPlaylistRuleRow.vue`.
- Ändrade smartspellisteetiketten `Bara favoriter` till `Endast favoriter` för att matcha listfiltret och ge samma tydliga svenska term i båda vyerna.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `Endast favoriter` och `is_unverified=false` (translation ID `10311087131`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Needs attention-status för Home Assistant-anslutningen

- Källan `settings.home_assistant.state_needs_attention` används i `HomeAssistantSettings.vue` för anslutningsstatusen. Felstatusar (`auth required`, `error`, `incompatible`, `unavailable`) mappas till `needs_attention` i aktuell `helpers/home_assistant.ts`.
- Ändrade `Kräver uppmärksamhet` till `Kräver åtgärd`, samma statusetikett som redan används för leverantörer (`provider_requires_attention`) och onboarding (`onboarding.needs_attention`). Det beskriver tydligare att användaren behöver göra något åt anslutningen.
- Lokalise-live-GET verifierade källa och tidigare mål före PUT. Separat GET-readback bekräftade `Kräver åtgärd` och `is_unverified=false` (translation ID `10380049390`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.

## Open player settings – olika destinationskontexter

- Granskade lintens par `open_player_settings` (`Öppna spelarinställningarna`) och `providers::sendspin::calibration::pick::none::action` (`Öppna spelarinställningar`). Första nyckeln i `player_settings_actions.ts` öppnar inställningssidan för den valda spelaren (`/settings/editplayer/{playerId}`). Den andra används i kalibreringens tomläge när inga kompatibla spelare finns och länkar till den generella spelarsidan (`name: 'playersettings'`).
- Lät skillnaden mellan den bestämda formen för en specifik spelares inställningar och den generiska pluralformen för den allmänna sidan stå kvar. Ingen ändring behövs.

## Media type i genreinställningar

- Granskade lintens `Media type`-par. Nyckeln `tooltip::genre_content_type` används som etikett i `AddGenreDialog.vue`, `GenreManagement.vue`, `GenreTable.vue` och genre-detaljvyn för valet mellan musik, poddar och ljudböcker. En annan aktiv MA Frontend-nyckel för samma `Media type`-term använder `Medietyp`.
- Ändrade `Typ av media` till `Medietyp` för konsekvent svensk terminologi i genrevalet.
- Lokalise-live-GET verifierade nyckel, källa och tidigare mål före PUT. Separat GET-readback bekräftade `Medietyp` och `is_unverified=false` (translation ID `8930814980`).
- Isolerad `l10n-lint`: 0 problem. `svlang natural`: 10/10. `svlang skrivregler`: inga fel. Hunspell-SV flaggade inget.
