# Discourse release – batch 089 (2026-11-30)

32 strängar om granskningslänkar, privat återkoppling och bloggverktyget granskades. Fyra kandidater som redan hade svenska förslag hoppades över.

## Inskick och kontroll

- 32 nya förslag skickades via Crowdin-API och alla 32 återlästes.
- Fil 2640 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen gav inga flaggor.
- Efter batchen: 13 844/21 503 fraser och 86 078/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 131 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Lint och svlang passerade; Hunspell markerade endast `count`, som ingår i `%{count}`. Platshållare, trippelbokstäver och förbudet mot `plugin` kontrollerades.

## Translation Memory

`swedish-tm/sv-discourse.tmx` gav den exakta träffen `Published` → `Publicerad` för sträng 273592. Förslaget ändrades till `Publiceringsdatum` eftersom Crowdin-kontexten anger att kolumnen visar ett datum, inte en status.

## Granskade texter

- `273526` `Expired %{date}` → `Upphörde att gälla %{date}`
- `273528` `Revoked %{date}` → `Återkallad %{date}`
- `273534` `Revoke this review link? It will immediately stop accepting new views and feedback. Existing feedback stays private and available here.` → `Återkalla den här granskningslänken? Den slutar genast fungera för nya besök och ny återkoppling. Befintlig återkoppling förblir privat och tillgänglig här.`
- `273536` `Read feedback (%{count})` → `Läs återkoppling (%{count})`
- `273538` `No review links yet.` → `Inga granskningslänkar ännu.`
- `273540` `Private to editors. Names and emails aren't verified.` → `Endast synligt för redigerare. Namn och e-postadresser är inte verifierade.`
- `273542` `No feedback yet` → `Ingen återkoppling ännu`
- `273544` `This review link has expired, was revoked, or is no longer available.` → `Granskningslänken har upphört att gälla, återkallats eller är inte längre tillgänglig.`
- `273546` `This draft has been published` → `Det här utkastet har publicerats`
- `273548` `The preview link was closed when the article went live.` → `Förhandsvisningslänken stängdes när artikeln publicerades.`
- `273550` `Read the article` → `Läs artikeln`
- `273552` `Draft version %{version} for review` → `Utkastversion %{version} för granskning`
- `273554` `Leave feedback` → `Lämna återkoppling`
- `273556` `Your feedback is private to the article editors. No account is required. Your name and email are optional; add an email if you would like the editor to contact you.` → `Din återkoppling är privat och endast synlig för artikelns redigerare. Du behöver inget konto. Namn och e-postadress är frivilliga. Lägg till en e-postadress om du vill att redigeraren ska kunna kontakta dig.`
- `273560` `Your name` → `Ditt namn`
- `273562` `Your email` → `Din e-postadress`
- `273564` `Send private feedback` → `Skicka privat återkoppling`
- `273566` `Thank you. Your feedback has been saved privately for the editors.` → `Tack. Din återkoppling har sparats privat för redigerarna.`
- `273568` `From the %{blog} blog` → `Från bloggen %{blog}`
- `273570` `Read the article` → `Läs artikeln`
- `273572` `Expand article here` → `Visa hela artikeln här`
- `273574` `Collapse article` → `Dölj artikeln`
- `273576` `Search by title or article path` → `Sök efter rubrik eller artikelns sökväg`
- `273578` `No matching articles` → `Inga matchande artiklar`
- `273580` `Try another search or status filter, or start a new draft.` → `Prova en annan sökning eller ett annat statusfilter, eller skapa ett nytt utkast.`
- `273582` `Blog editor` → `Bloggredigerare`
- `273584` `Drafts stay private until you publish them. Edit an article to publish, schedule, or correct it.` → `Utkast förblir privata tills du publicerar dem. Redigera en artikel om du vill publicera, schemalägga eller korrigera den.`
- `273586` `Blog` → `Blogg`
- `273592` `Published` → `Publiceringsdatum`
- `273598` `Edits pending` → `Väntande ändringar`
- `273600` `Edits need approval` → `Ändringar väntar på godkännande`
- `273602` `More actions` → `Fler åtgärder`

Färsk källa, befintliga översättningar, granskad PO, TM-träff, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-089-*`.
