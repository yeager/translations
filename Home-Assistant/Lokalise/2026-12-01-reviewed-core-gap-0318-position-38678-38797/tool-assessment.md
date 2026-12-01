# Verktygsunderlag – batch 0318

- **svlang skrivregler:** hela blockfilen gav inga skrivregelfel. **svlang check** flaggade långa meningar och tekniska/källnära token när radtexterna analyserades samlat; detta är enhetsgränser i UI-texter och tokens (`device_id`, `set_cover_position`, `opening`, `closing`, `closed`), inte bevis på översättningsfel.
- **hunspell-sv:** flaggade samma tekniska tillstånd och platshållare samt `boingljud` och `Timerklocka`. Källvärden och identifierare behölls avsiktligt; ljudnamnen är kompakta UI-etiketter. Ingen ordlisteändring gjordes på dessa signaler utan separat lexikal evidens.
- **swedish-foss-terminology:** ingen HA-specifik rekommendation hittades för denna historiska ljudlistegrupp. Bedömningen byggde på källkontext, aktuell Lokalise-ägare och källhistorik.
- **swedish-tm:** den kanoniska HA-TMX:en innehåller samtliga Lokalise-ID:n för blocket. De två felaktiga Shade/Shutter-målen synkades retroaktivt; övriga tidigare värden behölls efter radkontroll.
- **Platshållare/referenser:** inga platshållaravvikelser; samtliga 30 förekomster av aktuella eller historiska källreferenser jämfördes med live-ägare.

Verktygsutdata var granskningsunderlag. Ingen paketrelease skapades.
