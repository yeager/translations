# Home Assistant Core – flytta köobjekt

Tio nya Lokalise-nycklar för Music Assistant-åtgärden `move_queue_item` fick svensk text. Fyra mål kopierades från sina befintliga källreferenser. De övriga följde etablerade formuleringar i HA:s översättningsminne där sådana fanns.

Källan kontrollerades i Core-revision `1df285db9e72844c5aad46d6ff8fe47269116c15`, inklusive åtgärdens hantering i `media_player.py`. Aktuella engelska texter och ID:n kontrollerades före skrivning. Alla tio mål lästes tillbaka från Lokalise med exakt text och `is_unverified=false`.

`l10n-lint` gav 0 fel och 0 varningar. `svlang` gav 10/10 i naturlighet och inga anglicismer eller skrivregelfel. Hunspell flaggade endast produktnamnets del ”Music”. FOSS-termbanken och det kanoniska TMX-minnet kontrollerades i kontext. ”Förskjutning” avser här ett numeriskt steg i kön.

Detaljer finns i `review.json`, `reviewed.sv.po` och `live-readback.json`.
