# Home Assistant Core – avstämning av liveändringar

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** liveposter matchar **2 797** en tidigare granskning utan efterföljande ändring och **512** har följdgranskats. **0 aktiva liveändringar återstår.** En separat källfrånvarande Willow-uppföljning väntar på upstream-åtgärd.

## Slutavstämning

De sista 15 aktiva posterna matchade sparad QA/readback, aktuell Lokalise API och kanonisk TMX. Samtliga TMX-par fanns redan. Ingen ny skrivning behövdes. Se [rapporten](2026-11-28-reconciled-live-delta-final-15.md) och [API-manifestet](2026-11-28-reconciled-live-delta-final-15-api.json).

## Kvarstående uppföljning

| Key ID | Fullständig nyckel | Status |
|---:|---|---|
| 931975928 | `component::willow::config::abort::oauth_implementation_unavailable` | Willow saknar en egen abortpost; den gemensamma OAuth2-texten finns under `homeassistant/strings.json` och pekar på `common`. Kontrollera runtime-fallback och om den överflödiga Lokalise-nyckeln ska arkiveras. Behåll utanför aktiv TMX. |
