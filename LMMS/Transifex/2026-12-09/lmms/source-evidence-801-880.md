# Källkodskontext – LMMS-rad 801–880

- NES-kanalernas enveloplängd, loop, svepintervall, svephastighet och brusfrekvens kontrollerades i `plugins/Nes/Nes.cpp`. Enveloplängden är ett 0–15-reglage; svepomfånget är signerat och påverkar frekvensförskjutningen. Brusfrekvens kan kvantiseras till förinställda värden.
- OpulenZ är en tvåoperatörs OPL2-FM-synt. Parametrarna mappas till operatorernas attack, avklingning, hållnivå, utklingning, nivåskalning och envelophastighet. Därför används `Operatör` och svenska enveloptermer.
- Organic väljer bland frekvensmultiplar från en oktav under grundtonen till sextonde övertonen. `Frekvensförhållande` är därför mer korrekt än `Överton` som namn på hela reglaget.
- Källor: https://github.com/LMMS/lmms/blob/master/plugins/Nes/Nes.cpp, https://github.com/LMMS/lmms/blob/master/plugins/OpulenZ/OpulenZ.cpp, https://github.com/LMMS/lmms/blob/master/plugins/Organic/Organic.h och https://github.com/LMMS/lmms/blob/master/plugins/Organic/Organic.cpp.
