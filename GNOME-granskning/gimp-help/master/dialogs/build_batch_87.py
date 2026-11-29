from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=polib.pofile(str(base/'upstream-before-batch-87-2026-11-29.sv.po'))
pot=polib.pofile(str(base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-87.pot'))
translations={
'Write extra mask file':'Skriv extra maskfil',
'This allows you to set the suffix that will be added to the name of your image. The name with suffix will be used to write the mask file.':'Här kan du ange suffixet som läggs till bildens namn. Namnet med suffix används när maskfilen skrivs.',
'Mask file extensions':'Maskfilens filändelser',
'When checked, a separate mask file will be created. The mask file contains the alpha channel for the XBM image. This setting is only enabled when your image has an alpha channel.':'Om det här är markerat skapas en separat maskfil. Maskfilen innehåller alfakanalen för XBM-bilden. Inställningen är bara tillgänglig om bilden har en alfakanal.',
'WebP':'WebP',
'Source Type':'Källtyp',
'This selects the type of image you are trying to export. Presumably this will help in deciding the best way to compress the image.':'Här väljer du vilken typ av bild du ska exportera. Valet kan hjälpa till att avgöra vilket komprimeringssätt som passar bäst.',
'Choices are: <guilabel>Default</guilabel>, <guilabel>Picture</guilabel> for digital pictures, like portraits or inside shots, <guilabel>Photo</guilabel> for outdoor photography with natural lighting, <guilabel>Drawing</guilabel> for hand or line drawing, with high-contrast details, <guilabel>Icon</guilabel> for small-sized colorful images, and <guilabel>Text</guilabel> for images containing mostly text.':'Alternativen är följande: <guilabel>Standard</guilabel>, <guilabel>Bild</guilabel> för digitalbilder som porträtt och interiörbilder, <guilabel>Foto</guilabel> för utomhusfotografier i naturligt ljus, <guilabel>Teckning</guilabel> för handritade bilder eller linjeteckningar med detaljer i hög kontrast, <guilabel>Ikon</guilabel> för små färgbilder och <guilabel>Text</guilabel> för bilder som till största delen innehåller text.',
'When checked, the image will be saved in a way that keeps the original quality. This disables the <guilabel>Image quality</guilabel> and <guilabel>Alpha quality</guilabel> settings. When unchecked, the image will be saved based on the quality settings below, which may cause some loss of quality, but at a better compression ratio. This is the default.':'Om det här är markerat sparas bilden utan att den ursprungliga kvaliteten försämras. Då inaktiveras inställningarna <guilabel>Bildkvalitet</guilabel> och <guilabel>Alfakvalitet</guilabel>. Om det inte är markerat sparas bilden enligt kvalitetsinställningarna nedan. Kvaliteten kan då försämras något, men komprimeringsgraden blir bättre. Detta är standardinställningen.',
'These settings determine at what quality the image will be saved. A higher image quality usually means a larger filesize. When filesize is important you can check if a lower quality is still good enough for your purposes.':'De här inställningarna avgör med vilken kvalitet bilden sparas. Högre bildkvalitet innebär oftast en större fil. Om filstorleken är viktig kan du kontrollera om en lägre kvalitet ändå räcker för dina behov.',
'Use Sharp YUV':'Använd Sharp YUV',
'When checked, a sharper and more accurate RGB to YUV conversion method is used to export the image. This can better preserve fine details like thin lines in the final image. Setting this option can increase the export time for an image, and it is only available when <guilabel>Lossless</guilabel> is not checked.':'Om det här är markerat används en skarpare och mer exakt metod för RGB-till-YUV-konvertering när bilden exporteras. Det kan bevara fina detaljer, till exempel tunna linjer, bättre i den färdiga bilden. Exporten kan ta längre tid med det här alternativet. Det är bara tillgängligt när <guilabel>Förlustfri</guilabel> inte är markerat.',
'When enabled, an animation will be created, where each layer is a separate frame in the animation.':'När det här är aktiverat skapas en animering där varje lager blir en separat bildruta.',
'tim':'tim',
'The Playstation TIM file format is a standard image file format for the Sony Playstation. It supports 4- and 8-bit indexed images, as well as 15- and 24-bit full color images.':'TIM är ett standardiserat bildfilformat för Sony PlayStation. Det stöder 4- och 8-bitars indexerade bilder samt 15- och 24-bitars bilder i full färg.',
'Type':'Typ',
'Select the type of TIM texture to export. Choices are:':'Välj vilken typ av TIM-textur som ska exporteras. Alternativen är:',
'4BPP (Indexed)':'4BPP (indexerad)',
'Export as 4-bits (16 colors) indexed image.':'Exportera som en 4-bitars indexerad bild (16 färger).',
'8BPP (Indexed)':'8BPP (indexerad)',
'Export as 8-bits (256 colors) indexed image.':'Exportera som en 8-bitars indexerad bild (256 färger).',
'16BPP (RGB)':'16BPP (RGB)',
'Export as 16-bits RGB color image.':'Exportera som en 16-bitars RGB-färgbild.',
'24BPP (RGB)':'24BPP (RGB)',
'Export as 24-bits RGB image.':'Exportera som en 24-bitars RGB-bild.',
'The origin X and Y coordinates of the image.':'Bildens ursprungspunkt anges med X- och Y-koordinaterna.',
'The palette X and Y coordinates. Only used when one of the indexed formats is chosen.':'Palettens X- och Y-koordinater. Används bara när ett indexerat format har valts.',
'No compression is used. This is fast, and lossless, but the resulting file can be very large.':'Ingen komprimering används. Det går snabbt och är förlustfritt, men den resulterande filen kan bli mycket stor.',
'LZW':'LZW',
'The image is compressed using the <quote>Lempel-Ziv-Welch</quote> algorithm, a lossless compression technique. This is efficient and fast. More information at <xref linkend="bibliography-online-wkpd-lzw"/>.':'Bilden komprimeras med algoritmen <quote>Lempel-Ziv-Welch</quote>, en förlustfri komprimeringsmetod. Den är effektiv och snabb. Mer information finns i <xref linkend="bibliography-online-wkpd-lzw"/>.',
'Pack Bits':'Pack Bits',
}
full=polib.pofile(str(catalog));fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete};potids={e.msgid for e in pot if e.msgid and not e.obsolete};upmap={e.msgid:e for e in upstream if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31 entries, found {len(translations)}')
batch=polib.POFile();batch.metadata=dict(upstream.metadata);original=polib.POFile();original.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in fullmap or src not in potids or src not in upmap:raise SystemExit(f'Missing current source {src[:100]!r}')
 e=fullmap[src]
 if e.msgstr or e.fuzzy:raise SystemExit(f'Already filled or fuzzy: {src[:100]!r}')
 e.msgstr=target;batch.append(deepcopy(e));original.append(upmap[src])
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
batch.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-87.po'))
original.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-87-original.po'))
print('Batch 87:',len(batch),'entries')
