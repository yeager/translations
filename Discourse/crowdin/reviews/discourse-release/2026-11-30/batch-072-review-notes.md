# Discourse Core `release` — batch 072

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Kandidater valdes från temainställningars valideringssträngar. Före arbetet hämtades 40 aktuella källtexter, kontexter och svenska måltexter på nytt via API; samtliga var oöversatta. Batchen omfattar 40 strängar och 53 former, varav 13 strängar har pluralformer. `swedish-tm` gav inga exakta källträffar och inga osäkra TM-förslag användes.

## Resultat

- 40 felmeddelanden om temainställningars standardvärden, JSON-objekt, listor, minimi-/maximivärden och datatyper översattes.
- Samtliga 53 former lästes tillbaka från Crowdin och verifierades separat, inklusive 26 pluralformer.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 306 → 13 346 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 79 978 → 80 381 av 145 569. QA: 636 → 641 misslyckade kontroller; 12 689 → 12 724 passerade.

## Terminologi och validering

`JSON Pointer` och dess sökvägsplatshållare bevarades. Temainställningens `type`, `list`, `groups`, `resolve_group_membership`, `translation_key`, `required: true` och andra kodvärden lämnades oförändrade. `topic` och `post` följer Core-termerna `ämne` och `inlägg`. Platshållare, inline-kod, apostrofer runt sökvägar och pluralindex kontrollerades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna format-/platshållar-/literal-/trippelbokstavskontroller kördes. Inga format-, glossary-, stavningsregel-, anglicism- eller egna kontrollfel. `l10n-lint` lämnar tre rimliga `same-plurals`-varningar för svenska oböjliga former (`tecken` och `taggnamn`) där Crowdin-källans engelska plural böjs. Hunspell och Crowdins QA markerar `taggnamn`; det är ett korrekt svenskt sammansatt ord. Efterkontrollen rapporterade 53 identiska översättningsförslag i andra strängar; de är inte godkännanden.

## Underlag

Källsnapshot, granskad PO/POT, svensk text, diff, TM-resultat, kontrollutdata, QA, API-kvitton och efterkontroller finns i katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-072.json`.
