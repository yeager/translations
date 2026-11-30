# Discourse release – batch 082 (2026-11-30)

30 nya bloggtema- och malltexter i Core `release`. Urvalet gjordes genom färsk API-kontroll av synliga källor; två redan översatta strängar hoppades över. Inga exakta TM-träffar fanns för de 30 nya källtexterna.

## Inskick och kontroll

- 30 översättningsförslag skickade via Crowdin API och exakt återlästa.
- Fil 2640 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- QA-förkontrollen flaggade bara `Liquid`, namnet på mallspråket. Samma fackterm gav en stavningsflagga efter uppladdningen; den är manuellt bedömd som korrekt och har behållits.
- Efter batchen: 13628/21503 fraser, 84850/145569 ord; 6339 godkända fraser; 710 QA-flaggor totalt (12932 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv och Crowdin QA. Platshållare, HTML, URL:er, radbrytningar, trippelbokstäver och förbjudet ordval kontrollerades. Alla passerade; Hunspell-flaggade bara egennamnet `Liquid`.

## Granskade texter

- `273028` `Open blog` → Öppna bloggen
- `273030` `Open without custom code` → Öppna utan anpassad kod
- `273032` `Blog name` → Bloggens namn
- `273034` `Tagline` → Underrubrik
- `273036` `Accent color` → Accentfärg
- `273038` `Paper color` → Bakgrundsfärg
- `273040` `Ink color` → Textfärg
- `273042` `About page` → Om-sida
- `273044` `Design` → Utseende
- `273046` `Theme editor sections` → Avsnitt i temaredigeraren
- `273048` `Built-in template. Customize it to make changes.` → Inbyggd mall. Anpassa den för att göra ändringar.
- `273050` `Custom template. Restore the default to discard your changes.` → Anpassad mall. Återställ standardmallen om du vill ångra dina ändringar.
- `273054` `Customize this template` → Anpassa den här mallen
- `273056` `Restore default` → Återställ standardmallen
- `273058` `Discard this template override and use the built-in template? Save the theme to keep this change.` → Vill du ta bort mallens anpassningar och använda den inbyggda mallen? Spara temat för att behålla ändringen.
- `273060` `Variables and examples` → Variabler och exempel
- `273062` `Find a variable` → Sök efter en variabel
- `273064` `No variables match that search.` → Inga variabler matchar sökningen.
- `273068` `Sample published article` → Exempel på publicerat blogginlägg
- `273070` `No published articles` → Inga publicerade blogginlägg
- `273072` `List` → Lista
- `273074` `Trusted HTML` → Betrodd HTML
- `273076` `Escaped value` → Värde med HTML-entiteter
- `273078` `The rendered page and discussion. Use once inside the layout’s main element.` → Den renderade sidan och diskussionen. Används en gång inuti layoutens huvudelement.
- `273080` `Examples use public content only. Insert appends the Liquid snippet to this template. Ordinary values are escaped; trusted HTML fragments render as markup.` → Exemplen innehåller bara offentligt innehåll. Knappen Infoga lägger till en kodsnutt i Liquid sist i den här mallen. Vanliga värden kodas för HTML; betrodda HTML-fragment renderas som HTML.
- `273082` `Reload authoring reference` → Hämta mallreferensen igen
- `273084` `Preview your unsaved changes without saving or activating them. Changing the page or sample article updates the preview.` → Förhandsgranska osparade ändringar utan att spara eller aktivera dem. När du ändrar sida eller exempelartikel uppdateras förhandsvisningen.
- `273086` `Article previews need a published article.` → Förhandsvisning av artiklar kräver ett publicerat blogginlägg.
- `273088` `Page previews need a published standalone page.` → Förhandsvisning av sidor kräver en publicerad fristående sida.
- `273090` `Page to preview` → Sida att förhandsvisa

Källsnapshot, skanningsstatus, granskade PO/POT, QA-resultat, API-kvitton, återläsningar och godkännandekontroll finns i filerna `batch-082-*`.
