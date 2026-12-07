# Hunspell-SV-undantag — OCRFeeder hjälp

Kontroll kördes med `hunspell -d sv_SE -l` mot samtliga svenska måltexter i den granskade filen. Ordlistan markerade 28 unika former i 46 förekomster. Alla flaggor kontrollerades i sitt sammanhang; inga vanliga svenska stavfel återstod.

| Form eller grupp | Antal | Skäl till undantag |
|---|---:|---|
| `-motor`, `-motorer`, `-motorerna`, `-motorn` | 18 | Avstavade delar av svenska sammansättningar med OCR-motor och produktnamn. |
| `-dokument`, `-export`, `-typer`, `-sida`, `-konverteringen`, `-projekt`, `-version` | 8 | Ordlistan markerar suffixdelar efter bindestreck; hela orden är begripliga tekniska sammansättningar. |
| `sidindelningen` | 1 | Korrekt svensk sammansättning för sidindelning; används om dokumentigenkänningens segmentering. |
| `Bildupprätare` | 1 | OCRFeeder-gränssnittets etablerade svenska verktygsnamn; samma form finns i aktuell `po/sv.po`. |
| `Erkännande-DelaLika` | 1 | Svensk återgivning av Creative Commons-licenstermen Attribution-ShareAlike. |
| `Joaquim`, `Rocha` | 2 | Upphovspersonens egennamn. |
| `PNG-bild` | 1 | Teknisk akronym med svensk efterled. |
| `Delete` | 1 | Tangentnamn i tangentsekvensen; tangentens funktion och position bevaras. |
| `cat`, `rm` | 2 | Shell-kommandon i ett exempels argumentsträng; de måste återges exakt. |
| `ocrf` | 1 | OCRFeeder-projektens filändelse. |
| `external`, `figures`, `md5`, `content-areas.png`, `areas-edition.png`, två MD5-summor | 10 | Oförändrade bildmetadatafält, filnamn och kontrollsummor; inte svensk löptext. |

De grupperade antalen motsvarar spellkontrollens flaggade förekomster (46).
