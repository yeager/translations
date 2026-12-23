# Ushahidi Mobile: granskning av svensk l10n

Datum: 2026-12-23  
Källa: aktuell Transifex API-snapshot.

## Omfattning och resultat

- Granskade 154 API-rader i två parallella resurser; de består av 77 unika källtext/översättningspar.
- Alla 154 måltexter är ifyllda.
- Jämförelse med backupen från 2026-12-15 visar inga nya eller ändrade strängar. Backupen dokumenterade tidigare att fullständig radgranskning inte var styrkt; därför granskades samtliga 77 unika par i den här omgången.
- Gjorde 9 korrigeringar för avvikande avslutande skiljetecken och versalisering av fristående etiketter. Varje korrigering skickades till båda resurserna (18 uppdateringar) och verifierades genom API-läsning.
- Transifex-kontot har översättarroll för projektet; API:t visar `reviewed=false` för raderna. Översättningar har sparats, men granskad-status kan inte intygas eller markeras med denna roll.
- 77 unika, aktuella översättningsenheter finns i den uppdaterade TMX-filen.

## Korrigeringar

- `app.login_details_desc`: `Fyll i dina inloggningsuppgifter för att få åtkomst till installationen, eller kontakta administratören.` → `Fyll i dina inloggningsuppgifter för att få åtkomst till installationen, eller kontakta administratören`
- `app.related_post_hint`: `Observera att inlägg som du vill koppla till det här inlägget måste vara publicerade. Inlägg som är ”Under granskning” visas inte i sökresultaten.` → `Observera att inläggen som du vill koppla till det här inlägget måste vara publicerade. Inlägg som är ”Under granskning” visas inte i sökresultaten`
- `app.privacy_policy`: `integritetspolicy` → `Integritetspolicy`
- `app.terms_and_conditions`: `användarvillkor` → `Användarvillkor`
- `app.locate_deployment`: `Hitta en installation: sök med ett nyckelord eller ange en webbadress.` → `Hitta en installation: sök med ett nyckelord eller ange en webbadress`
- `app.info.auth_not_online`: `Tyvärr, du saknar internetanslutning. Kontrollera internetanslutningen.` → `Tyvärr, du saknar internetanslutning. Kontrollera internetanslutningen`
- `app.info.posts_not_uploaded`: `<b>{{num_posts}} inlägg laddades inte upp!</b><br/>Inläggen kunde inte laddas upp på grund av en dålig internetanslutning eller för att du saknade internetanslutning. De laddas upp automatiskt så snart du åter har internetanslutning.` → `<b>{{num_posts}} inlägg laddades inte upp!</b><br/>Inläggen kunde inte laddas upp på grund av en dålig internetanslutning eller för att du saknade internetanslutning. De laddas upp automatiskt så snart du åter har internetanslutning`
- `app.info.posts_uploading`: `<b>Laddar upp {{num_posts}} inlägg</b><br/>Dina inlägg laddas upp.` → `<b>Laddar upp {{num_posts}} inlägg</b><br/>Dina inlägg laddas upp`
- `app.info.posts_uploaded`: `<b>{{num_posts}} inlägg har laddats upp!</b><br/>Uppladdningen lyckades. Du hittar inläggen under ”Mina inlägg”.` → `<b>{{num_posts}} inlägg har laddats upp!</b><br/>Uppladdningen lyckades. Du hittar inläggen under ”Mina inlägg”`

## QA

`msgfmt --check` och `l10n-lint` passerar utan problem. `svlang` hittar inga anglicismer och inga inkonsekventa återkommande översättningar. Stavningsverktygets få träffar är produktnamnet Ushahidi/Inc. och det engelska protokollnamnet Do Not Track. `svlang skrivregler --enable-interpunktion` rapporterar whitespace-falsklarm i PO/HTML; innehållsgranskningen visar att det gäller blanksteg runt taggar och i kodliknande markup, inte dubbla ordmellanrum i vanlig löptext.

Filerna innehåller API-snapshot, PO-export, TMX, korrigeringsläsningar och QA-resultat.
