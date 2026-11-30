# Discourse release – batch 085 (2026-11-30)

30 nya strängar om bloggteman, Git/ZIP-import och utkast. Färsk API-kontroll hoppade över åtta synliga kandidater som redan hade svenska förslag. Ingen exakt TM-träff fanns för de 30 nya källtexterna.

## Inskick och kontroll

- 30 nya översättningsförslag skickade via API och exakt återlästa.
- Fil 2640 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- Crowdin QA gav 10 stavningsflaggor för giltiga produkt-/filformatnamn, svenska sammansättningar och bevarade kodnycklar (`Git`, `ZIP-fil`, `Discourse`, `name`, `templates`, `liquid` m.fl.). De granskades manuellt och behölls där de är nödvändiga eller korrekta.
- Efter batchen: 13718/21503 fraser, 85439/145569 ord; 6339 godkända fraser; 724 QA-flaggor totalt (13008 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, svensk TMX och Crowdin QA. Alla källkodidentifierare, filnamn, mallvägar, platshållare, siffror, HTML, format och trippelbokstavskontroller jämfördes. Lokala kontroller passerade; ordflaggorna gäller främst produktnamn, filformat och kodidentifierare.

## Granskade texter

- `273240` `Edit this theme, save a draft, then preview or activate it.` → Redigera temat, spara ett utkast och förhandsvisa eller aktivera det.
- `273242` `Preview draft` → Förhandsvisa utkast
- `273244` `New theme` → Nytt tema
- `273246` `Git source` → Git-källa
- `273250` `Keep multiple designs and iterate without changing the live blog. Readers see the last activated snapshot, not your draft edits or Git updates.` → Ha flera utseenden och prova dig fram utan att ändra den publicerade bloggen. Läsarna ser den senast aktiverade versionen, inte dina utkast eller ändringar från Git.
- `273256` `Activate` → Aktivera
- `273260` `Theme actions` → Temaåtgärder
- `273262` `Local edits` → Lokala ändringar
- `273264` `Included with the blog` → Ingår i bloggen
- `273268` `%{name} (custom)` → %{name} (anpassat)
- `273270` `New blog theme` → Nytt bloggtema
- `273272` `Start from` → Utgå från
- `273274` `Included themes` → Teman som ingår
- `273276` `Saved drafts` → Sparade utkast
- `273278` `Start over from %{name}? Your changes on this page will be lost.` → Börja om utifrån %{name}? Dina ändringar på den här sidan går förlorade.
- `273282` `Import a theme from a Git repository or ZIP file. Imports create new drafts without changing the active theme.` → Importera ett tema från ett Git-arkiv eller en ZIP-fil. Importen skapar ett nytt utkast utan att ändra det aktiva temat.
- `273284` `Import from` → Importera från
- `273286` `ZIP file` → ZIP-fil
- `273288` `Theme file` → Fil med tema
- `273290` `Choose ZIP file` → Välj ZIP-fil
- `273292` `Choose an exported blog theme ZIP (up to 2 MB). Discourse forum theme exports are not supported.` → Välj en exporterad ZIP-fil med bloggtema (högst 2 MB). Exporter av forumteman för Discourse stöds inte.
- `273296` `Download the last saved version as a ZIP file. Save any changes before exporting.` → Hämta den senast sparade versionen som ZIP-fil. Spara ändringar innan du exporterar.
- `273298` `Git repository` → Git-arkiv
- `273300` `Import a public HTTPS repository containing blog-theme.json (version, name, accent_color, paper_color, ink_color), optional blog.css and blog.js, and, for version 2, optional templates/*.liquid overrides at its root. Files are plain, without a build step. Imports create drafts only.` → Importera ett offentligt HTTPS-arkiv som innehåller blog-theme.json (version, name, accent_color, paper_color, ink_color), valfri blog.css och blog.js samt, för version 2, valfria mallar i templates/*.liquid som ersätter standardmallarna i arkivets rot. Filerna används som de är, utan något byggsteg. Importen skapar bara utkast.
- `273302` `Public Git repository URL` → URL till offentligt Git-arkiv
- `273304` `Branch (leave blank for the default)` → Gren (lämna tomt för standardgrenen)
- `273306` `Active design: %{name} · revision %{revision}` → Aktivt utseende: %{name} · version %{revision}
- `273310` `Draft revision` → Utkastversion
- `273312` `Save draft` → Spara utkast
- `273314` `Theme draft saved. The live blog is unchanged.` → Temautkastet har sparats. Den publicerade bloggen är oförändrad.

Färsk källsnapshot, skanningsstatus, granskad PO/POT, QA-förkontroll, API-kvitton, återläsning, QA efter inskick och godkännandekontroller finns i `batch-085-*`.
