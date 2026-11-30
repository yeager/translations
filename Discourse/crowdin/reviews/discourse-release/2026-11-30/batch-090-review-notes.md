# Discourse release – batch 090 (2026-11-30)

32 strängar om bloggredigeringens artikelinställningar och åtgärder granskades. Tre kandidater som redan hade svenska förslag hoppades över.

## Inskick och kontroll

- 32 nya förslag skickades via Crowdin-API och samtliga 32 återlästes.
- Fil 2640 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen gav inga flaggor.
- Efter batchen: 13 876/21 503 fraser och 86 355/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 163 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Alla kontroller passerade; platsvariabler, källformat, identifierare och trippelbokstäver kontrollerades.

## Translation Memory

`swedish-tm/sv-discourse.tmx` gav träffarna `Page` → `Sida`, `Published` → `Publicerad` och `Load more` → `Läs in fler`. De granskades i sina respektive sid-, status- och pagineringssammanhang.

## Granskade texter

- `273604` `Page` → `Sida`
- `273606` `Preview changes` → `Förhandsgranska ändringar`
- `273608` `View on blog` → `Visa på bloggen`
- `273610` `New draft` → `Nytt utkast`
- `273612` `Configure blog settings` → `Konfigurera blogginställningar`
- `273616` `All blogs` → `Alla bloggar`
- `273620` `Published` → `Publicerad`
- `273622` `Visit blog` → `Besök bloggen`
- `273624` `Public discussion` → `Offentlig diskussion`
- `273626` `Not on the blog` → `Inte på bloggen`
- `273628` `Pages` → `Sidor`
- `273632` `Load more` → `Läs in fler`
- `273634` `Remove this article from the blog? The topic and its replies will remain public in the community. Existing copies in feeds and search engines cannot be recalled.` → `Ta bort den här artikeln från bloggen? Ämnet och dess svar förblir offentliga i forumet. Kopior som redan finns i flöden och sökmotorer går inte att återkalla.`
- `273636` `Blog` → `Blogg`
- `273638` `Until it is first published, an article can move to another blog.` → `Fram till första publiceringen kan artikeln flyttas till en annan blogg.`
- `273640` `Article path` → `Artikelns sökväg`
- `273642` `Start with / and use lowercase letters, numbers, hyphens, and optional path segments. Until the article is first published, a path you haven't edited follows its title. Old paths redirect automatically after a change.` → `Börja med / och använd gemener, siffror, bindestreck och valfria delar av sökvägen. Före den första publiceringen skapas en oförändrad sökväg från artikelns rubrik. Äldre sökvägar omdirigeras automatiskt när den ändras.`
- `273644` `Start with / and use lowercase letters, numbers, hyphens, and optional path segments. Until the article is first published, a path you haven't edited follows its title and publication date. Old paths redirect automatically after a change.` → `Börja med / och använd gemener, siffror, bindestreck och valfria delar av sökvägen. Före den första publiceringen skapas en oförändrad sökväg från artikelns rubrik och publiceringsdatum. Äldre sökvägar omdirigeras automatiskt när den ändras.`
- `273646` `Excerpt` → `Ingress`
- `273648` `A short introduction for article cards and search previews. Leave blank to generate an excerpt from the article.` → `En kort introduktion som visas i artikelkort och sökresultat. Lämna tomt för att skapa en automatiskt från artikeln.`
- `273650` `Cover image` → `Omslagsbild`
- `273652` `Shown above the article and used for its card and link previews. Leave blank to use the first image in the article.` → `Visas ovanför artikeln och används i artikelkort och länkförhandsvisningar. Lämna tomt för att använda artikelns första bild.`
- `273654` `Cover image alt text` → `Alternativtext för omslagsbild`
- `273656` `Describes the cover image for people who can't see it.` → `Beskriver omslagsbilden för personer som inte kan se den.`
- `273658` `Standalone page` → `Fristående sida`
- `273660` `For pages like About, Contact or Privacy. Left out of the article lists and the feed, and shown without a byline, date, tags or discussion.` → `För sidor som Om, Kontakt eller Integritet. Tas inte med i artikellistor eller flödet och visas utan författarrad, datum, taggar eller diskussion.`
- `273662` `Co-authors` → `Medförfattare`
- `273664` `Credited beside the author in the byline, and listed on their own author pages.` → `Visas bredvid författaren i författarraden och på medförfattarnas egna författarsidor.`
- `273666` `Meta description` → `Metabeskrivning`
- `273668` `The summary search engines and link previews show. Leave blank to use the excerpt.` → `Sammanfattningen som sökmotorer och länkförhandsvisningar visar. Lämna tomt för att använda ingressen.`
- `273670` `Canonical URL` → `Kanonisk webbadress`
- `273672` `For an article first published elsewhere, the original's full URL, so search engines credit that page instead. Leave blank for this article's own URL.` → `Ange artikelns fullständiga webbadress om den först publicerades någon annanstans. Då hänvisar sökmotorer till originalet. Lämna tomt för att använda artikelns egen webbadress.`

Färsk källsnapshot, översättningsstatus, TM-träffar, granskad PO, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-090-*`.
