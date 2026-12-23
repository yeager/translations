# Nextcloud Activity – återkontroll av ändrade rader

Jämförelse mot senaste `activity-reviewed.json` (2026-12-14) med Transifex API:s aktuella sträng-ID, källtext, måltext och granskningsflagga. Inga nya sträng-ID:n hittades. Av 113 poster hade 13 mål ändrats efter föregående granskning. De sju ändrade pluralposterna kontrollerades igen och är godtagbara.

Tre av de ändrade posterna har `reviewed=true` och behöver bättre svenska:

| Källtext | Aktuell svensk text | Förslag |
|---|---|---|
| Settings have been updated. | Inställningarna har blivit uppdaterade. | Inställningarna har uppdaterats. |
| No activity yet | Inga aktiviteter ännu | Ingen aktivitet ännu |
| No more events to load | Inga fler aktiviteter. | Inga fler händelser att läsa in. |

De är låsta för den aktuella översättarrollen: tidigare API-skrivförsök på granskade Nextcloud-strängar gav 403. De skickades därför inte in på nytt. UI-kontexten i Nextclouds Activity-app bekräftar att “By others” avser aktiviteter utförda av andra användare; “Andras aktivitet” och “Min aktivitet” fungerar som filteretiketter.

Fulla ID- och måltextjämförelser finns i `revalidation-delta.json`.
