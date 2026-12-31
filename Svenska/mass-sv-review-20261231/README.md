# MASS – svensk granskning av Nytt i MASS

Sju nya texter i version 1.2.0 granskades mot gränssnittet och förbättrades. Den svenska granskningslistan tömdes för dessa texter.

[PR 152](https://github.com/MrEcosse/MASS/pull/152) innehåller endast lang/sv.json. PR:n är öppen och sammanslagningsbar vid kontrollen.

Projektets språkgranskare godkände 394 av 394 fraser. Lint rapporterade noll fel och fyra varningar om skiljetecken. Msgfmt, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

Projektets What's new-test passerade i Chromium. Ett separat prov med svensk inställning och en simulerad Music Assistant verifierade dialogens sju texter och att den kunde stängas utan sidfel. Hela projektets testsvit kördes inte.

test-whatsnew-sv.py tar sökvägen till projektet och kräver Playwright, Chromium och aiohttp.
