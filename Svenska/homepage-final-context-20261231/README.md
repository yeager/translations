# Homepage – kompletterad svensk granskning

Källrevision 8e5e8de0a5ee5942abf9ef3125ad2a91d59d4a6f på dev verifierades mot GitHub. Granskningen av tidigare oförändrade etiketter och widgetarnas källkod gav sju ytterligare rättningar. Hela katalogen innehåller 967 nycklar. Ändringsloggen omfattar nu 817 ändrade värden jämfört med basfilen.

Belastning avser CPU-värdet i resursvyn. Pi-hole visar antalet blockerade förfrågningar respektive domäner i spärrlistan. Pangolin visar inkommande och utgående trafik. Glances visar skrivhastighet. Widgettyp saknas är en feltext med bevarad platshållare.

## Kontroller

- verify.py kontrollerade ändringsloggen, källtexter och platshållare för hela katalogen.
- full-qa.py och msgfmt passerade. L10n-lint rapporterade 0 fel och 0 varningar för 967 poster.
- svlang kördes med check, skrivregler och svengelska. Hunspell med sv_SE, svensk FOSS-termbank och 15 svenska översättningsminnen användes som stöd.
- i18next verifierade samtliga 967 resurser och den ändrade feltextens interpolering.
- Gitleaks gav 20 träffar på offentliga vädernycklar och inga oklassificerade träffar.

## Status

Utkastet är lokalt och arkiverat för vidare granskning. Projektets bidragsregler kräver personlig mänsklig slutgranskning och inlämning. Ingen PR eller Crowdin-uppladdning gjordes. Fullständig visuell kontroll av gränssnittet återstår. Automatiska språkverktyg ger förslag och bevisar inte att varje översättning är semantiskt riktig.
