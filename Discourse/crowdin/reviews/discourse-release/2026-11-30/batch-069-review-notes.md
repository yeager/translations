# Discourse Core `release` — batch 069

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Källtexter, kontexter och svenska översättningar hämtades om via API. Alla 30 strängar var fortfarande oöversatta. En sträng har två pluralformer, så batchen omfattar 31 former.

## Resultat

- 30 feltexter för inställningar, grupper, kategorier och användarprofiler översattes.
- Samtliga 31 former lästes tillbaka och verifierades separat, inklusive `one` och `other` för `group_user_limit`.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 206 → 13 236 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 78 943 → 79 145 av 145 569. QA: 607 → 612 misslyckade kontroller.

## Terminologi och validering

Aktuella Crowdin-termer bekräftade `Site settings` → `Webbplatsinställningar`, `change site setting` → `ändra webbplatsinställning`, `Review queue` → `Granskningskö` och `New personal message draft` → `Nytt utkast för personligt meddelande`. `swedish-tm` gav inga exakta källträffar.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` och egna kontroller för pluralformer, platshållare, API-literalvärden och upprepade bokstäver passerade. QA/Hunspell flaggade `granskningskön`, API-värdena `value`, `reset_to_default`, `set`, `view` och `top`, argumentnamnen `usernames`, `user_ids` och `user_emails`, samt fältnamnen i `%{settings}` och `%{count}`. De bevaras av tekniska skäl. Efterkontrollen gav också 31 meddelanden om identiska översättningar i andra strängar; de lämnades som förslag utan godkännande.

## Underlag

Källsnapshot, granskad PO/POT, diff, term- och TM-kontroller, QA-resultat, verktygsutdata, API-kvitton och progress finns i samma katalog. Progressen finns också i `original/batches/discourse-release-current-20261130/`.
