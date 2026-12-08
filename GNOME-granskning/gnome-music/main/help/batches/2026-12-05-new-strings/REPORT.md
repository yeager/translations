# GNOME Music Help main – nya källsträngar, 2026-12-05

- Katalog: https://l10n.gnome.org/vertimus/gnome-music/main/help/sv/
- Gren: `main`; källkod på GitLab, commit `e8590358c8b41e9c6fdaac52cec2045b2758d210`.
- Senaste POT: 76 poster; SHA-256 `3485be192c2a6d4bc44778d8a351ce3693c7cd713ca56fd6d76234b48ea029ce`.
- Senast granskade filen var från 2026-11-23 och innehöll 73 poster. Åtta källposter har tillkommit och fem har utgått. Endast de åtta nya posterna ändrades i denna batch.
- Aktuell DL-sida och nedladdad PO: 64 översatta, 8 fuzzy, 4 oöversatta av 76. Sista sammanslagna filen från aktivitetssidan: 68/6/2. Fyra äldre poster skiljer sig mellan den sammanslagna filen och aktuell PO; de lämnas orörda inom 31-dagarsintervallet.
- Efter batchen, baserat på aktuell nedladdad PO: 72 översatta, 2 fuzzy, 2 oöversatta. Både kvarvarande fuzzy och tomma poster är äldre än denna batch; katalogen är därför inte komplett och skickas inte in.
- Ändringar: två nya översättningar, sex korrigerade fuzzy-poster. `Last-Translator` är satt till `Daniel Nylander <gnome@danielnylander.se>`.

## Granskade strängar

| English source | Current Swedish | Proposed Swedish |
|---|---|---|
| `Click on <gui>Add to Playlist…</gui>.` | `Klicka på <gui>Spela</gui>.` | `Klicka på <gui>Lägg till i spellista…</gui>.` |
| `Click on the menu button next to the play button.` | `Klicka på kryssrutan i verktygsfältet.` | `Klicka på menyknappen bredvid knappen Spela.` |
| `Click on the menu button next to the song you want to add.` | `Klicka på kugghjulsknappen på högersidan.` | `Klicka på menyknappen bredvid låten som du vill lägga till.` |
| `Create a playlist using your favorite songs.` | `Skapa spellista genom att välja dina favoritlåtar.` | `Skapa en spellista med dina favoritlåtar.` |
| `Enter a name for your new playlist in the <gui>New Playlist…</gui> field and click <gui style="button">Add</gui>, or select an existing playlist from the list.` | *(tom)* | `Ange ett namn för den nya spellistan i fältet <gui>Ny spellista…</gui> och klicka på <gui style="button">Lägg till</gui>, eller välj en befintlig spellista i listan.` |
| `Smart playlists, such as <gui>Starred Songs</gui>, cannot be deleted.` | *(tom)* | `Smarta spellistor, som <gui>Stjärnmärkta låtar</gui>, går inte att ta bort.` |
| `To add a song to a playlist:` | `För att lägga till alla låtarna i ett album:` | `Så här lägger du till en låt i en spellista:` |
| `You can create a playlist from any song in your library.` | `Du kan också skapa en spellista från specifika låtar.` | `Du kan skapa en spellista från valfri låt i biblioteket.` |

## Terminologi och validering

- Exakta UI-termer verifierade mot aktuell svensk huvudkatalog: `Add to Playlist…` → `Lägg till i spellista…`, `New Playlist…` → `Ny spellista…`, `Add` → `Lägg till`, `Starred Songs` → `Stjärnmärkta låtar`, `Play` → `Spela`.
- `swedish-tm` gav inga exakta träffar för de åtta hela källsträngarna.
- `l10n-lint --language sv --reference latest.pot` utan `--gtk`: 4→2 fel och 9→3 varningar; jämförelsen gav 0 nya fynd. Återstående fynd hör till oförändrade äldre poster.
- Hunspell med svensk ordbok `sv_SE`: 0 okända ord efter att Mallard-taggarna tagits bort från kontrolltexten.
- PO-struktur: alla 76 meddelanden matchar POT; endast de åtta nya posterna ändrades. Platshållare, acceleratorer och radbrytningar bevarades; Mallard-taggarna `<gui>` och `<gui style="button">` är oförändrade.
- `msgfmt --check` körs först när hela katalogen är klar, enligt instruktionen.
- Ingen inskickning till Damned Lies: den aktuella katalogen har fortfarande 2 fuzzy och 2 oöversatta äldre poster, och de fyra äldre skillnaderna mot senaste sammanslagna filen behöver vänta tills 31-dagarsgränsen passerat.
