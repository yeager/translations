from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=polib.pofile(str(base/'upstream-before-batch-88-2026-11-29.sv.po'))
pot=polib.pofile(str(base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-88.pot'))
translations={
'This is a fast, simple compression scheme for run-length encoding of data. Apple introduced the PackBits format with the release of MacPaint on the Macintosh computer.':'Det här är ett snabbt och enkelt komprimeringsschema för körlängdskodning av data. Apple introducerade PackBits-formatet i och med lanseringen av MacPaint för Macintosh.',
'A PackBits data stream consists of packets of one byte of header followed by data. (Source: <xref linkend="bibliography-online-wkpd-packbits"/>)':'En PackBits-dataström består av paket med en byte huvudinformation följd av data. (Källa: <xref linkend="bibliography-online-wkpd-packbits"/>)',
'This is a lossless data compression algorithm that uses a combination of the LZ77 algorithm and Huffman coding. It is also used in Zip and Gzip files and PNG images. Source: <xref linkend="bibliography-online-wkpd-deflate"/>.':'Det här är en förlustfri datakomprimeringsalgoritm som kombinerar LZ77-algoritmen och Huffman-kodning. Den används också i Zip- och Gzip-filer samt PNG-bilder. Källa: <xref linkend="bibliography-online-wkpd-deflate"/>.',
'This is a very good compression algorithm but lossy. This is the same compression as used in JPEG images. Since it is lossy, you should not use this when image quality is important. This compression can not be used when your image is in indexed mode.':'Det här är en mycket bra komprimeringsalgoritm, men den försämrar bildkvaliteten. Samma komprimering används för JPEG-bilder. Använd den inte när bildkvaliteten är viktig. Den kan inte användas när bilden är i indexerat läge.',
'CCITT Group 3 fax':'CCITT Group 3-fax',
'CCITT Group 4 fax':'CCITT Group 4-fax',
'These are black and white formats developed to transfer images by FAX.':'Det här är svartvita format som utvecklats för att överföra bilder via fax.',
'These two compression modes can only be selected, if the image is in indexed mode and reduced to two colors. Use <menuchoice><guimenu>Image</guimenu><guisubmenu>Mode</guisubmenu><guimenuitem>Indexed</guimenuitem></menuchoice> to convert the image to indexed mode. Make sure that <quote>Use black and white (1-bit) palette</quote> is checked.':'De här två komprimeringslägena kan bara väljas om bilden är indexerad och begränsad till två färger. Konvertera bilden till indexerat läge med <menuchoice><guimenu>Bild</guimenu><guisubmenu>Läge</guisubmenu><guimenuitem>Indexerad</guimenuitem></menuchoice>. Kontrollera att <quote>Använd svartvit palett (1 bit)</quote> är markerat.',
'When enabled, each layer will be stored as a separate page in the TIFF image, starting from the bottom. When disabled, only the merged result will be stored.':'När det här är aktiverat sparas varje lager som en separat sida i TIFF-bilden, med början längst ned. När det är inaktiverat sparas bara den sammanslagna bilden.',
'Not all image viewers support loading more than the first page of a TIFF image. Since the background layer is what we store first, it may be better to disable this setting if other programs you work with can\'t handle that.':'Alla bildvisare kan inte läsa in fler än den första sidan i en TIFF-bild. Eftersom bakgrundslagret sparas först kan det vara bättre att inaktivera inställningen om andra program du använder inte hanterar det.',
'When <guilabel>Save layers</guilabel> is checked, this option, which is enabled by default, will resize all layers to the size of the image. TIFF images can not have negative offsets. This option enables you to import the TIFF again without having to change the position of layers that had a different size as the image in the original.':'När <guilabel>Spara lager</guilabel> är markerat ändrar det här alternativet, som är aktiverat som standard, storleken på alla lager så att de matchar bildens storlek. TIFF-bilder kan inte ha negativa förskjutningar. Alternativet gör att du kan importera TIFF-bilden igen utan att behöva ändra positionen för lager som hade en annan storlek än originalbilden.',
'Save color values from transparent pixels':'Spara färgvärden från genomskinliga bildpunkter',
'When this is enabled the color values are saved even if the pixels are completely transparent.':'När det här är aktiverat sparas färgvärdena även om bildpunkterna är helt genomskinliga.',
'When this option is enabled GeoTIFF metadata that was present in the original image will be saved in the exported TIFF image.':'När det här alternativet är aktiverat sparas GeoTIFF-metadata från originalbilden i den exporterade TIFF-bilden.',
'Here you can enable saving a comment that is associated with the image. The comment can be entered in the text box below this option.':'Här kan du aktivera att en kommentar kopplad till bilden sparas. Skriv kommentaren i textrutan under det här alternativet.',
'tga':'tga',
'<ulink url="https://en.wikipedia.org/wiki/Truevision_TGA">Truevision TGA</ulink>, or also known as TARGA, is a raster graphics file format created by Truevision.':'<ulink url="https://en.wikipedia.org/wiki/Truevision_TGA">Truevision TGA</ulink>, även känt som TARGA, är ett rastergrafikformat som skapats av Truevision.',
'When checked, the image will be compressed using <quote>Run-Length Encoding</quote>, otherwise it will be uncompressed. Using RLE should in general produce smaller files.':'Om det här är markerat komprimeras bilden med <quote>körlängdskodning</quote>; annars förblir den okomprimerad. RLE ger i allmänhet mindre filer.',
'Origin':'Ursprung',
'This setting allows you to choose what to use as origin of the image. This will only be used internally to store the image. It will not have any visual difference. Choices are:':'Här väljer du vilken origo som ska användas för bilden. Valet används bara internt när bilden lagras och påverkar inte hur den ser ut. Alternativen är:',
'Bottom left':'Nedre vänster',
'The image data is stored starting from the bottom left corner and then going upward.':'Bilddata lagras med början i det nedre vänstra hörnet och fortsätter uppåt.',
'Top left':'Övre vänster',
'The image data is stored starting from the top left corner and from there going down.':'Bilddata lagras med början i det övre vänstra hörnet och fortsätter nedåt.',
'svg':'svg',
'<ulink url="https://en.wikipedia.org/wiki/SVG">Scalable Vector Graphics (SVG)</ulink> is a vector graphics format, allowing to export your image as vectors. Raster layers can be included too if desired.':'<ulink url="https://en.wikipedia.org/wiki/SVG">Scalable Vector Graphics (SVG)</ulink> är ett vektorgrafikformat som gör att du kan exportera bilden som vektorgrafik. Rasterlager kan också inkluderas om du vill.',
'Embed raster layers as':'Bädda in rasterlager som',
'Select how raster layers should be included.':'Välj hur rasterlagren ska inkluderas.',
'PNG (always)':'PNG (alltid)',
'All raster layers will be included in the SVG as <link linkend="file-png-export">PNG</link> images.':'Alla rasterlager inkluderas i SVG-filen som <link linkend="file-png-export">PNG</link>-bilder.',
'JPEG (for opaque images, PNG otherwise)':'JPEG (för ogenomskinliga bilder, annars PNG)',
'Raster layers will be included in the SVG as <link linkend="file-jpeg-export">JPEG</link> images when they are opaque, and as PNG when there is transparency.':'Rasterlager inkluderas i SVG-filen som <link linkend="file-jpeg-export">JPEG</link>-bilder om de är ogenomskinliga, annars som PNG om de innehåller genomskinlighet.',
'Do not export raster layers':'Exportera inte rasterlager',
'All raster layers will be ignored when exporting.':'Alla rasterlager utelämnas vid export.',
}
full=polib.pofile(str(catalog));fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete};potids={e.msgid for e in pot if e.msgid and not e.obsolete};upmap={e.msgid:e for e in upstream if e.msgid and not e.obsolete}
if len(translations)!=34:raise SystemExit(f'Expected 34, got {len(translations)}')
batch=polib.POFile();batch.metadata=dict(upstream.metadata);original=polib.POFile();original.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in fullmap or src not in potids or src not in upmap:raise SystemExit(f'Missing from current files: {src[:110]!r}')
 e=fullmap[src]
 if e.msgstr or e.fuzzy:raise SystemExit(f'Already filled/fuzzy: {src[:100]!r}')
 e.msgstr=target;batch.append(deepcopy(e));original.append(upmap[src])
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));batch.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-88.po'));original.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-88-original.po'))
print('Batch 88:',len(batch),'entries')
