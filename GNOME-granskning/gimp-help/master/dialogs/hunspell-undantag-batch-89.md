# Hunspell-undantag — batch 89

`hunspell-sv` flaggade korrekta facktermer och sammansättningsfragment. Formattokenen i den sista raden uteslöts ur ordkontrollen eftersom de är tekniska identifierare:

- rastergrafikformat: korrekt svensk sammansättning för raster graphic file format.
- körlängdskodning: fackterm för Run-Length Encoding.
- -format: rest i RGBE-format och QOI-format efter att formatnamnen filtrerats bort.
- -stil: rest i BMP-stil efter att BMP filtrerats bort.
- im1, im8, im24, sun, rs, sgi, hdr, aa, qoi och R, G, B: tekniska format-/kanalidentifierare som behölls oförändrade.
