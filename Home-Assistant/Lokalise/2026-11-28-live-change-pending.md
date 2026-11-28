# Home Assistant Core – avstämning av liveändringar

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** liveposter matchar **2 797** en tidigare granskning utan efterföljande ändring och **512** har följdgranskats. **0 aktiva liveändringar eller källuppföljningar återstår.** En källfrånvarande Willow-dubblett har verifierats mot det delade OAuth2-flödet och tagits bort ur aktiv TMX.

## Slutavstämning

De sista 15 aktiva posterna matchade sparad QA/readback, aktuell Lokalise API och kanonisk TMX. Samtliga TMX-par fanns redan. Ingen ny skrivning behövdes. Se [rapporten](2026-11-28-reconciled-live-delta-final-15.md) och [API-manifestet](2026-11-28-reconciled-live-delta-final-15-api.json).

## Avslutad källuppföljning

| Key ID | Fullständig nyckel | Status |
|---:|---|---|
| 931975928 | `component::willow::config::abort::oauth_implementation_unavailable` | Willow saknar en egen abortpost; den gemensamma OAuth2-texten finns under `homeassistant/strings.json` och pekar på `common`. Core-koden och testet bekräftar att Home Assistant-domänen tillhandahåller den delade OAuth2-översättningen. Willow-dubbletten är borttagen ur aktiv TMX; dokumentation finns i `2026-11-28-willow-shared-oauth-resolution.md`. |
