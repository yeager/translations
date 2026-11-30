# Discourse release – batch 083 (2026-11-30)

30 nya strängar i bloggteman, bloggens inställningar och publicerade artiklar. Urvalet gjordes med färsk Crowdin API-kontroll. 10 redan översatta strängar hoppades över; inga exakta TM-träffar fanns för de 30 valda källtexterna.

## Inskick och kontroll

- 30 nya översättningsförslag skickade och exakt återlästa via API:t.
- Fil 2640 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- QA flaggar `document.createElement` (oförändrat JavaScript-kodexempel som källtexten uttryckligen kräver) och `proxy` (fackterm i serverkonfigurationsinstruktion). Båda har bedömts manuellt och behållits.
- Efter batchen: 13658/21503 fraser, 85073/145569 ord; 6339 godkända fraser; 712 QA-flaggor totalt (12960 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, svensk TMX och Crowdin QA. Platshållare, HTML, URL:er, kodexemplet, radbrytningar, trippelbokstäver och förbjudet ordval kontrollerades. Alla lokala kontroller passerade; Hunspell gav inga stavningsvarningar.

## Granskade texter

- `273096` `Article` → Artikel
- `273098` `Preview size` → Storlek på förhandsvisningen
- `273104` `Open preview in a new tab` → Öppna förhandsvisningen i en ny flik
- `273106` `Site layout` → Bloggens layout
- `273108` `Homepage and archive` → Startsida och arkiv
- `273110` `Article` → Artikel
- `273112` `Standalone page` → Fristående sida
- `273114` `About page` → Om-sida
- `273116` `Not found page` → Sida som saknas
- `273118` `Add only code you trust: it runs with the blog origin's privileges and is publicly downloadable. It never runs in authenticated previews in the community.` → Lägg bara till kod du litar på: den körs med samma behörighet som bloggdomänen och kan laddas ned av alla. Den körs aldrig i förhandsvisningar i gemenskapen när du är inloggad.
- `273120` `Custom CSS` → Anpassad CSS
- `273122` `Plain CSS, up to 65,536 bytes. Loads after the base stylesheet.` → Vanlig CSS, högst 65 536 byte. Läses in efter den grundläggande formatmallen.
- `273124` `Custom JavaScript` → Anpassad JavaScript
- `273126` `Plain JavaScript, up to 65,536 bytes. Script tags are not parsed — load another script by appending a script element (document.createElement("script")).` → Vanlig JavaScript, högst 65 536 byte. Taggar för skript tolkas inte – ladda ett annat skript genom att lägga till ett element för skript (document.createElement("script")).
- `273130` `Blog settings saved. Reload the blog to see your changes.` → Blogginställningarna har sparats. Läs in bloggen igen för att se ändringarna.
- `273134` `Back to blogs` → Tillbaka till bloggarna
- `273136` `Blogs` → Bloggar
- `273138` `Add blog` → Lägg till blogg
- `273140` `New blog` → Ny blogg
- `273142` `The blog starts unpublished, so you can set it up before readers see it.` → Bloggen skapas som opublicerad, så att du kan göra i ordning den innan läsarna ser den.
- `273144` `Create blog` → Skapa blogg
- `273148` `Used in its address on the community: /blog/<slug>.` → Används i bloggens adress på webbplatsen: /blog/<slug>.
- `273150` `This blog has published articles, so its slug is fixed to keep their addresses working.` → Bloggen har publicerade inlägg, så webbadressen är låst för att deras adresser ska fortsätta fungera.
- `273152` `Own domain` → Egen domän
- `273154` `Serve the blog from its own HTTPS address, without a path. Point that hostname at this site first, at your DNS, proxy, and certificate. Leave empty to serve it on the community.` → Visa bloggen via en egen HTTPS-adress utan sökväg. Se först till att DNS, eventuell proxy och certifikatet pekar värdnamnet till den här webbplatsen. Lämna tomt om bloggen ska visas under webbplatsens adress.
- `273156` `Discussion category` → Diskussionskategori
- `273158` `Each published article gets a discussion topic here.` → Varje publicerat blogginlägg får ett diskussionsämne här.
- `273160` `This blog has published articles, so its discussion category is fixed to keep them public.` → Bloggen har publicerade inlägg, så diskussionskategorin är låst för att de ska fortsätta vara offentliga.
- `273162` `Articles per page` → Blogginlägg per sida
- `273170` `Choose the design this blog's readers see. Add or edit themes on the <a href='%{themes_url}'>Themes tab</a>.` → Välj vilket utseende bloggens läsare ska se. Lägg till eller redigera teman på fliken <a href='%{themes_url}'>Teman</a>.

Samtliga färska källor, skanningsstatus, granskade PO/POT-filer, QA-resultat, API-kvitton, återläsningar och godkännandekontroll finns i `batch-083-*`-underlagen.
