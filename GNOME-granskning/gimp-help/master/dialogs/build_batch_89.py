from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=polib.pofile(str(base/'upstream-before-batch-89-2026-11-29.sv.po'))
pot=polib.pofile(str(base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-89.pot'))
translations={
'im1':'im1','im8':'im8','im24':'im24','sun':'sun','rs':'rs',
'<ulink url="https://en.wikipedia.org/wiki/Sun_Raster">Sun Raster</ulink> was a raster graphics file format used on SunOS by Sun Microsystems. This format does not support transparency.':'<ulink url="https://en.wikipedia.org/wiki/Sun_Raster">Sun-rasterbild</ulink> är ett rastergrafikformat som användes i SunOS från Sun Microsystems. Formatet stöder inte genomskinlighet.',
'Data formatting':'Dataformatering',
'This setting allows you to choose whether the image should be stored as <guilabel>Standard</guilabel> (uncompressed data), or as <guilabel>Run-Length Encoding</guilabel> (compressed data). The latter should in general produce smaller files.':'Med den här inställningen väljer du om bilden ska lagras som <guilabel>Standard</guilabel> (okomprimerade data) eller med <guilabel>körlängdskodning</guilabel> (komprimerade data). Det senare ger i allmänhet mindre filer.',
'sgi':'sgi',
'<ulink url="https://en.wikipedia.org/wiki/Silicon_Graphics_Image">Silicon Graphics Images (SGI)</ulink>, is a raster graphics file format created by Silicon Graphics.':'<ulink url="https://en.wikipedia.org/wiki/Silicon_Graphics_Image">Silicon Graphics Images (SGI)</ulink> är ett rastergrafikformat som skapats av Silicon Graphics.',
'The image will be stored uncompressed.':'Bilden lagras okomprimerad.',
'The image will be stored using Run-Length Encoding.':'Bilden lagras med körlängdskodning (RLE).',
'Aggressive RLE (not supported by SGI)':'Aggressiv RLE (stöds inte av SGI)',
'The image will be stored using an aggressive form of Run-Length Encoding.':'Bilden lagras med en aggressiv variant av körlängdskodning.',
'hdr':'hdr',
'The <ulink url="https://en.wikipedia.org/wiki/RGBE_image_format">RGBE or Radiance HDR</ulink> image format allows you to export as a <ulink url="https://en.wikipedia.org/wiki/High_dynamic_range">high dynamic range</ulink> image. You can export your image in RGBE format, when you choose the <quote>.hdr</quote> extension, or explicitly choose <quote>Radiance RGBE</quote> as file type in the export dialog.':'Bildformatet <ulink url="https://en.wikipedia.org/wiki/RGBE_image_format">RGBE eller Radiance HDR</ulink> gör att du kan exportera bilden med <ulink url="https://en.wikipedia.org/wiki/High_dynamic_range">högt dynamiskt omfång</ulink>. Du kan exportera bilden i RGBE-format genom att välja filändelsen <quote>.hdr</quote> eller uttryckligen välja <quote>Radiance RGBE</quote> som filtyp i exportdialogrutan.',
'aa':'aa',
'Raw image data means that the data of an image, i.e. pixels or palette indexes and a palette, is written directly to a file, without further information that exactly describes the organization of the image data.':'Rå bilddata innebär att bildens data, det vill säga bildpunkter eller palettindex och en palett, skrivs direkt till en fil utan ytterligare information som beskriver hur bilddata är organiserade.',
'Raw image data export should not be confused with the RAW formats that some digital cameras use for high quality images.':'Export av rå bilddata ska inte förväxlas med de RAW-format som vissa digitalkameror använder för bilder med hög kvalitet.',
'This setting determines how the color channels will be written to file.':'Den här inställningen avgör hur färgkanalerna skrivs till filen.',
'Contiguous':'Sammanhängande',
'The image data will be written as contiguous pixels.':'Bilddata skrivs som sammanhängande bildpunkter.',
'Planar':'Planär',
'The image data will be written as separate channels or planes, i.e. all the red values for each pixel are written first, then blue, and finally the green and possibly alpha values.':'Bilddata skrivs i separata kanaler eller plan. Det innebär att alla röda värden för varje bildpunkt skrivs först, därefter de blå och till sist de gröna samt eventuella alfavärden.',
'Only enabled for indexed images. It determines how the palette will be written.':'Endast tillgängligt för indexerade bilder. Det avgör hur paletten skrivs.',
'R, G, B (normal)':'R, G, B (normal)',
'Each palette entry consists of a red, green and blue value, in that order.':'Varje palettpost består av ett rött, ett grönt och ett blått värde, i den ordningen.',
'B, G, R, X (BMP style)':'B, G, R, X (BMP-stil)',
'Each palette entry consists of a blue, green, red and undefined value, in that order. This is the format used in Windows BMP files.':'Varje palettpost består av ett blått, ett grönt, ett rött och ett odefinierat värde, i den ordningen. Det här formatet används i Windows BMP-filer.',
'qoi':'qoi',
'You can export your image in qoi format, which is short for <quote>Quite OK Image</quote> format, when you choose the <quote>.qoi</quote> extension, or explicitly choose <quote>Quite OK Image</quote> as file type in the export dialog.':'Du kan exportera bilden i QOI-format, en förkortning av <quote>Quite OK Image</quote>, genom att välja filändelsen <quote>.qoi</quote> eller uttryckligen välja <quote>Quite OK Image</quote> som filtyp i exportdialogrutan.',
}
full=polib.pofile(str(catalog));fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete};upmap={e.msgid:e for e in upstream if e.msgid and not e.obsolete};potids={e.msgid for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31, got {len(translations)}')
batch=polib.POFile();batch.metadata=dict(upstream.metadata);orig=polib.POFile();orig.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in fullmap or src not in upmap or src not in potids:raise SystemExit(f'Missing current source {src[:100]!r}')
 e=fullmap[src]
 if e.msgstr or e.fuzzy:raise SystemExit(f'Already filled or fuzzy {src[:100]!r}')
 e.msgstr=target;batch.append(deepcopy(e));orig.append(upmap[src])
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
batch.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-89.po'));orig.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-89-original.po'))
print('Batch 89:',len(batch),'entries')
