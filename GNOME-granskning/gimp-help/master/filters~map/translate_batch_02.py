from pathlib import Path
import polib

root = Path(__file__).parent
catalog_path = root / 'merged-against-current-pot.po'
catalog = polib.pofile(str(catalog_path))
translations = {
    'Dither size': 'Gitterstorlek',
    'Once all pixels are displaced, this option scatters them randomly, giving grain to the image. The higher this value (0.00-100.00), the thinner the grain.': 'När alla bildpunkter har förskjutits sprider det här alternativet ut dem slumpmässigt, så att bilden blir grynig. Ju högre värdet är (0,00–100,00), desto finare blir kornen.',
    'Rotation angle': 'Rotationsvinkel',
    'This option sets the displacement angle of pixels according to the slope direction of the gradient. Previous examples have been created with a vertical gradient and a 90° angle: so, pixels were displaced horizontally and nothing went out of the image borders. Here is an example with a 10° angle and 6 iterations:': 'Det här alternativet anger bildpunkternas förskjutningsvinkel i förhållande till gradientens lutningsriktning. De föregående exemplen skapades med en lodrät gradient och vinkeln 90°, så bildpunkterna försköts vågrätt utan att lämna bildens kanter. Här visas ett exempel med vinkeln 10° och 6 iterationer:',
    'Displacement is made according to a 10° angle against vertical. Pixels going out the lower border on every iteration are going in through the upper border (Wrap option checked), giving a dotted line.': 'Förskjutningen följer en vinkel på 10° från lodlinjen. Bildpunkter som lämnar bildens nedre kant vid varje iteration förs in igen vid den övre kanten (alternativet Slå runt är markerat), vilket ger en prickad linje.',
    'Substeps': 'Substeg',
    'If you specify a value &gt; 1, the displacement vector is computed in several substeps, giving you a finer control to the displace process.': 'Om du anger ett värde &gt; 1 beräknas förskjutningsvektorn i flera delsteg, så att du kan styra förskjutningen mer exakt.',
    'In addition to displacement map, you can add a Magnitude map. This map should also be a grayscale image, with the same size as the source image and which must be present on your screen when you call the filter. This map gives more or less strength to the filter on some parts of the image, according to the gray levels of this magnitude map. Image areas corresponding to white parts of this map will undergo all the strength of the filter. Image areas corresponding to black parts of the map will be spared by the filter. Intermediate gray levels will lessen the filter action on corresponding areas of the image. <guilabel>Use&nbsp;magnitude&nbsp;map</guilabel> must be checked for that.': 'Utöver en förskjutningskarta kan du lägga till en magnitudkarta. Även den ska vara en gråskalebild med samma storlek som källbilden och vara öppen i GIMP när du startar filtret. Magnitudkartan styr hur starkt filtret påverkar olika delar av bilden, utifrån kartans gråtoner. Bildområden som motsvarar kartans vita delar påverkas fullt ut av filtret. De svarta delarna skyddas från filtret. Mellangrå toner minskar filtrets påverkan i motsvarande bildområden. Markera <guilabel>Använd&nbsp;magnitudkarta</guilabel> för att använda kartan.',
    'From left to right: original image, displacement map, magnitude map, after applying <quote>Warp</quote> filter. You can see that the black areas of the magnitude map prevent the filter from taking action.': 'Från vänster till höger: originalbild, förskjutningskarta, magnitudkarta och bilden efter att filtret <quote>Förvrid</quote> har tillämpats. De svarta områdena i magnitudkartan hindrar filtret från att påverka bilden.',
    'Gradient scale': 'Gradientskala',
    'Using a gradient map, (this map should also be a grayscale image), the displacement of pixels depends on the direction of grayscale transitions. The <guilabel>Gradient scale</guilabel> option lets you set how much the grayscale variations will influence the displacement of pixels. On every iteration, the filter works on the whole image, not only on the red object: this explains blurredness.': 'Med en gradientkarta (som också ska vara en gråskalebild) beror bildpunkternas förskjutning på riktningen hos gråtonernas övergångar. Alternativet <guilabel>Gradientskala</guilabel> anger hur mycket variationerna i gråton påverkar bildpunkternas förskjutning. Vid varje iteration bearbetar filtret hela bilden, inte bara det röda objektet: därför blir bilden suddig.',
    'Gradient scale example': 'Exempel på gradientskala',
    'From left to right: original image, Gradient map, filter applied.': 'Från vänster till höger: originalbild, gradientkarta och tillämpat filter.',
    'In the example above, <quote>Warp</quote> filter is applied with a gradient map (Gradient scale = 10.0). The gradient is oblique, from top left to right bottom. The part of the image corresponding to the gradient is moved obliquely, 90° rotated (Rotation angle 90° in Advanced Options).': 'I exemplet ovan används filtret <quote>Förvrid</quote> med en gradientkarta (gradientskala = 10,0). Gradientkartan löper snett från övre vänster till nedre höger. Bildområdet som motsvarar gradienten förskjuts snett. Rotationsvinkeln är 90° (i Avancerade alternativ).',
    'Vector magnitude': 'Vektormagnitud',
    'With this map, the displacement depends on the angle you set in the <guilabel>Angle</guilabel> text box. 0° is upwards. Angles go counter-clockwise. The <emphasis>vector control map</emphasis> determines by how many pixels the image will move on every iteration.': 'Med den här kartan beror förskjutningen på vinkeln du anger i textrutan <guilabel>Vinkel</guilabel>. 0° är uppåt. Vinklarna räknas moturs. <emphasis>Vektorkontrollkartan</emphasis> anger hur många bildpunkter bilden förskjuts vid varje iteration.',
    'Vector magnitude example': 'Exempel på vektormagnitud',
    'From left to right: original image, displacement map, filter applied.': 'Från vänster till höger: originalbild, förskjutningskarta och tillämpat filter.',
    'In the above example, <quote>Warp</quote> filter is applied with a Vector magnitude. Gradient is vertical, from top to bottom. Vector angle is 45°. The image is moved obliquely, 45° to the top left corner. The image is blurred because every iteration works on the whole image, and not only on the red bar.': 'I exemplet ovan används filtret <quote>Förvrid</quote> med vektormagnitud. Gradientkartan löper lodrätt uppifrån och ned. Vektorvinkeln är 45°. Bilden förskjuts snett mot det övre vänstra hörnet, i 45° vinkel. Bilden blir suddig eftersom varje iteration påverkar hela bilden, inte bara det röda fältet.',
    'Angle': 'Vinkel',
    'Angle for fixed vector map (see above).': 'Vinkeln för en fast vektorkarta (se ovan).',
}

entries = {e.msgid: e for e in catalog if e.msgid and not e.obsolete}
missing = sorted(set(translations) - set(entries))
if missing:
    raise SystemExit(f'Strings missing from current POT: {missing!r}')
for source, target in translations.items():
    entries[source].msgstr = target
    entries[source].flags = [flag for flag in entries[source].flags if flag != 'fuzzy']
    entries[source].fuzzy = False
catalog.save(str(catalog_path))

batch = polib.POFile()
batch.metadata = catalog.metadata.copy()
batch.header = catalog.header
reference = polib.POFile()
reference.metadata = catalog.metadata.copy()
reference.header = catalog.header
for source in translations:
    batch.append(entries[source])
    src = next(e for e in polib.pofile(str(root / 'latest-current-2026-11-28.pot')) if e.msgid == source)
    reference.append(src)
batch.save(str(root / 'gimp-help-master-filters-map-2026-11-28-batch-02.po'))
reference.save(str(root / 'batch-02-reference.pot'))
print(f'Updated {len(translations)} translations; total catalog has {len(catalog)} PO entries.')
