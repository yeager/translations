from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po';catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'Random seed':'Slumpfrö',
'New Seed':'Nytt frö',
'This option controls the randomness of the filter. The <guilabel>Random seed</guilabel> box lets you manually enter a seed for the randomization algorithm used. You can also generate a random seed by pressing the <guibutton>New Seed</guibutton> button. If the same random seed is used in the same situation, the filter produces exactly the same results. A different random seed produces different results.':'Alternativet styr filtrets slumpmässighet. I fältet <guilabel>Slumpfrö</guilabel> kan du ange ett frö för slumpalgoritmen. Du kan också skapa ett slumpmässigt frö med knappen <guibutton>Nytt frö</guibutton>. Samma frö ger samma resultat när filtret används med samma inställningar. Ett annat frö ger ett annat resultat.',
'Panorama Projection':'Panoramaprojektion',
'This filter converts a 360° x 180° image, also known as equirectangular image, into a panorama.':'Filtret omvandlar en bild på 360° × 180°, även kallad ekvirektangulär bild, till ett panorama.',
'These options are the same as <xref linkend="gimp-filter-little-planet"/> options.':'De här alternativen är desamma som för <xref linkend="gimp-filter-little-planet"/>.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Panorama Projection…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Panoramaprojektion…</guimenuitem></menuchoice>.',
'<quote>Panorama Projection</quote> filter options':'Filteralternativ för <quote>Panoramaprojektion</quote>',
'Key Modifiers':'Tangentmodifierare',
'<emphasis role="bold">Click and drag</emphasis> to pan.':'<emphasis role="bold">Klicka och dra</emphasis> för att panorera.',
'<emphasis role="bold"><keycap>Shift</keycap> + Click and drag</emphasis> to rotate.':'<emphasis role="bold"><keycap>Shift</keycap> + klicka och dra</emphasis> för att rotera.',
'<emphasis role="bold"><keycap>Ctrl</keycap> + Click and drag</emphasis> to pan with a constrained axis.':'<emphasis role="bold"><keycap>Ctrl</keycap> + klicka och dra</emphasis> för att panorera längs en låst axel.',
'<emphasis role="bold"><keycap>Alt</keycap> + Click and drag</emphasis> to zoom.':'<emphasis role="bold"><keycap>Alt</keycap> + klicka och dra</emphasis> för att zooma.',
'Using Panorama Projection filter':'Använda filtret Panoramaprojektion',
'You can find free equirectangular images at <ulink url="https://commons.wikimedia.org/wiki/Category:360%C2%B0_panoramas_with_equirectangular_projection"/>.':'Du hittar fria ekvirektangulära bilder på <ulink url="https://commons.wikimedia.org/wiki/Category:360%C2%B0_panoramas_with_equirectangular_projection"/>.',
'GIMP opened this 4000×2000 pixels original image in a 1000×500 px frame at zoom 12.5. This is a screenshot scaled to 400×200 px.':'GIMP öppnade originalbilden på 4 000 × 2 000 bildpunkter i en ram på 1 000 × 500 bildpunkter med zoomnivån 12.5. Skärmbilden är skalad till 400 × 200 bildpunkter.',
'Of course, you can get only a part of the original image in your panorama. The first thing you have to do is creating a new image with the size of your future panorama. Then, open the original image. <placeholder-1/>':'Du kan förstås bara få med en del av originalbilden i panoramat. Börja med att skapa en ny bild i panoramats slutliga storlek. Öppna sedan originalbilden. <placeholder-1/>',
'Open the Panorama Projection filter. Only the central part of the image is visible. Pan across the image to find your panorama using the Pan option or click and dragging. You can zoom in to have a wider view.':'Öppna filtret Panoramaprojektion. Bara bildens mitt visas. Panorera över bilden med alternativet Pan eller genom att klicka och dra för att hitta panoramat. Zooma in för att få ett större utsnitt.',
'<quote>Panorama Projection</quote> filter applied':'Filtret <quote>Panoramaprojektion</quote> tillämpat',
'Pan = 0.00':'Panorering = 0.00',
'Pan = 66.00':'Panorering = 66.00',
'If the image is in grayscale mode or indexed mode, this menu entry is disabled.':'Menyalternativet är inaktiverat om bildens läge är Gråskala eller Indexerad.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Map Object…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Avbilda objekt…</guimenuitem></menuchoice>.',
'Preview is automatic for some options but you will have to press this button to update Preview after modifying many other parameters.':'För vissa alternativ uppdateras förhandsvisningen automatiskt. Efter att du har ändrat många av de andra parametrarna måste du klicka på den här knappen för att uppdatera den.',
'Zoom out':'Zooma ut',
'Zoom in':'Zooma in',
'Zoom buttons allow you to enlarge or to reduce image in Preview. Their action is limited, but may be useful in case of a large image.':'Med zoomknapparna kan du förstora eller förminska bilden i förhandsvisningen. Zoomintervallet är begränsat, men knapparna kan vara användbara för stora bilder.',
'Show wireframe':'Visa trådmodell',
'Puts a grid over the preview to make displacements and rotations more easy. Works well on a plan.':'Visar ett rutnät ovanpå förhandsvisningen så att förskjutningar och rotationer blir lättare att se. Det fungerar bra på ett plan.',
'Update preview live':'Uppdatera förhandsvisningen direkt',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete};missing=sorted(set(translations)-set(entries))
if missing:raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path));source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');src_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(src_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-09.po'));ref.save(str(root/'batch-09-reference.pot'))
print(f'Updated {len(translations)}')
