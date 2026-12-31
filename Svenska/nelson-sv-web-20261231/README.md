# Nelson – lokalt svenskt arbetsutkast

Weblates engelska export innehåller 2 521 nycklar. Komponenten saknar svensk översättning. Källnycklarna har bevarats oförändrade i sv-refined.json.

Arbetet innehåller en lokal maskinöversättning samt riktade kontextkorrigeringar för bland annat felmeddelanden och menyer. Ledger.json anger metod per post. 1 323 poster är fortfarande maskinbaserade och ogranskade. Utkastet är därför inte färdigt för publicering. Inget skickades till Weblate.

Formatmarkörer och radbrytningar jämfördes separat utan avvikelser. Msgfmt passerade. L10n-lint rapporterade noll fel och 161 varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Kontrollerna styrker inte att översättningarna är semantiskt korrekta.

Translate.py använder den lokala Argos-modellen. Refine.py tillämpar de dokumenterade ordlistorna, mallarna och TM-träffarna. Fullständig kontextgranskning och därefter publicering återstår.

Den senaste genomgången omfattar fler tekniska felmeddelanden och typkrav. Mallöversättningar och TM-träffar behöver fortsatt kontextkontroll. Formatmarkörer kontrollerades utan avvikelser.

Diagnostikmallar för typfel, konvertering och funktionskrav har kompletterats. L10n-lint rapporterar 0 fel och 170 varningar.

Syntaxfel, funktionskrav och diagnostiska fragment har kompletterats med bevarade koduttryck.

Ytterligare 60 tekniska texter har fått kontextbaserade översättningar i technical.tsv. Engelska och franska texter i Nelsons källkod användes som referens vid kontrollen. Referensrevisionen är da19b41701754de354d3e426742be03724d775a6. Utkastet är ännu inte redo för publicering.

Ytterligare 72 tekniska texter har lagts till i terminologi- och kontextlistan.

Ytterligare 81 valideringsmeddelanden har översatts med stöd av källtexterna.

Ytterligare 69 felmeddelanden om otillåtna och ej stödda operationer har översatts.

Ytterligare 61 feltexter har översatts. Inbäddade radbrytningar i källtexterna hanteras även i terminologilistan.

Ytterligare 56 texter om ogiltiga argument, odefinierade funktioner och byggkonfiguration har översatts.

Ytterligare 64 texter om förväntade argument och värden har översatts.

Ytterligare 38 texter om fel och systemdiagnostik har översatts. Avgränsare i terminologilistan kodas så att även operatorer med lodstreck bevaras.

Ytterligare 61 korta etiketter, kommandon och veckodagar har översatts. Enstaka tvetydiga förkortningar lämnades för kontextgranskning.

Ytterligare 77 texter och diagnostiska fragment har kompletterats. Antalet ännu ogranskade poster är 966.

Ytterligare 84 gränssnitts- och diagnostiktexter har kompletterats. Antalet ännu ogranskade poster är 882.

Ytterligare 73 texter för filhantering, körning och diagnostik har kompletterats. Antalet ännu ogranskade poster är 809.

Ytterligare 86 texter om filer, körning och gränssnitt har kompletterats. Antalet ännu ogranskade poster är 723.

Ytterligare 90 poster har kompletterats, inklusive numeriska felkoder och filfilter. Antalet ännu ogranskade poster är 633.

Ytterligare 90 poster har kompletterats. Antalet ännu ogranskade poster är 633. Formatkontrollen skiljer nu procenttal från printf-format.

Ytterligare 175 poster har kompletterats. Antalet ännu ogranskade poster är 458.

Ytterligare 175 poster har kompletterats. Antalet ännu ogranskade poster är 457.

Ytterligare 86 poster har kompletterats. Antalet ännu ogranskade poster är 371.

Ytterligare 164 poster har kompletterats. Antalet ännu ogranskade poster är 293.

Ytterligare 287 poster har kompletterats. Sex korta eller tvetydiga fragment kräver fortfarande källkontext. Alla övriga metodkategorier behöver också slutgranskning före publicering.

Slutlig syntax- och grammatikkontroll rättade böjningen av förväntad och bevarade typfragment. Sex tvetydiga kortfragment är ännu inte kontextgranskade.

De fem korta veckodagsbeteckningarna identifierades med stöd av franska Weblate-översättningar. Alla poster har nu ett förslag. Semantisk slutgranskning återstår, särskilt för mallar och TM-träffar.

En ytterligare kontroll av negationer, tal, radbrytningar och kvarvarande engelska ord gjordes med semantic-audit.py. Talträffarna omfattar bland annat utskrivna svenska tal. Kandidatlistan är ett granskningsstöd.

Försök att skapa svenska via Weblate API nekades med HTTP 403 (Can not create translation). Se language-creation-result.json. Ingen översättningsfil skickades. Strukturerade formatmarkörer kontrollerades med check-structured-tokens.py. Kontrollen fann inga avvikelser i de mönster som omfattas.

Ytterligare 18 meddelanden om ogiltiga värden och typer har fått idiomatiska svenska formuleringar. reviewed-invalid.tsv innehåller de granskade uttrycken och refine.py tillämpar dem före den generiska mallen. Formatkontrollerna passerade utan avvikelser. L10n-lint rapporterade 0 fel och 154 varningar. Publicering återstår och språkaktiveringen nekades tidigare av Weblate.

Terminologigenomgången skiljer nu generella arrayer från matriser i 68 texter. reviewed-array.json redovisar före och efter. Distinktionen stöds av [MathWorks beskrivning av matriser och arrayer](https://www.mathworks.com/help/matlab/learn_matlab/matrices-and-arrays.html). Formatkontrollerna passerade efter ombyggnad. L10n-lint gav 0 fel och 154 varningar. Utkastet är fortfarande lokalt och kräver fortsatt kontextgranskning.

Tre ytterligare texter om tät och gles representation rättades. reviewed-density.json redovisar ändringarna. ”Full” i matrisernas lagringskontext återges med ”tät”, i enlighet med [MathWorks beskrivning av full](https://www.mathworks.com/help/matlab/ref/full.html). Formatkontrollerna passerade. L10n-lint gav 0 fel och 155 varningar.

Ytterligare 23 texter fick konsekventa termer för sträng- och teckenarrayer samt en förtydligad gränssnittsetikett. reviewed-text-arrays.json dokumenterar ändringarna. Formatkontrollerna passerade och l10n-lint gav 0 fel och 155 varningar.

Ytterligare 29 typkrav och felmeddelanden har fått idiomatisk meningsbyggnad. reviewed-prose.json redovisar före och efter. Alla formatkontroller passerade, med 0 fel och 155 varningar från l10n-lint.

Ytterligare elva texter har granskats med stöd av gränssnitts- och felmeddelandenas sammanhang. Bland annat rättades urklippsmenyn, böjning av argumentetiketter, MPI-termen kommunikator och namnet subsasgn. Se reviewed-ui-signals.json. Formatkontrollerna passerade. L10n-lint rapporterade 0 fel och 154 varningar. Utkastet är ännu lokalt eftersom svensk komponent inte kunde skapas via API:t.
