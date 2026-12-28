# neoipc – svenska, 2026-12-28

[Weblate](https://hosted.weblate.org/projects/neoipc/) · [Källkod](https://github.com/NeoIPC/Surveillance-Toolkit)

Sex PO-komponenter saknade svenska. Den separata TBX-ordlistan saknade svenska men har inte översatts. Komponenterna anger att språk måste begäras från projektet. Appens UI har språkgranskats manuellt. Kliniska termer och protokoll kräver granskning av sakkunnig innan användning.

## Innehåll

- `drafts/` innehåller lokala maskinöversatta utkast med vissa manuella terminologikorrigeringar. De är inte färdiggranskade. PO-utkast är markerade fuzzy.
- `reviewed/` innehåller de manuellt genomgångna delarna. Domäntermer kan behöva ytterligare kontroll.
- `original/` innehåller engelska källtexter hämtade från Weblate.
- `terminology.tsv` innehåller projektets föreslagna termer.
- `qa/` innehåller kontroller, radvisa flaggor och resultat. Antal utkastposter är 8058. Samma text kan förekomma i flera sammanhang.

## Kontroller

Svlang, l10n-lint med projektordlista, hunspell med sv_SE, msgfmt för PO, svlang consistency för PO, platshållar- och märkningskontroller samt termmatchning mot Swedish FOSS Terminology användes. Termmatchning visar förslag, inte automatiskt godkända översättningar. Stavnings- och naturlighetskontroller ger även utslag för kod, namn och facktermer. Lintervarningar på fuzzy-utkast är förväntade. Se `qa/summary.json` och respektive lint-rapport för kvarvarande problem. Detaljrapporter är gzip-komprimerade.

## Publicering

Detta är en arbetskopia. Ingen fullständig svensk katalog har skickats till Weblate eller verifierats i ett körande program. Kontrollera återstående rader och projektets språkprocess före publicering.
