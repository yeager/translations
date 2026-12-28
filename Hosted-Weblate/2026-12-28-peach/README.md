# peach – svenska, 2026-12-28

[Weblate](https://hosted.weblate.org/projects/peach/) · [Källkod](https://github.com/peach-mitao/peach)

11 svenska UI-kataloger saknades i Weblate. Den separata TBX-ordlistan var redan översatt och lämnades orörd. Engelska Weblate-värden användes som översättningsunderlag. Kinesiska originalet har inte genomgående jämförts. Navigeringen, CLI, rensning, följningar, introduktionsflödet, gränssnittsskalet och inställningarna har språkgranskats manuellt. Försök att lägga till svenska i navigation via API gav HTTP 400.

## Innehåll

- `drafts/` innehåller lokala maskinöversatta utkast med vissa manuella terminologikorrigeringar. De är inte färdiggranskade. PO-utkast är markerade fuzzy.
- `reviewed/` innehåller de manuellt genomgångna delarna. Domäntermer kan behöva ytterligare kontroll.
- `original/` innehåller engelska källtexter hämtade från Weblate.
- `terminology.tsv` innehåller projektets föreslagna termer.
- `qa/` innehåller kontroller, radvisa flaggor och resultat. Antal utkastposter är 13672. Samma text kan förekomma i flera sammanhang.

## Kontroller

Svlang, l10n-lint med projektordlista, hunspell med sv_SE, msgfmt för PO, svlang consistency för PO, platshållar- och märkningskontroller samt termmatchning mot Swedish FOSS Terminology användes. Termmatchning visar förslag, inte automatiskt godkända översättningar. Stavnings- och naturlighetskontroller ger även utslag för kod, namn och facktermer. Lintervarningar på fuzzy-utkast är förväntade. Rapporterna för skalet och navigeringen heter `shell-manual.*` respektive `navigation-manual.*`. Skalets två lintfel gäller avsiktliga blanksteg. Rapporterna för introduktionen heter `onboarding-manual.*`. Inställningarnas 1 688 poster har granskats mot den engelska källtexten och kontrollerats med samma verktyg. Rapporterna heter `settings-manual.*`. Rapporterna för följningar heter `follow-manual.*`. De separata rapporterna för CLI och rensning heter `cli-manual.*.gz` respektive `cleanup-manual.*.gz`. Rensningskatalogens linter markerar avsiktligt blankt mellanrum i `sentenceGap` som saknad översättning. Se `qa/summary.json` och respektive lint-rapport för kvarvarande problem. Detaljrapporter är gzip-komprimerade.

## Publicering

Detta är en arbetskopia. Ingen fullständig svensk katalog har skickats till Weblate eller verifierats i ett körande program. Kontrollera återstående rader och projektets språkprocess före publicering.
