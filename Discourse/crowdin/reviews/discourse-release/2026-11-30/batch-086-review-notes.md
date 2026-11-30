# Discourse release – batch 086 (2026-11-30)

30 nya strängar för temahantering och bloggpublicering granskades. Två av de 32 synliga kandidaterna hade redan svenska förslag och hoppades över. Batchen innehåller 31 målformer eftersom en sträng har pluralformerna `one` och `other`. Sökning i `swedish-tm/sv-discourse.tmx` gav inga exakta källträffar.

## Inskick och kontroll

- 30 nya översättningar skickades via Crowdin-API och samtliga 31 målformer återlästes.
- Fil 2640 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- QA flaggade `Git` i två strängar och `Avpublicerad` i en. De är korrekta i sammanhanget; flaggorna är granskade som falska positiva.
- Efter batchen: 13 748/21 503 fraser och 85 582/145 569 ord översatta; 6 339 fraser godkända. QA: 727 misslyckade (13 035 godkända).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, svensk TMX och Crowdin QA kördes. Platshållare, pluralformer, identifierare, siffror, markup och trippelbokstavskrav granskades. Inga lokala språk- eller formatfel kvarstod.

## Granskade texter

- `273316` `Save your changes before activating this draft.` → `Spara ändringarna innan du aktiverar utkastet.`
- `273318` `Activate saved draft` → `Aktivera sparat utkast`
- `273320` `Activate %{name}? This replaces the design readers see. Your other saved themes remain available.` → `Aktivera %{name}? Det ersätter utseendet som läsarna ser. Dina andra sparade teman finns kvar.`
- `273322` `Theme activated. Readers now see this design.` → `Temat har aktiverats. Läsarna ser nu det här utseendet.`
- `273324` `Pull latest from Git` → `Hämta den senaste versionen från Git`
- `273326` `Pull the latest commit? This replaces the saved draft, including local edits. The active design will not change.` → `Hämta den senaste incheckningen? Det ersätter det sparade utkastet, inklusive lokala ändringar. Det aktiva utseendet ändras inte.`
- `273328` `This draft has local edits since its last Git import.` → `Det här utkastet har ändrats lokalt sedan det senast hämtades från Git.`
- `273330` `Delete theme` → `Ta bort tema`
- `273332` `Delete %{name} and its saved draft? This cannot be undone.` → `Ta bort %{name} och dess sparade utkast? Det går inte att ångra.`
- `273334` `Blog` → `Blogg`
- `273336` `Blog publication` → `Publicering av blogginlägg`
- `273340` `Live` → `Publicerad`
- `273342` `Changes pending` → `Väntande ändringar`
- `273344` `Scheduled` → `Schemalagd`
- `273346` `Unpublished` → `Avpublicerad`
- `273348` `Not on the blog yet` → `Inte på bloggen ännu`
- `273350` `Live on the blog` → `Publicerad på bloggen`
- `273352` `Live article is out of date` → `Det publicerade inlägget är inaktuellt`
- `273354` `Publishes %{date}` → `Publiceras den %{date}`
- `273356` `Removed from the blog` → `Borttagen från bloggen`
- `273358` `Will publish to %{url}` → `Publiceras på %{url}`
- `273360` `Last updated %{age}` → `Senast ändrad %{age}`
- `273362` `Published on %{date}` → `Publicerad den %{date}`
- `273364` `View live ↗` → `Visa på bloggen ↗`
- `273366` pluralformer: `%{count} ändring sedan publiceringen` / `%{count} ändringar sedan publiceringen`
- `273368` `Approved by %{user}` → `Godkänd av %{user}`
- `273370` `Edits you make now are not included unless you reschedule` → `Ändringar du gör nu tas inte med om du inte schemalägger publiceringen på nytt`
- `273372` `Last published %{date}` → `Senast publicerad %{date}`
- `273374` `The public discussion stays open` → `Forumdiskussionen är fortfarande synlig för alla`
- `273378` `Preview scheduled version` → `Förhandsvisa den schemalagda versionen`

Färsk källsnapshot, befintliga översättningar, skanningsstatus, PO/POT, QA-förkontroll, API-kvitton, återläsning, QA efter inskick och godkännandekontroller finns i `batch-086-*`.
