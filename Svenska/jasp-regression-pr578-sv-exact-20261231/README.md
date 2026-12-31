# JASP Regression PR 578 – svensk katalog för PR-revisionen

Källrevision c8222935821e01c83ac9ae1b673496eafbb0916d.
JASP:s egna extraktionsfunktioner från jasp-actions revision
7abda29a4c11af777d0ade91213ae2fc0680fd18 kördes med lokal R 4.6.1.
Projektets arbetsflöde anger R 4.5.1, vilket kan ge skillnader som ännu
inte verifierats i den låsta miljön.

Den extraherade katalogen har 428 poster, varav tre pluralpar. Jämfört med
basen tillkommer 29 nycklar och nio utgår. source-diff.json listar dem.
catalog.po är det svenska förslaget för just PR-revisionen. union.po är
det tidigare underlaget med även äldre nycklar.

verify.py kontrollerar täckning, pluralformer, printf-markörer och HTML-taggar.
msgfmt och svlang-konsistens passerade. Native R utförde 434 gettext-
uppslag inklusive pluralformer. L10n-lint rapporterade 0 fel och
42 varningar, främst skiljetecken. Svlang, hunspell-sv,
swedish-foss-terminology och 15 svenska översättningsminnen kördes.
Resultaten behöver bedömas i sitt sammanhang.

Ingen uppladdning har gjorts. PR:n är ett utkast och projektet genererar
katalogerna via sitt ordinarie Weblate-flöde efter att källändringarna
införlivats. Full JASP-körning har inte verifierats här.

För att upprepa extraktionen, använd den lokala R-miljön från
jasp-predictive-native-r-check-20261231, kör fetch-source.py och
bash extract.sh. Den producerade POT-filen finns i R-cachen.
build.py bygger den svenska katalogen från den sparade source.pot och
union.po. Kör sedan verify.py och lookup-test.py.
