from copy import deepcopy
from pathlib import Path
import polib

base=Path(__file__).parent
catalog=base/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'
upstream=polib.pofile(str(base/'upstream-before-batch-91-2026-11-29.sv.po'))
pot=polib.pofile(str(base/'source/gimp-help.master.dialogs.2026-11-29-before-batch-91.pot'))
translations={
'If your image has many transparency levels, the Internet browsers that recognize only two levels, will use the background color of your Toolbox instead.':'Om bilden har många genomskinlighetsnivåer använder webbläsare som bara känner igen två nivåer i stället verktygslådans bakgrundsfärg.',
'PNG supports an offset value called the <quote>oFFs chunk</quote>, which provides position data. Unfortunately, PNG offset support in <acronym>GIMP</acronym> is broken, or at least is not compatible with other applications, and has been for a long time. Do not enable offsets, let <acronym>GIMP</acronym> flatten the layers before saving, and you will have no problems.':'PNG stöder ett förskjutningsvärde som kallas <quote>oFFs chunk</quote> och som innehåller positionsdata. Tyvärr fungerar inte stödet för PNG-förskjutningar i <acronym>GIMP</acronym>, eller så är det åtminstone inkompatibelt med andra program. Så har det varit länge. Aktivera inte förskjutningar; låt <acronym>GIMP</acronym> platta till lagren innan du sparar, så undviker du problem.',
'Save the image resolution, in ppi (pixels per inch).':'Spara bildupplösningen i ppi (pixlar per tum).',
'Save creation time':'Spara skapandetid',
'Date the file was saved.':'Datum då filen sparades.',
'Click to save the current settings. Later, you can use <guibutton>Load Saved Settings</guibutton> to load the saved settings.':'Klicka för att spara de aktuella inställningarna. Senare kan du läsa in dem med <guibutton>Läs in sparade inställningar</guibutton>.',
'pix':'pix',
'You can export your image in Alias pix format when you choose the <quote>.pix</quote> extension, or explicitly choose <quote>Alias Pix Image</quote> as file type in the export dialog.':'Du kan exportera bilden i Alias pix-format genom att välja filändelsen <quote>.pix</quote> eller uttryckligen välja <quote>Alias Pix-bild</quote> som filtyp i exportdialogrutan.',
'pfm':'pfm',
'You can export your image in PFM format, when you choose the <quote>.pfm</quote> extension, or explicitly choose <quote>PFM</quote> as file type in the export dialog.':'Du kan exportera bilden i PFM-format genom att välja filändelsen <quote>.pfm</quote> eller uttryckligen välja <quote>PFM</quote> som filtyp i exportdialogrutan.',
'This is a another variant of the <link linkend="file-pnm-export">Portable Anymap</link> formats. The PFM format saves the image using floating point values for each pixel.':'Det här är ytterligare en variant av formaten <link linkend="file-pnm-export">Portable Anymap</link>. PFM-formatet sparar bilden med flyttalsvärden för varje bildpunkt.',
'You can export your image in PDF format when you choose the <quote>.pdf</quote> extension, or explicitly choose <quote>Portable Document Format</quote> as file type in the export dialog.':'Du kan exportera bilden i PDF-format genom att välja filändelsen <quote>.pdf</quote> eller uttryckligen välja <quote>Portabelt dokumentformat</quote> som filtyp i exportdialogrutan.',
'When checked, creates a page for each layer in your image, starting from the bottom layer. This setting is disabled when you only have one layer.':'Om det här är markerat skapas en sida för varje lager i bilden, med början längst ned. Inställningen är inaktiverad om bilden bara har ett lager.',
'Reverse order':'Omvänd ordning',
'When checked, the pages are created in reverse order, starting from the top.':'Om det här är markerat skapas sidorna i omvänd ordning, med början längst upp.',
'Root layers only':'Endast rotlager',
'When checked, only the layers not inside a group will be used to create pages. Groups at the root level will be included by merging the layers inside them.':'Om det här är markerat används bara lager som inte ingår i en grupp när sidorna skapas. Grupper på rotnivån inkluderas genom att lagren i dem slås samman.',
'When checked, applies the layer mask before saving. This does not change the PDF output, only the internal structure of the PDF.':'Om det här är markerat tillämpas lagermasken före sparandet. Det ändrar inte PDF-utdata, bara PDF-filens interna struktur.',
'Convert bitmaps to vector graphics where possible':'Konvertera bitmap-bilder till vektorgrafik där det är möjligt',
'When checked, vector graphics will be used instead of bitmaps, where possible.':'Om det här är markerat används vektorgrafik i stället för bitmap-bilder där det är möjligt.',
'Omit hidden layers and layers with zero opacity':'Utelämna dolda lager och lager med noll opacitet',
'When checked, layers that have visibility turned off, or where the opacity of the layer is set to zero, will be ignored when creating the page or pages.':'Om det här är markerat ignoreras lager som är dolda eller har opaciteten noll när sidorna skapas.',
'Fill transparent areas with background color':'Fyll genomskinliga områden med bakgrundsfärg',
'When checked, if there are transparent areas, it will replace those with the background color.':'Om det här är markerat ersätts genomskinliga områden med bakgrundsfärgen.',
'Convert text layers to image':'Konvertera textlager till bild',
'When checked, text layers will be converted to raster graphics instead of including it as actual text. This can be useful if the font used for the text cannot be found by the PDF exporter and thus not included in the PDF. If the font is not included in your PDF, there is no guarantee that the text will look the same to someone else.':'Om det här är markerat omvandlas textlager till rastergrafik i stället för att inkluderas som text. Det kan vara användbart om PDF-exportören inte hittar teckensnittet som används i texten och därför inte kan bädda in det i PDF-filen. Om teckensnittet inte bäddas in finns det ingen garanti för att texten ser likadan ut hos andra.',
'PCX':'PCX',
'You can export your image in PCX format when you choose the <quote>.pcx</quote> extension, or explicitly choose <quote>ZSoft PCX Image</quote> as file type in the export dialog.':'Du kan exportera bilden i PCX-format genom att välja filändelsen <quote>.pcx</quote> eller uttryckligen välja <quote>ZSoft PCX-bild</quote> som filtyp i exportdialogrutan.',
'This export dialog allows you to export your image as a <acronym>GIMP</acronym> pattern. For more information see <link linkend="gimp-concepts-patterns">Patterns</link>.':'Med den här exportdialogrutan kan du exportera bilden som ett <acronym>GIMP</acronym>-mönster. Mer information finns i <link linkend="gimp-concepts-patterns">Mönster</link>.',
'Here you can add a description of your pattern.':'Här kan du lägga till en beskrivning av mönstret.',
'You can export your image in <ulink url="https://en.wikipedia.org/wiki/OpenRaster">OpenRaster</ulink> format, when you choose the <quote>.ora</quote> extension, or explicitly choose <quote>OpenRaster</quote> as file type in the export dialog.':'Du kan exportera bilden i formatet <ulink url="https://en.wikipedia.org/wiki/OpenRaster">OpenRaster</ulink> genom att välja filändelsen <quote>.ora</quote> eller uttryckligen välja <quote>OpenRaster</quote> som filtyp i exportdialogrutan.',
}
full=polib.pofile(str(catalog));fullmap={e.msgid:e for e in full if e.msgid and not e.obsolete};upmap={e.msgid:e for e in upstream if e.msgid and not e.obsolete};potids={e.msgid for e in pot if e.msgid and not e.obsolete}
if len(translations)!=31:raise SystemExit(f'Expected 31, got {len(translations)}')
batch=polib.POFile();batch.metadata=dict(upstream.metadata);orig=polib.POFile();orig.metadata=dict(upstream.metadata)
for src,target in translations.items():
 if src not in fullmap or src not in upmap or src not in potids:raise SystemExit(f'Missing source {src[:120]!r}')
 e=fullmap[src]
 if e.msgstr or e.fuzzy:raise SystemExit(f'Already filled or fuzzy: {src[:100]!r}')
 e.msgstr=target;batch.append(deepcopy(e));orig.append(upmap[src])
full.save(str(catalog));full.save(str(base/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));batch.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-91.po'));orig.save(str(base/'gimp-help-master-dialogs-2026-11-29-batch-91-original.po'))
print('Batch 91:',len(batch),'entries')
