import polib
from pathlib import Path
work=Path('reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po')
p=polib.pofile(str(work))
changes={
'Save comment to file':'Spara kommentaren i filen',
'GIMP_IMAGE_RUN_LENGTH_DECODE':'GIMP_IMAGE_RUN_LENGTH_DECODE',
'This slider allows you to set the opacity of the image data.':'Med det här skjutreglaget ställer du in opaciteten för bilddatan.',
'Export Image as Colored HTML text':'Exportera bild som färgad HTML-text',
'The Colored HTML text Export dialog':'Exportdialogrutan för färgad HTML-text',
'Choose File':'Välj fil',
'Export Image as KiSS CEL':'Exportera bild som KiSS CEL',
'CEL':'CEL',
'Export Image as BMP':'Exportera bild som BMP',
'bmp':'bmp',
'The BMP Export dialog':'Exportdialogrutan för BMP',
'RGB format':'RGB-format',
'ani':'ani',
'Export Image as ASCII Art':'Exportera bild som ASCII-konst',
'The ASCII Art Export dialog':'Exportdialogrutan för ASCII-konst',
'HTML &lt;IMG ALT=tag':'HTML-taggen &lt;IMG ALT',
'Exporting Animations':'Exportera animeringar',
'replace':'replace',
'combine':'combine',
'Unit':'Enhet',
'Millimeter':'Millimeter',
'Rotation':'Rotation',
'Encapsulated PostScript':'Inkapslad PostScript',
'From the Tab menu in any dockable dialog by clicking on <placeholder-1/> and selecting <menuchoice><guimenu>Add Tab</guimenu><guimenuitem>Document History</guimenuitem></menuchoice>.':'Från flikmenyn i valfri dockningsbar dialogruta: klicka på <placeholder-1/> och välj <menuchoice><guimenu>Lägg till flik</guimenu><guimenuitem>Dokumenthistorik</guimenuitem></menuchoice>.',
}
batch=polib.POFile(); batch.metadata=p.metadata.copy()
for e in p:
 if e.obsolete or e.msgid not in changes: continue
 old=e.msgstr
 e.msgstr=changes[e.msgid]
 e.flags=[f for f in e.flags if f!='fuzzy']
 batch.append(e)
print('changed',len(batch))
batch.save('reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-141-tm.po')
p.save(str(work))
