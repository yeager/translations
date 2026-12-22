# Immich svenska — QA och komplettering 2026-12-22

- Weblate-komponent: [Immich / immich / Svenska](https://hosted.weblate.org/projects/immich/immich/sv/)
- Appen: **2 459 av 2 459 strängar översatta (100 %)**; inga tomma eller fuzzy strängar.
- Immichs glossary: **12 av 12 termer översatta**.
- Hämtade och körde verktygskontroller på hela aktuella katalogen. Skickade och läste tillbaka fem ändringar via API: tre `EXIF`-versaliseringar, bindestreck i `OAuth-konto` och tydligare feltext för en redan importerad sökväg.
- Weblate visar tre kontrollträffar på EXIF. De är falsklarm från versal- och återanvändningskontroller; projektets egen ordlista anger `Exif → EXIF`.
- `l10n-lint`: 0 fel; 91 glossary-varningar granskades. De gäller identiska egennamn/akronymer och `Raw` i skiftlägeskänsliga exempel på sökvägar.
- `svlang`: inga skrivregelproblem. Flaggor för `tagga`, `{items}` och `?` i jokerteckenexemplet bedömdes som falsklarm. Skiljetecken kontrollerades också mot källsträngarna.
- `hunspell-sv`, `swedish-foss-terminology` och `swedish-tm` användes som kompletterande kontroller. Ordlistor och TM användes som förslag, inte som automatisk ersättning.
- Weblate har inte aktiverat ett granskningsflöde för komponenten; översättningarna sparades som översatta, inte markerade som godkända.
- Granskningsomfattning: fullständig aktuell katalog kontrollerad med verktygen och fem kontextbundna ändringar gjorda. Det här är inte ett påstående om separat manuell radgranskning av alla 2 459 poster.

