# Music Assistant — live QA-uppföljning

Kontrollerad 2026-12-23 01:14 UTC.

## Aktiv Lokalise-status

| Projekt | Nycklar | Aktiva svenska mål | Tomma | Fuzzy | Unverified |
|---|---:|---:|---:|---:|---:|
| Frontend | 3 436 | 3 436 | 0 | 0 | 0 |
| Mobile | 774 | 774 | 0 | 0 | 0 |
| Server | 3 438 | 3 438 | 0 | 0 | 0 |
| Desktop | 182 totalt | 180 | 0 | 0 | 0 |

Desktop har två arkiverade rader (`outdated_server_message` och `outdated_server_title`); de har både engelska och svenska texter och är inte aktiva luckor.

## Kvalitetskontroll

- De 68 aktuella frontend-/serversträngar som skiljer sig från svenska källkodssnapshotsen fick alla 10/10 i `svlang natural`.
- MA Mobile har 774 av 774 Lokalise-nycklar och 785 PO-poster inklusive pluralformer. Efter punktkorrigeringen i `settings_server_volume_hint` gav full katalog `l10n-lint` 0 fel/10 interpunktionsvarningar. `svlang` skrivregler och konsistens passerade.
- Den nya punkten i `settings_server_volume_hint` finns kvar i Lokalise med `is_fuzzy=false` och `is_unverified=false`.

Ingen ny översättning behövde ändras i denna statusuppföljning.
