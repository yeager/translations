# Hunspell-SV-undantag — GOffice, 2026-12-07

- TRUE: boolesk konstant i GOffice-egenskapernas beskrivningar; behålls exakt.
- URI: etablerad teknisk förkortning; behålls exakt.
- plugin.xml: tekniskt filnamn; filnamnet behålls, medan det omgivande ordet skrivs plugin.xml-fil.
- -1, ln och sign: numeriskt värde samt namn/operatorer i den logaritmiska formeln; formeln bevaras exakt.
- Sierra Leone, leone: landsnamn och officiellt valutabenämningsnamn. Upprepningen av Leone/leone är källans korrekta sammansättning, inte ett skrivfel.

Hunspell-SV kördes på granskad svensk löptext. De markerade tokens ovan är tekniska namn eller källstyrda benämningar, inte oåtgärdade stavfel.

- Inläsartypen: korrekt böjning av den tekniska sammansättningen inläsartyp.
- set_attributes, load_base: metodnamn i källkoden; Hunspell delar upp understrängarna attributes, load och base, som inte är svensk löptext.

- null-beroende: källkoden beskriver en dependency-post vars pekare är `NULL`; formuleringen återger den tekniska situationen.
- modulfilen/modulfil: giltiga svenska sammansättningar; Hunspell saknar dem i sitt ordförråd.
- GObject-inläsare: tekniskt produkt-/API-namn med svensk efterled.
- header, type: fältnamn/attributnamn i pluginformatet; tekniska identifierare.
- PLUGIN_ALWAYS_LOAD: makro i källkoden; Hunspell delar upp det i ord.
- exec-main-loop, xc, yc, xr: teknisk metod-/signalidentifierare och koordinatnamn; oförändrade i granskningen.
- Startpil, Slutpil, Ritytans: korrekta sammansättningar; Hunspell saknar dem i ordförrådet.
- GOComponent-objektet, GogGraph-objektet: klassnamn plus svensk efterled; klassnamnen är tekniska identifierare.
- x-koordinat, y-koordinat, x-position, y-position, x-radie, y-radie: svenska matematiska/tekniska sammansättningar i beskrivningar av GOffice-canvasobjekt.
- Startvinkel, Slutvinkel, cirkelsektor: GOffice-egenskapsetiketter och geometrisk term.

- GogRenderer-objektet, GOImage-objektet: klassnamn med svenska efterleder.
- Rityta, Ritytan: vanliga termer i GOffice-canvasgränssnittet; Hunspell saknar böjningarna.
- x0, y0, x1, y1: koordinatidentifierare i källkoden; oförändrade.
- vindningsregel: geometrisk term för fyllningsregeln i SVG/Cairo; motsvarar winding rule.
- Pixbuf, GdkPixbuf: tekniska API-/klassnamn.
- splinekurva: etablerad svensk sammansättning för kurva definierad av spline.
- Bézierkurva: etablerad svensk grafisk term; TM återanvänder GNOME-formen Bézierkurva.
- point: egenskapsnamn i GOffice-API:t; bevaras som identifierare.
- Polylinjens: korrekt genitivform som Hunspell saknar.
- GOStyle-objektet, PangoAttrList: klass-/API-namn med svensk efterled eller oförändrat tekniskt namn.
- Horisontell hörnradie, Vertikal hörnradie: svensk terminologi för GOffice-egenskaperna rx och ry.

- taltyp: korrekt svensk sammansättning för axelns numeriska typ; Hunspell saknar ordet.

- XL-format: etablerad teknisk beteckning för GOffice-format som bygger på Excels formatkoder; Hunspell saknar termen.

- ritytan: korrekt bestämd form av rityta i diagrammens axelbeskrivningar; Hunspell saknar termen.

- Pseudo-3D-axel: korrekt svensk sammansättning med GOffice-termen Pseudo-3D; Hunspell saknar formen.
- XY-bakplan, YZ-bakplan, ZX-bakplan: riktningarnas beteckningar XY/YZ/ZX är tekniska koordinatplan; bakplan är den svenska termen i denna diagramroll.
- rityta, ritytan, ritytans: korrekt term och böjningar för diagrammets plot area; Hunspell saknar ordformen.

- pseudo-3D-axeln: böjd form av den tekniska GOffice-termen pseudo-3D-axel; Hunspell saknar böjningen.
- renderaren: bestämd form av renderare, etablerad svensk teknisk term för GOffice-klassen Renderer.


## Batch 011 — 2026-12-08

- Radbryt: korrekt imperativ av radbryta, använd som kort gränssnittsetikett.
- markup: teknisk term i GOffice-egenskapen för Pango-formaterad text; används konsekvent i källan och befintlig GNOME-terminologi.
- left, right: bokstavliga värden för textjustering; tekniska strängvärden bevaras exakt.

## Batch 012 — 2026-12-08

- Pseudo-3D-axel, pseudo-3D-axeln: korrekt svensk teknisk sammansättning för GOffice-axeltypen; Hunspell saknar formerna.

## Batch 013 — 2026-12-08

- GogGraph-objekt, GogView-objekt: namn på GOffice-typer med svensk efterled; typenamnen bevaras oförändrade.
- none: oförändrat enumvärde för hur regressionslinjen avgränsas.

## Batch 014 — 2026-12-08

- spline: etablerad matematisk term för interpoleringskurvan i GOffice.
- ändderivator: korrekt sammansättning för derivatorna vid en kubisk splines ändpunkter.
- Graftitel: korrekt sammansättning av graf och titel.
- `.1f`: del av det oförändrade formatuttrycket `%.1f%%` i en etikettmall.

## Batch 015 — 2026-12-08

- GogObject-objekt, GogView-vyn: GOffice-typnamn med svensk böjning/efterled; typnamnen behålls.
- Guppi, Guppi-tema: namn på GOffice-temat och dess temaformat.
- IBM-864, IBM-864-I, ISO-8859-6, ISO-8859-6-E: oförändrade teckenkodningsidentifierare.
- NULL: C-konstant som uttryckligen förekommer i GOffice-källan.

## Batch 016 — 2026-12-08

- ARMSCII-8, Big5, Big5-HKSCS, EUC-TW, GB18030, GB2312, GBK, GEOSTD8, IBM-852, IBM-855, IBM-862, ISO-IR-111, KOI8-R, KOI8-U och Mac*-namnen: teckenkodnings- och plattformsspecifika identifierare, bevarade exakt.
- ISO-8859-2, ISO-8859-4, ISO-8859-5, ISO-8859-6-I, ISO-8859-7, ISO-8859-8-E, ISO-8859-13 och ISO-8859-14: standardiserade identifierare för teckenkodningar, bevarade exakt.
- Gurmukhi: etablerat namn på ett indiskt skriftsystem.

## Batch 017 — 2026-12-08

- `TIS-620`, `TCVN`, `ISO-8859-8`, `ISO-8859-8-I`, `MacHebrew`, `MacDevanagari`, `MacIcelandic`, `EUC-JP`, `ISO-2022-JP`, `Shift_JIS`, `EUC-KR`, `ISO-2022-KR`, `JOHAB`, `UHC`, `ISO-8859-10`, `MacRomanian`, `ISO-8859-16`, `ISO-8859-3`, `IBM-857`, `ISO-8859-9`, `MacTurkish`, `UTF-7`, `UTF-16BE`, `UTF-16LE`, `UTF-32BE`, `UTF-32LE`, `VISCII`, `VPS`, `IBM-850`, `ISO-8859-1`, `ISO-8859-15`, `MacRoman`: standardiserade teckenkodningsnamn i etiketter; kodnings-ID:n bevaras exakt. Hunspell delar dessutom `Shift_JIS` i tokenen `Shift` och `JIS`.

## Batch 018 — 2026-12-08

- `iconv-test`: tekniskt sammansatt namn i källtexten; `iconv` är verktygsnamn.
- `dovblå`, `dovlila`, `dovgrön`: färgsammansättningar för dämpade palettnyanser.
- `ljuscyan`: sammansatt färgnamn i paletten.
