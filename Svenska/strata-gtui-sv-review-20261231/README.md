# Strata – svenska GTUI, första kontextgranskade delmängden

104 nya svenska texter för startvyn, modellhantering och statusmeddelanden har översatts mot den engelska källkatalogen. desktop.tsv innehåller de svenska texterna och deras nyckelnummer. build.py kontrollerar nycklar och formatparametrar och bygger gtui-reviewed.json och catalog.po. source-en.json är källkatalogen vid basrevisionen i refs.json.

Msgfmt och l10n-lint passerade, med 0 fel och 0 varningar från l10n-lint. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes. Hunspell-träffarna avser tekniska namn. Term- och minnesträffar är förslag och kontrollerades i sammanhanget.

Detta är en delmängd, ingen fullständig Strata-katalog. Ändringarna har inte skickats till PR:en. [PR 10838](https://github.com/Niko1221/Strata/pull/10838) var fortfarande i konflikt vid kontrollen. Den fullständiga sammanslagningen och granskningen återstår.
