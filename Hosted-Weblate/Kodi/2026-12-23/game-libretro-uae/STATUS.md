# Kodi Weblate: game.libretro.uae — svensk granskning

Datum: 2026-12-23
Komponent: [Kodi add-ons: game / game.libretro.uae](https://kodi.weblate.cloud/projects/kodi-add-ons-game/game-libretro-uae/)
Språk: svenska (`sv_se`)

## Status

Arbetet fortsätter. Den lokala fullständiga filen är granskad delvis och innehåller nu 322 översatta av 777 aktiva strängar. 455 aktiva strängar återstår; huvuddelen av de tomma posterna längre ned är numeriska inställningsvärden och tangent-/knappkoder som ska behålla exakta tekniska värden. Övriga textposter ska fortsätta översättas i senare batcher.

## Statistik och ändringar

- Före arbetet: 111/777 översatta (14,2 %), 0 fuzzy, 5 QA-fel.
- Efter batch 1: 281/777 (36,1 %). 170 poster lades till; 29 översättningar reviderades och 6 tidigare QA-fel rättades.
- Efter batch 2: 322/777 (41,4 %), 0 fuzzy, 0 QA-fel enligt aktuell statistik. Batch 2 innehöll 42 kontrollerade enheter; samtliga stämmer med servern efter uppladdning. 39 API-skrivningar gjordes i den avslutande körningen; en ytterligare post skrevs innan körningen stoppades av en QA-kontroll. Två poster hade redan måltext på servern.
- Befintliga lokala återanvändningsvarningar avfärdades endast efter manuell kontextkontroll. `Videostandard` är rätt för etiketten `Standard` i videoinställningarna trots att Weblate föreslog återanvändning av översättningen från `Video Standard`.
- `16-bit (RGB565)` och `24-bit (XRGB8888)` behåller identiska källvärden eftersom de anger tekniska pixelformat. De oförändrade översättningskontrollerna avfärdades efter kontroll i Weblate.

## Granskning

- Källkod: addon-inställningarna i `settings-source.xml`; lokal källa från commit `a4b41b1534bf3b2a2776022978deb7eae5a8b899` (2026-12-18), version `5.3.1.107`.
- Senaste release: GitHub saknar en publicerad release (`latest`-endpoint gav Not Found); källcommitten från 18 december visar att projektet är aktivt inom 24-månaderskravet.
- `msgfmt --check --check-format`: godkänd på batch 1, batch 2 och den granskade del-filen.
- `l10n-lint` utan `--gtk`: 0 fel och 0 varningar på batch 2; 0 TBX-terminologifel.
- `svlang skrivregler`: inga skrivregelfel i batch 2 eller del-filen.
- `hunspell-sv`: inga verkliga stavfel i batch 2; tekniska namn och svenska sammansättningar dokumenterade i `hunspell-exceptions.md`.
- Egen kontroll av platshållare, markup, radbrytningar och pluralformer: 322 översatta poster kontrollerade, 0 avvikelser.
- API: måltext och källkontext lästes tillbaka för varje post i batch 2; alla 42 matchade den granskade batchen och ingen hade kvarvarande QA-fel.

## Blockerare

Ingen blockerare för fortsatt arbete eller uppladdning. 455 aktiva strängar återstår. Komponentens fullständiga PO laddades ned en gång under dagens arbetsperiod; fortsättningen använder den lokala filen och API-läsningar per enhet.
