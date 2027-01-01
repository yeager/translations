# Luft – svenska kompletteringar för Disks

Vid en kontroll av Babblebirds offentliga API saknades 13 svenska texter. Tolv hörde till Disks och en till App toolkit. Alla 13 översattes och sparades i Babblebirds officiella gränssnitt. Återläsningen visade att samtliga hade status translated, var aktuella och motsvarade de granskade Fluent-texterna. Se live-verified.json.

## Granskning

Källtexterna jämfördes med huvudgrenen vid den revision som anges i main-comparison.json. Svenska texter och pluralformer kontrollerades med Fluent-parsern. Vi körde även svlang, l10n-lint, hunspell-sv, swedish-tm, swedish-foss-terminology och msgfmt. L10n-lint gav 0 fel och 4 interpunktionsvarningar. Verktygsträffar i tekniska texter kräver manuell bedömning.

## Leveransstatus

Vid jämförelsen av Luft och Roof matchade 9 122 av Babblebirds 9 605 värden huvudgrenarna. Ytterligare 251 saknades i huvudgrenarnas svenska filer och 232 skilde sig från huvudgrenarna. Detta är jämförelser av textvärden och betyder inte att alla skillnader är fel. delivery-differences.tsv redovisar dem för fortsatt granskning. Inget separat PR skapades. En sparad översättning i Babblebird är inte en verifierad installerad leverans.

Fluent-filerna under additions/ är granskningskopior för de 13 texterna. build.py återskapar dem från input.json. delivery-report.py kräver den aktuella API-ögonblicksbilden och källfilerna från Luft-granskningen.
