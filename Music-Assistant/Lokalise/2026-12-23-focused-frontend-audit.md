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
