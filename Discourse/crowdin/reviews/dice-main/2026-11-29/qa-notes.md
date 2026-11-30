# Dice – granskning 2026-11-29

- Alla 11 källfraser radgranskades; 11 nya översättningar skickades i 13 poster eftersom två källfraser har pluralformer.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` har inga fel; det ger en varning för `67,000,000` jämfört med svensk gruppering `67 000 000`, som har samma talvärde. `svlang skrivregler` och `svlang svengelska`: inga fynd.
- Hunspell flaggar enbart tekniska platshållare/syntax (`count`, `2d20`, `crits`). Crowdin QA 9/11 passerar; två återstående kontroller gäller det bevarade formatexemplet `2d20+3` och attributet `crits=4,5,6`.
- Alla 13 former återlästes exakt. Översättningsgrad 100 %, godkännandegrad 0 % oförändrad.
- `%{count}`, båda pluralformerna, parenteser, formatkod, `crits`-syntax och talvärdet 67 000 000 bevarades. Svensk siffergruppering använder fasta mellanslag.
