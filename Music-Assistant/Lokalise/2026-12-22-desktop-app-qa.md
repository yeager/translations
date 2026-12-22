# Music Assistant Desktop App: svensk QA

Datum: 2026-12-22  
Lokalise-projekt: MA Desktop App  
Källkod: music-assistant/desktop-app @ 2fa1957561e372023a8de0e60e79c60666a6156b

## Överensstämmelse

Jämförde Lokalise med källkodens `src-tauri/resources/translations/en.json` och `sv_SE.json`. Alla 169 engelska strängar har svensk översättning i Lokalise, och de svenska värdena stämmer med resursfilen före granskning.

## Ändringar i Lokalise

Direkt återläsning bekräftade samtliga elva uppdateringar:

- `desktop::updater::manual_update_message`: gjorde frågan om att öppna den senaste GitHub-versionen idiomatisk.
- `desktop::downloads::save_failed_title` och `desktop::updater::skip_save_failed_title`: tog bort slutpunkter som inte finns i källans rubriker.
- `desktop::settings::audio_device_unavailable`: förtydligade att uppspelningen använder systemets standardenhet.
- `desktop::settings::trace_logging_description`: ersatte den bokstavliga “Mycket bullrigt” med en beskrivning av loggmängden.
- `desktop::settings::tray_icon_theme` och `tray_icon_theme_changed`: gjorde benämningen konsekvent med `systemfältet`.
- `desktop::settings::show_now_playing_title` och `show_now_playing_title_description`: rättade `låttext` (lyrics) till `spårtitel`, som också stöds av FOSS-termbanken.
- `desktop::tray::preferences`: ändrade `Anpassningar` till `Inställningar`.
- `desktop::tray::relaunch`: ändrade den onaturliga `Återlansera` till `Starta om`; källkoden anropar appens omstart.

## QA

- `l10n-lint`: 169 poster, 0 fel och 0 varningar. Två informationsnotiser: produktnamnet `Music Assistant Companion` behålls på svenska och det svenska uttrycket `Det gick inte att ansluta till {0}` uttrycker att anslutningen misslyckades.
- `svlang skrivregler`: inga fel.
- `svlang svengelska`: inga träffar.
- Hunspell-sv: flaggade endast produktnamn, etablerade termer och sammansättningen `appmenyn`; inga belagda stavfel hittades.
- Swedish TM: två exakta träffar för de ändrade felrubrikerna har samma formulering med slutpunkt. Punkterna utelämnades här för att följa källans rubrikstil.
- Swedish FOSS Terminology: bekräftade bland annat `Preferences → Inställningar`, `Restart → Starta om`, `System Default → Systemstandard` och `Track Title → Spårtitel`.

Källkod: [desktop-app](https://github.com/music-assistant/desktop-app/tree/2fa1957561e372023a8de0e60e79c60666a6156b).
