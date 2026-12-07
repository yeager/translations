from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=polib.pofile(str(base/'upstream-before-batch-86-2026-11-29.sv.po'))
pot=polib.pofile(str(base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-86.pot'))
translations={
'This export format is not available on all platforms.':'Det här exportformatet är inte tillgängligt på alla plattformar.',
'Write hot spot values':'Skriv värden för aktiv punkt',
'When checked, hot spot values will be added. These are used in icon files to set the location of the icon hot spot.':'När det här är markerat läggs värden för den aktiva punkten till. De används i ikonfiler för att ange ikonens aktiva punkt.',
'Hot spot X':'Aktiv punkt X',
'Hot spot Y':'Aktiv punkt Y',
'These values set the X and Y coordinate of the hot spot of the mouse cursor.':'De här värdena anger muspekarens aktiva punkt med X- och Y-koordinater.',
'Auto Crop all frames':'Beskär alla bildrutor automatiskt',
'When checked, this removes empty borders of all frames.':'Om det här är markerat tas tomma kanter bort från alla bildrutor.',
'Size where unspecified':'Storlek om den inte anges',
'This allows you to set the default frame size if unspecified. Choices range from 12 px up to 64 px. Default is 32 px.':'Här kan du ange standardstorlek för bildrutor om ingen storlek har angetts. Alternativen sträcker sig från 12 px till 64 px. Standardvärdet är 32 px.',
'Size default size for all frames':'Använd standardstorlek för alla bildrutor',
'When checked, all frames, even those that have a specified size, will be set to use the default frame size.':'Om det här är markerat används standardstorleken för alla bildrutor, även de som redan har en angiven storlek.',
'Delay where unspecified':'Fördröjning om den inte anges',
'This sets the default time span in milliseconds in which each frame is rendered.':'Här anges hur länge varje bildruta visas som standard, i millisekunder.',
'Use default delay for all frames':'Använd standardfördröjning för alla bildrutor',
'When checked, all frames, even those that have a delay set, will be set to use the default delay.':'Om det här är markerat används standardfördröjningen för alla bildrutor, även de som redan har en angiven fördröjning.',
'Copyright':'Upphovsrätt',
'Enter your copyright information here.':'Fyll i upphovsrättsinformationen här.',
'License':'Licens',
'Enter your license information here.':'Fyll i licensinformationen här.',
'Enter an optional comment here.':'Skriv en valfri kommentar här.',
'xbm':'xbm',
'<ulink url="https://en.wikipedia.org/wiki/X_BitMap">X BitMap</ulink> (XBM), is a plain text image format that was mainly used for cursors and icon bitmaps in the X GUI. This format was superseded by <link linkend="file-xpm-export">X PixMap</link>.':'<ulink url="https://en.wikipedia.org/wiki/X_BitMap">X BitMap</ulink> (XBM) är ett bildformat i oformaterad text som främst användes för pekare och ikonbitmappar i X:s grafiska gränssnitt. Formatet har ersatts av <link linkend="file-xpm-export">X PixMap</link>.',
'This format only supports exporting as black and white monochrome images. <acronym>GIMP</acronym> only supports exporting to this from 8-bits per channel images.':'Det här formatet stöder endast svartvita (monokroma) bilder. <acronym>GIMP</acronym> kan bara exportera till det här formatet från bilder med 8 bitar per kanal.',
'Due to being stored in the form of C source files, this format can take up more space than other binary formats.':'Eftersom formatet lagras som C-källfiler kan det ta upp mer utrymme än andra binära format.',
'X10 format bitmap':'Bitmapp i X10-format',
'When checked, the image will use short integers instead of bytes to write the data.':'Om det här är markerat används heltal av typen short i stället för byte när bilddata skrivs.',
'Identifier prefix':'Prefix för identifierare',
'The prefix used to write the data. This is mainly useful if you intend to read this file from C source code.':'Prefixet används när data skrivs. Det är främst användbart om du tänker läsa filen från C-källkod.',
'When checked, a comment will be added to the output file. Not all image viewers are able to correctly show this image if a comment is present.':'Om det här är markerat läggs en kommentar till i utdatafilen. Vissa bildvisare kan inte visa bilden korrekt när den innehåller en kommentar.',
'When the above setting is enabled, you can enter your comment here.':'När inställningen ovan är aktiverad kan du skriva kommentaren här.',
}
full=polib.pofile(str(catalog)); upmap={e.msgid:e for e in upstream if e.msgid and not e.obsolete}; fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete}; potids={e.msgid for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31 entries, found {len(translations)}')
batch=polib.POFile();batch.metadata=dict(upstream.metadata)
original=polib.POFile();original.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in potids or src not in upmap or src not in fullmap:raise SystemExit(f'Missing from current POT/PO: {src[:120]!r}')
 e=fullmap[src]
 if e.msgstr or e.fuzzy:raise SystemExit(f'Already filled/fuzzy: {src[:100]!r}')
 e.msgstr=target;batch.append(deepcopy(e));original.append(upmap[src])
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'))
batch.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-86.po'))
original.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-86-original.po'))
print('Batch 86:',len(batch),'reviewed entries')
