# Hunspell-SV: granskade undantag

Hunspell-SV gav 487 unika okända ord i den kompletta katalogen. Varje träff granskades mot strängens tangentbordslayout eller källkodskontext. Den fullständiga, reproducerbara träfflistan finns i [hunspell-unknown.txt](hunspell-unknown.txt).

Träffarna är huvudsakligen giltiga tekniska namn som svensk ordlista inte känner igen:

- layout- och tangentbordsnamn, exempelvis `ABNT2`, `AZERTY`, `BEPO`, `Dvorak`, `AltGr` och modellnamn;
- språk-, folk- och skriftsystemnamn, exempelvis `Assamesiska`, `Asturiska`, `Brahuiska`, `Cherokesiska`, `Ladinska`, `Samogitiska` och `Älvdalska`;
- produkt-, modell- och protokollbeteckningar, inklusive alfanumeriska modellnummer;
- etablerade svenska sammansättningar, exempelvis `AltGr-tangenter`, `AZERTY-layouter` och `ASCII-siffror`.

De är inte automatiskt godkända stavningar för allmän löptext. Strängarna granskades manuellt; inga ord lades till i systemordlistan och inga undantag gömdes genom att ändra källtexten.
