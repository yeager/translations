# GOffice source context, 2026-12-07

- Branch: master
- Upstream source commit: 3d9fd73c7b56652d5604c322d701b1f5e7f56e70 (master verifierad igen 2026-12-08; oförändrad)
- goffice/canvas/goc-image.c, IMAGE_PROP_W and IMAGE_PROP_H: -1 selects the image's intrinsic dimensions; 0 makes the draw function return without drawing.
- goffice/canvas/goc-pixbuf.c, PIXBUF_PROP_W and PIXBUF_PROP_H: 0 width or height makes drawing return without drawing.
- plugins/reg_logfit/plugin.xml.in: “Log fit” names the logarithmic fitting curve; the formula in its longer label is unchanged.

## Canvas och fyllningsregel

GOffice-koden definierar gettext-etiketter separat från interna GObject-egenskapsnamn. De synliga etiketter som `xc`, `yc`, `xr`, `yr`, `ang1` och `ang2` lokaliserades; egenskapsnamnen i koden lämnades orörda. Bildens crop-värden används som andel av bildens bredd eller höjd, vilket bekräftas av `goc-image.c`. För GOC path/polygon anger källan winding respektive even/odd. W3C SVG 2 definierar detta som `fill-rule` och winding rule; svenska Adobe-material använder fyllningsregel och jämn–udda. Se [W3C SVG 2](https://www.w3.org/TR/SVG/latest/painting.html#WindingRule) och [Adobes svenska dokumentation](https://helpx.adobe.com/se/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-paths.html).

## Axlar, skalning och polära vinklar — 2026-12-08

POT och svensk live-PO hämtades på nytt den 8 december. POT-SHA-256 är oförändrad sedan den 7 december (d00c869b…); ingen ny eller ändrad sträng tillkom. Källkoden i gog-3d-box.c använder fov i grader som synfält för 3D-perspektivet. gog-axis.c definierar polar-enheten Grads med 400 enheter per varv; svensk måttenhetsbenämning är gon (singularformen används som menyetikett), enligt [EU-direktivets svenska bilaga om måttenheter](https://eur-lex.europa.eu/legal-content/SV/TXT/?uri=CELEX%3A01980L0181-20200613). Axelmappningen beskriver en matematisk avbildning från axelvärden till positionskoordinater; därför används avbildning i etiketterna.

I axelinställningarna beskriver Metrics alternativen Default, Absolute, Relative length och Relative ticks distance, alltså Skalningssätt. AxisLine är den synliga objektrelationens namn och lokaliseras som Axellinje. MapName och dess beskrivning syftar på axelns skalningsavbildning, inte en geografisk karta; de översätts till Skalningsmetod och Namnet på skalningsmetoden. Axelgränser och skalstreck får svenska acceleratorer med latinska bokstäver (_Minimum, _Maximum, _Huvudskalstreck, _Mindre skalstreck).

## Axelposition, mått och rutnät — batch 008

`GogAxisPosition` i `gog-axis-line.c` dokumenterar att låg och hög betyder där axeln korsar den andra axeln vid låga respektive höga värden, medan `cross` betyder ett angivet värde. Därför översätts beskrivningen som att axeln korsar den andra vid låga, höga eller angivna värden. `MajorGrid` och `MinorGrid` är objektrelationer för huvudrutnät och mindre rutnät. `Label` är rollen för ett `GogLabel`-objekt kopplat till axeln, därför Etikett.

`metrics-ratio` anger förhållandet mellan skalstrecksavstånd för en referensaxel, eller själva avståndet när skalningssättet är absolut. `metrics-unit` är symbolen för enheten mellan skalstrecken; de tekniska symbolerna `cm` och `in` behålls. `display-factor` anger faktorn som omvandlar visade värden till verkliga värden. Numeriska standardvärden (`0.0`, `1.0`) behålls exakt.


## Mindre skalstreck, diagramroller och rutnät — batch 009

`gog-axis-line.c` installerar egenskapen `minor-tick-out` med etiketten Outside minor ticks och beskrivningen Minor tick marks outside the axis; termen mindre skalstreck används konsekvent med tidigare GOffice-granskning. `cross-axis-id` väljer vilken axel den aktuella axeln korsar. `padding-pts` är avståndet mellan axellinjen och ritytan, därför Marginal vid axeln och beskrivningen Avstånd mellan axellinjen och ritytan, i punkter. Verktyget Set stop bound flyttar axelns slutgräns, därför slutgräns.

`gog-chart.c` använder gettext-etiketterna `xpos`, `ypos`, `columns` och `rows` för synliga GObject-egenskapsetiketter, men identifikatorerna `xpos`/`ypos`/`columns`/`rows` förblir opåverkade i koden och UI-buildern. Därför lokaliseras etiketterna `xpos` och `ypos` till X-position respektive Y-position. GOffice-objektrollen Plot är av typen `GogPlot`; den lokala rollbeteckningen Diagram behålls. Kardinalitetens källkommentar beskriver antalet plottelement som kräver olika format och antalet synliga element i diagramförklaringen.


## Färgskala, grafens egenskaper och diagramguiden — batch 010

`gog-color-scale.c` bekräftar att Top/Bottom anger vilken kant av den vågräta färgskalan som axeln placeras vid; därför Överst/Nederst. Egenskapen `horizontal` beskriver riktningen, och hjälpen formuleras som Om skalan ska visas vågrätt. `width` är färgskalans tjocklek. Egenskapen `axis` är en referens till antingen färgaxeln eller pseudo-3D-axeln, därför skrivs alternativen ut så att båda axlarna framgår. `tick-size-pts` anger storleken på skalstrecken i punkter.

`gog-graph.c` skiljer rollen Chart från objektet GogGraph. Därför översätts Chart som Diagram, medan Graph i befintliga etiketter som Graph/Graftitel förblir Graf. Grafens logiska bredd och höjd anges i punkter; dokument- och renderarbeskrivningarna syftar på objektet och vyn. `gog-grid-line.c` installerar en boolesk `is-minor`-egenskap för en mindre rutnätslinje; den synliga etiketten lokaliseras som Mindre rutnätslinje och beskrivningen som en fråga om den aktuella linjen. `gog-guru.c` visar steg 1/2, steg 2/2 och Infoga-knappen i diagramguiden.


## Batch 011 — 2026-12-08

- `goffice/graph/gog-guru.c`: `_Plot Type` visas som diagramtyp; acceleratorn bevaras.
- `goffice/graph/gog-label.c`: egenskaper för markup, rotation, radbrytning och textjustering; `center`, `left`, `right` och `fill` är bokstavliga värden och bevaras exakt. PangoMarkupFormat-URL:en lämnas oförändrad.
- `goffice/graph/gog-label.c`: regressionsetikettens R² är determinationskoefficienten.
- `goffice/graph/gog-legend.c`: `Swatch` avser färgrutorna i förklaringen; `Padding` är mellanrummet mellan rutorna.
- `goffice/graph/gog-object.c`: positionsalternativen är kompassplaceringar/ankare; `Fill` är utfyllnad av hela ytan.
- `goffice/gtk/go-font-sel.c`: `None` med `msgctxt=underline` avser frånvaro av understrykning, därför `Ingen` (skilt från den allmänna strängen `None` → `Ingen`).

### Batch 012 — 2026-12-08

- `Object numerical ID` and the percentage position/size description were checked against `gog-object.c`; the Swedish now distinguishes the object’s numerical ID from a user-facing object number and makes the parent-size reference explicit.
- `Compass auto position flags`, `Is position manual`, and `Should the object be hidden` describe object positioning/visibility properties; use natural Swedish questions and property wording.
- `Padding Pts` is the spacing between charts in a grid (`gog-outlined-object.c`), so translate it as distance in points.
- The source wraps `TRUE` and `FALSE` in `_()` in both object XML and locale code; their Swedish `SANT`/`FALSKT` values are intentional.
- Chart axis labels are declared in `gog-plot.c`. `Color axis:` had accidentally reused the circular-axis translation; pseudo-3D capitalization follows the technical term.
- `Vary style by element` refers to applying a different style per data element in chart series.

### Batch 013 — 2026-12-08

- In `gog-plot.c`, a plot group is a diagram group; “Guru” is the GOffice diagram-creation wizard, so user-facing hints refer to the diagram guide. The interpolation properties describe the default line interpolation for series.
- `Move plot area` and `Resize plot area` are interactive chart tools that move or resize the chart’s plot area.
- `Plot Engine` and `Plot Type` are plugin service descriptions in `gog-plot-engine.c`; use diagram terminology consistently. Regression curve engines and types are separate services.
- Regression drawing bounds select how a trend line is limited. The values `none`, `absolute` and `relative` are technical enum values and remain unchanged.
- `GogGraph` and `GogView` are API type names; keep them intact in their Swedish descriptions.
- `GogSeriesFillType` documents the choices: fill from an axis origin, plot origin, edge, the next series, or close and fill the series curve itself. Axis min/max choices refer to the plotted axis bounds.
- The series-element `Index` is the index of the associated data element. `_Show in Legend` is the trend-line checkbox; the accelerator remains present.

### Batch 014 — 2026-12-08

- In `gog-series.c`, clamped cubic-spline controls accept derivative values at the first and last sample; translate “clamped” descriptively as a spline with fixed endpoint derivatives.
- Series and trend-line properties determine whether an item is shown in the chart legend. The interpolation properties select the line interpolation method and whether invalid input data are skipped.
- The series-label position list contains relative positions such as centered, outside, inside and near origin. Label offsets are added to that position. The label-format editor distinguishes available fields from fields already used in its format.
- `Values as percent` names the percentage field offered by the label-format editor. `%.1f%%` is a format token and remains unchanged.
- `Major grid` and `Minor grid` are separate chart-theme styles for primary and secondary grid lines; use distinct Swedish terms.

### Batch 015 — 2026-12-08

- In `gog-theme.c`, the built-in Guppi theme is named after Guppi and has a theme description modeled on MS Excel.
- Trend-line properties control whether the trend line appears in the chart legend. The matching yes/no description is phrased as a Swedish question.
- `Resize object` is a chart-view tool; translate it as changing the object’s size. `GogView` and `GogObject` remain exact API type names.
- The text-comparison property controls whether search/comparison is case-sensitive. The arrow selector’s `NULL` is a C constant, not a user-facing word.
- `Arabic`, `Baltic`, `Central European`, and the other labels classify character encodings in `go-charmap-sel.c`; the entries such as `IBM-864` and `ISO-8859-6` are encoding identifiers and must stay exact. `Other` is also reused as a category in font and locale menus.

### Batch 016 — 2026-12-08

- These entries are display names for character encodings, not prose descriptions. Preserve every parenthesized encoding identifier exactly, including `ISO-8859-6-I`, `MacArabic`, `ARMSCII-8`, `GB18030`, `MacGujarati` and the other standard names.
- “Chinese Simplified” and “Chinese Traditional” use Swedish word order: `Förenklad kinesiska` and `Traditionell kinesiska`. The translation memory confirms these forms in related GNOME charset labels.
- “Farsi” is rendered as the Swedish language name `Persiska`; `MacFarsi` remains an exact encoding identifier. Gujarati and Gurmukhi are script/language names and retain their established spellings.

## Teckenkodningsväljaren — batch 017, 2026-12-08

`go-charmap-sel.c` grupperar teckenkodningar efter språk och anger TIS-620, `x-user-defined`, TCVN och ISO-8859-8 som kodningsidentifierare. De tekniska identifierarna i etiketterna bevarades; TCVN-rättningen gäller endast den svenska översättningen, inte ID:t. Källan bygger `Locale: ` ihop med aktuell lokalsystems-kodning, därför översattes etiketten som `Språkområdets teckenkodning: `. Källkoden beskriver ISO-8859-8 som visuell hebreisk ordning; strängen `Visual Hebrew` återges som `Hebreiska i visuell ordning`.

## Färgpalett och konverteringsriktning — batch 018, 2026-12-08

`go-color-palette.c` bekräftar att färgorden betecknar olika palettrutor: bland annat dull blue `#008080`, dull purple `#666699`, dull green `#339966`, bright blue `#00CCFF`, light blue `#99CCFF`, bright orange `#FFCC00` och light orange `#FFCC99`. Därför översattes dull med `dov` och bright med `klar`, så att det skiljer sig från `ljus`. `very dark gray` blev `mycket mörkgrå`; `red-orange` skrevs som sammansättningen `rödorange`. I `go-charmap-sel.c` ändrades den ålderdomliga formen `skall` till `ska`; `iconv` behölls.

## Färgpalett, kombinationsrutor och typsnitt — batch 019

`go-color-palette.c` anger att `purplish blue` är färgrutan `#9999FF`; den översattes idiomatiskt som `blålila`. `go-combo-box.c` skapar ett tear-off-fönster för menyn, så egenskapstexterna beskriver ett menyobjekt som gör det möjligt att lösgöra menyn. `go-font-sel.c` visar att `Faces` är menyn med typsnittsstilar. I Pango/Svenska typografiska manualer betecknar `Book` normal vikt; därför korrigerades den felaktiga översättningen `Bok` till `Normal`, och `Book Oblique` till `Normal sned`. `Black` betecknar den extra feta vikten och blev `Extra fet`; `Small Caps` återges som `kapitäler`. Se [Pango-viktdefinitioner](https://docs.gtk.org/Pango/enum.Weight.html), [Mittuniversitetets typografiska viktbeskrivning](https://www.miun.se/contentassets/276cbf805a9b4dabb52146fad0d4e5cd/grafisk-profil_2023_230308-med-bilagor.pdf) och [Svenska kyrkans grafiska manual](https://www.svenskakyrkan.se/filer/792081/Manual%20f%C3%B6r%20Svenska%20kyrkans%20grafiska%20profil%203.0.pdf).
