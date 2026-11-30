# Discourse release – batch 084 (2026-11-30)

30 nya texter om bloggarnas publicering, adresser, temaval och exempel. Färsk Crowdin API-kontroll hittade 4 redan översatta bland 34 synliga kandidater; de hoppades över. Inga exakta TM-träffar fanns för de 30 valda texterna.

## Inskick och kontroll

- 30 översättningsförslag skickade och exakt återlästa via API:t.
- Fil 2640 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- Crowdins QA flaggade `avpublicera` på två ställen. Ordet har behållits som korrekt svensk term för att göra en blogg opublicerad.
- Efter batchen: 13688/21503 fraser, 85241/145569 ord; 6339 godkända fraser; 714 QA-flaggor totalt (12988 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, svensk TMX och Crowdin QA. Platshållare, HTML, URL:er, bokstavliga adressformatstoken, radbrytningar, trippelbokstäver och förbjudet ordval kontrollerades. Samtliga lokala kontroller passerade.

## Granskade texter

- `273172` `Published` → Publicerad
- `273174` `Not published` → Inte publicerad
- `273176` `Publish blog` → Publicera bloggen
- `273178` `Unpublish blog` → Avpublicera bloggen
- `273180` `Publish “%{name}”? Its pages, feed, and sitemap become public.` → Publicera ”%{name}”? Bloggens sidor, flöde och webbplatskarta blir offentliga.
- `273182` `Unpublish “%{name}”? Readers lose access to its pages, but its articles are kept.` → Avpublicera ”%{name}”? Läsarna förlorar åtkomsten till bloggens sidor, men artiklarna finns kvar.
- `273184` `Delete blog` → Ta bort bloggen
- `273186` `Delete “%{name}”? Its discussion category is kept.` → Ta bort ”%{name}”? Diskussionskategorin finns kvar.
- `273188` `Blog deleted.` → Bloggen har tagits bort.
- `273192` `Address` → Webbadress
- `273198` `Needs attention` → Kräver åtgärd
- `273200` `Select theme` → Välj tema
- `273202` `Update to revision %{revision}` → Uppdatera till version %{revision}
- `273204` `Active on %{blogs}` → Används av %{blogs}
- `273206` `Article URLs` → Artikeladresser
- `273208` `Address format` → Adressformat
- `273210` `Applies to new articles. Until an article is first published, its address follows its title and the day it goes live. Published articles keep their addresses.` → Gäller nya artiklar. Fram till första publiceringen följer webbadressen artikelns rubrik och publiceringsdatum. Publicerade artiklar behåller sina webbadresser.
- `273212` `my-article` → min-artikel
- `273214` `Article name` → Artikelnamn
- `273216` `Month and name` → Månad och namn
- `273218` `Date and name` → Datum och namn
- `273222` `Custom format` → Anpassat format
- `273224` `Use {year}, {month}, {day}, {slug} and {id}, and include {slug} or {id} so every address is unique.` → Använd {year}, {month}, {day}, {slug} och {id}. Ta med {slug} eller {id} så att varje webbadress blir unik.
- `273226` `Start with / and include {slug} or {id}. Only {year}, {month}, {day}, {slug} and {id} can be used.` → Börja med / och ta med {slug} eller {id}. Du kan bara använda {year}, {month}, {day}, {slug} och {id}.
- `273228` `Choose the design readers see. Customize an included theme or edit your own; changes stay private until you activate them.` → Välj utseendet som läsarna ser. Anpassa ett medföljande tema eller redigera ett eget; ändringarna är privata tills du aktiverar dem.
- `273230` `The journal` → Bloggen
- `273232` `Stay curious.` → Var nyfiken.
- `273234` `Notes on making things, staying curious, and finding meaning in the everyday.` → Tankar om att skapa, vara nyfiken och hitta mening i vardagen.
- `273236` `Theme palette` → Temats färgpalett
- `273238` `Back to themes` → Tillbaka till teman

Källsnapshot, skanningsstatus, granskade PO/POT-filer, QA-resultat, API-kvitton, återläsningar och godkännandekontroll finns i underlagen `batch-084-*`.
