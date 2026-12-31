# Cryptomator Hub – svensk granskning av PR 530

[PR 530](https://github.com/cryptomator/hub/pull/530) uppdaterades med regressionstester för svensk språkinläsning och registrering. Commit c9ecc964eb647b64ab5fe69f576f3aff032436d2 bygger på 33d0c7622f87e916ac150e7b798ac55990b3eba6. PR-huvudet verifierades via GitHub efter push.

## Kontroller

- Svenska och engelska JSON-filer har samma 694 nycklar. Inga svenska värden är tomma. Kontroll av klammerplatshållare gav inga avvikelser.
- l10n-lint granskade 694 poster utan fel eller varningar. Åtta informationsmeddelanden om textgränser bedömdes manuellt.
- svlang kördes med check, skrivregler och svengelska. Hunspell med sv_SE användes för stavning. Egennamn, tekniska ord och sammansättningar behöver bedömas i sammanhang.
- Termbanken gav 261 träffar. 15 svenska översättningsminnen gav 224 matchade källposter med flera möjliga varianter. Förslagen har inte automatiskt skrivits in.
- msgfmt kontrollerade den härledda PO-filen. Endast saknade administrativa PO-huvudfält rapporterades.
- Frontendbygget passerade. Vitest passerade 269 tester, varav sex nya. ESLint rapporterade noll fel och 18 varningar. Byggloggen innehåller även Vite-varningar om koddelning och konfiguration.

## Omfattning

Språkfilerna och testet är kopior av PR-innehållet. Ingen svensk text ändrades i denna omgång. Testerna omfattar språkkartläggning, reservspråk och registrerade svenska resurser. Ett inloggat webbläsarflöde och backend testades inte. Testresultatet innebär inte att PR:n är godkänd eller sammanslagen.

Granskningen använder katalogens engelska värden som källtext och JSON-nyckeln som PO-kontext. De medföljande rapporterna är automatiska stöd för språkgranskning och kan innehålla falska träffar.
