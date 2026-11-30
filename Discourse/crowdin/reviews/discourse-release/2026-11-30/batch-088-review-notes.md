# Discourse release – batch 088 (2026-11-30)

32 strängar om artikeljämförelser, återkoppling och granskningslänkar granskades. Tre kandidater som redan hade svenska förslag hoppades över. Pluralsträngen har två former, totalt 33 målformer.

## Inskick och kontroll

- 32 nya förslag skickades via Crowdin-API och alla 33 målformer återlästes.
- Fil 2640 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen gav inga flaggor.
- Efter batchen: 13 812/21 503 fraser och 85 892/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 099 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Platshållare, pluralformer, trippelbokstäver och förbudet mot `plugin` kontrollerades. Lokala linter och svlang passerade; Hunspell markerade endast `count`, som är del av den tekniska platshållaren `%{count}`. `swedish-tm/sv-discourse.tmx` gav en exakt träff: `Create link` → `Skapa länk`. Den matchade förslaget och bekräftade termvalet.

## Granskade texter

- `273450` `Show diff` → `Visa skillnader`
- `273452` `Hide diff` → `Dölj skillnader`
- `273454` `The change is too large to show as a diff. Use Preview instead.` → `Ändringen är för stor för att visas. Förhandsgranska i stället.`
- `273456` `Article settings` → `Artikelinställningar`
- `273458` `Path, excerpt, cover, search, co-authors, date, featured, page` → `Sökväg, ingress, omslag, sök, medförfattare, datum, utvald, sida`
- `273460` `No private feedback yet` → `Ingen privat återkoppling ännu`
- `273462` `Show feedback` → `Visa återkoppling`
- `273464` `Hide feedback` → `Dölj återkoppling`
- `273466` pluralformer: `Visa %{count} tidigare återkoppling` / `Visa %{count} tidigare återkopplingar`
- `273468` `Hide earlier responses` → `Dölj tidigare återkopplingar`
- `273470` `No new feedback since the last publish.` → `Ingen ny återkoppling sedan den senaste publiceringen.`
- `273472` `Review links` → `Granskningslänkar`
- `273474` `Live on the blog` → `Publicerad på bloggen`
- `273476` `Not on the blog` → `Inte på bloggen`
- `273478` `This is the public discussion, replies here will appear on the blog.` → `Det här är den offentliga diskussionen. Svar här visas på bloggen.`
- `273480` `This topic is not on the blog.` → `Det här ämnet finns inte på bloggen.`
- `273482` `Edit privately to prepare changes in a private working copy without touching this topic.` → `Redigera privat för att förbereda ändringar i ett privat arbetsutkast utan att påverka det här ämnet.`
- `273484` `Edit privately` → `Redigera privat`
- `273486` `Anonymous reviewer` → `Anonym granskare`
- `273488` `Draft review` → `Granskning av utkast`
- `273490` `Expires %{date}` → `Upphör att gälla %{date}`
- `273492` `Share for review and feedback` → `Dela för granskning och återkoppling`
- `273494` `Discard unsaved publication settings and share the saved article?` → `Kasta osparade publiceringsinställningar och dela den sparade artikeln?`
- `273496` `Anyone with the link can read the draft and leave private feedback.` → `Alla med länken kan läsa utkastet och lämna privat återkoppling.`
- `273498` `Label` → `Etikett`
- `273500` `For example, editorial round` → `Till exempel: redaktionell omgång`
- `273502` `Create link` → `Skapa länk`
- `273504` `Untitled review link` → `Namnlös granskningslänk`
- `273508` `Review link copied` → `Granskningslänken har kopierats`
- `273510` `Copying was blocked by your browser. Copy this link instead: %{url}` → `Webbläsaren blockerade kopieringen. Kopiera den här länken i stället: %{url}`
- `273514` `Review links` → `Granskningslänkar`
- `273522` `Closed when published` → `Stängd vid publicering`

Källsnapshot, granskad PO, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-088-*`.
