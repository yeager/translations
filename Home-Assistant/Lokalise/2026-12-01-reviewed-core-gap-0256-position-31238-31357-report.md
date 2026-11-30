# Home Assistant Core – granskning 0256-position-31238-31357

Datum 2026-12-01. Lokalise-råindex 31 238–31 357 (inte kvar-räkning).

## Omfattning och tidigare arbete

- Alla 120 poster jämfördes mot aktuell Core-källa, live-Lokalise och historik. Samtliga fanns i de tidigare radgranskningarna 25 november (batcherna 31 217–31 336 och 31 337–31 456); inga nycklar eller uppföljningar saknades.
- Engelska källor oförändrade. En svensk text skiljer sig från tidigare snapshot: `component::google_drive::config::abort::oauth_error` har sedan dess ändrats från **Ogiltiga tokendata mottogs.** till **Ogiltiga data för åtkomsttoken mottogs.** Det nya målet kontrollerades och godkändes; inga ytterligare ändringar behövdes.
- 42 aktiva direkta strängar, 71 referenser och 7 äldre källvägar utan aktuell Core-nod. Samtliga sju saknade poster är tidigare dokumenterade och utelämnade ur verifierad TM.
- Inga ändringar behövde skickas till Lokalise i denna batch. Alla 113 aktiva mål återlästes/verifierades genom API-bygget; 0 tomma översättningar, 0 pluralposter och 0 platshållarmismatchar.
- 71 referenskanter kontrollerades mot 23 ägare, utan mismatch.
- `svlang natural`: 10/10 på det ändrade målet. Hunspell expanded flaggade inga ord. Inga verktygsordlistor ändrades.
- TMX validerad som XML med unika translation-ID:n: 64256 poster, SHA-256 `e3f170f8180bc4b3d2e404f76b058d22b495ba58fa6e762d4d648f90f436396e`.

## Ändrat mål sedan tidigare snapshot

| Fullständig nyckel | Tidigare text | Aktuell, granskad text | Beslut |
|---|---|---|---|
| `component::google_drive::config::abort::oauth_error` | Ogiltiga tokendata mottogs. | Ogiltiga data för åtkomsttoken mottogs. | Den uppdaterade formuleringen är tydlig och korrekt; behålls. |

## Äldre nycklar utan aktiv källnod

- `component::google_drive::config::abort::oauth_error` — `Received invalid token data.` → `Ogiltiga data för åtkomsttoken mottogs.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::oauth_failed` — `Error while obtaining access token.` → `Fel vid hämtning av åtkomsttoken.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::oauth_timeout` — `Timeout while resolving the OAuth token.` → `Tidsgränsen överskreds när OAuth-token hämtades.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::oauth_unauthorized` — `OAuth authorization error while obtaining access token.` → `OAuth-auktoriseringsfel vid hämtning av åtkomsttoken.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::google_drive::config::abort::user_rejected_authorize` — `Account linking rejected: {error}` → `Kontolänkning avvisades: {error}`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::homewizard::entity::sensor::last_restart::name` — `Last restart` → `Senaste omstart`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.

## Radspårning

Fullständiga nycklar och samtliga livevärden finns i snapshot, precheck, review-JSON och TMX-manifest bredvid rapporten.
