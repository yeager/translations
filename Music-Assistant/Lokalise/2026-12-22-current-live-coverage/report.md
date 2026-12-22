# Music Assistant – aktuell live-status för svenska Lokalise

Kontroll utförd 2026-12-22 direkt mot Lokalise API för aktiva strängar i sv_SE.

| Projekt | Nycklar hämtade | Fuzzy/ogranskade flaggor | Tomma eller untranslated mål |
|---|---:|---:|---:|
| Frontend | 3436 | 0 | 0 |
| Mobile | 774 | 0 | 0 |
| Server | 3438 | 0 | 0 |
| Desktop | 182 | 0 | 0 |

API-inventeringen hämtade svensk projektlokal separat för varje projekt och kontrollerade `is_unverified`, `is_fuzzy` och `is_untranslated`. Inga aktiva poster har flaggor eller tomma mål.

## Källkod

- Server: `music-assistant/server` dev vid `ea1b05cf838475c46e88e3342902d1bd29ac2bd9`. Commiten sedan granskade `56ebb6c8d970810d0e2c15260f2a58929fce3d01` uppdaterar AirPlay CLI; den ändrar inte `music_assistant/strings.json` eller den genererade engelska översättningsfilen.
- Frontend: `music-assistant/frontend` main `1523fd9a57235dc83201520cf70d079005b4050b`, oförändrad från den redan granskade källan.
- Desktop: `music-assistant/desktop-app` main `2fa1957561e372023a8de0e60e79c60666a6156b`, oförändrad från den redan granskade källan.
- Mobile: 774 Lokalise-nycklar; inga flaggor eller tomma mål. Källprojektets iOS-/Android-releasekod ingick inte i denna källjämförelse.

Bilagan `live-status.json` innehåller full API-inventering och status per nyckel. Inga Lokalise-värden ändrades i denna kontroll eftersom inget fel eller tomt mål hittades.
