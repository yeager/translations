# Discourse Core `release` — batch 073

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före arbetet hämtades aktuella källtexter, kontexter och svenska måltexter för 22 strängar på nytt via API. Två av dessa hade en tidigare maskinöversatt `other`-form; båda lästes i sammanhang och behölls efter manuell kontroll. De två saknade `one`-formerna översattes. Batchen omfattar 27 former; 25 nya förslag skickades in och två befintliga förslag behölls. `swedish-tm` gav inga exakta källträffar.

## Resultat

- 22 felmeddelanden om temainställningars sträng-, datum-, ikon-, grupp- och objektsvalidering samt översättningsmetadata granskades.
- Alla 27 former verifierades i Crowdin. De två exakta TM-formerna för minsta/högsta stränglängd behölls utan ändring; alla övriga former skickades som nya förslag.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 346 → 13 368 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 80 381 → 80 623 av 145 569. QA: 641 → 651 misslyckade kontroller; 12 724 → 12 734 passerade.

## Terminologi och validering

`JSON Pointer`, sökvägar och `%{...}`-platshållare bevarades. YAML-/kodvärdena `resolve_group_membership`, `type: list`, `list_type: group`, `type: groups`, `translation_key`, `string`, `required: true`, `translations` och `default_locale` lämnades oförändrade. Krav på gemena ASCII-bokstäver, siffror och understreck uttrycks med `a till z`. `array` uttrycks som `JSON-array`.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna format-/platshållar-/literal-/trippelbokstavskontroller kördes. Inga format-, glossary-, stavningsregel-, anglicism- eller egna kontrollfel. `l10n-lint` ger en rimlig `same-plurals`-varning för att `taggnamn` böjs likadant i singular och plural. Crowdin/Hunspell flaggar bland annat `taggnamn`, `ikonnamn`, `JSON-array` och bevarade YAML-nycklar/värden; undantagen är dokumenterade. QA hade 11 stavningsposter, varav 8 formposter för samma ord `taggnamn`, samt 27 dubblettförslag. Dubblettvarningarna är inte godkännanden.

## Underlag

Källsnapshot, granskad PO/POT, svensk text, diff, TM-resultat, verifiering av två befintliga förslag, verktygsutdata, QA, API-kvitton och efterkontroller finns i katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-073.json`.
