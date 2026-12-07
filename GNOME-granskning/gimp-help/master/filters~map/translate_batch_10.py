from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po';catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'Intensity of original color when lit by a light source.':'Den ursprungliga färgens intensitet när den belyses av en ljuskälla.',
'Higher values make object reflect more light (looks brighter).':'Högre värden gör att objektet reflekterar mer ljus och ser ljusare ut.',
'Specular':'Spegelreflex',
'Controls how intense the highlights will be.':'Styr hur starka högdagrarna blir.',
'Highlight':'Högdager',
'Higher values make the highlights more focused.':'Högre värden gör högdagrarna mer fokuserade.',
'Sphere':'Sfär',
'This tab appears only when you select the Sphere object.':'Fliken visas bara när du väljer objektet Sfär.',
'<quote>Map Object</quote> options (Sphere)':'Alternativ för <quote>Avbilda objekt</quote> (sfär)',
'Radius':'Radie',
'The radius ratio in comparison to the image size.':'Radien i förhållande till bildens storlek.',
'Box':'Låda',
'<quote>Map Object</quote> options (Box)':'Alternativ för <quote>Avbilda objekt</quote> (låda)',
'Map Images to Box Faces':'Mappa bilder till lådans sidor',
'Select an image for every face of the box. These images must be present on your screen when you call the Map Object filter.':'Välj en bild för varje sida på lådan. Bilderna måste vara öppna på skärmen när du startar filtret Avbilda objekt.',
'Scale X':'Skala X',
'Scale Y':'Skala Y',
'Scale Z':'Skala Z',
'These X, Y, Z sliders allow you to change the size of every X, Y, Z dimension of the box.':'Reglagen X, Y och Z ändrar storleken på lådans motsvarande dimensioner.',
'<quote>Map Object</quote> options (Cylinder)':'Alternativ för <quote>Avbilda objekt</quote> (cylinder)',
'Select an image for every face of the cylinder. Images must be present on your screen when you call the Map Object filter.':'Välj en bild för varje sida på cylindern. Bilderna måste vara öppna på skärmen när du startar filtret Avbilda objekt.',
'This slider and its input boxes let you control the Cylinder diameter. Unfortunately, this setting works on the image mapped onto the cylinder and resamples this image to adapt it to the new cylinder size. It would be better to have the possibility of setting size cylinder before mapping so that we could map a whole image.':'Reglaget och inmatningsfälten styr cylinderns diameter. Tyvärr påverkar inställningen bilden som avbildas på cylindern och samplar om den för att anpassa den till den nya cylinderstorleken. Det vore bättre att kunna ange cylinderns storlek före avbildningen, så att hela bilden kunde användas.',
'Cylinder length':'Cylinderlängd',
'Controls cylinder length.':'Styr cylinderns längd.',
'Little Planet':'Liten planet',
"This filter converts a panorama into a small planet. All images don't fit this filter. The ideal image is a 360° x 180° image, also known as equirectangular image. We will see that it is possible to use normal images also.":'Filtret omvandlar ett panorama till en liten planet. Alla bilder lämpar sig inte för filtret. Den bästa utgångsbilden är en bild på 360° × 180°, även kallad ekvirektangulär bild. Det går också att använda vanliga bilder.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Little Planet…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Liten planet…</guimenuitem></menuchoice>.',
'<quote>Little Planet</quote> filter options':'Filteralternativ för <quote>Liten planet</quote>',
'Pan':'Panorering',
'Horizontal camera panning. If <quote>Inverse transform</quote> option is checked, the <quote>pan</quote> option moves line of sight horizontally. Else, it works as <quote>Spin</quote> option.':'Vågrät panorering av kameran. Om alternativet <quote>Inverterad transformering</quote> är markerat flyttar <quote>Panorering</quote> siktlinjen vågrätt. Annars fungerar det som alternativet <quote>Rotera</quote>.',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete};missing=sorted(set(translations)-set(entries))
if missing:raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path));source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');source_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(source_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-10.po'));ref.save(str(root/'batch-10-reference.pot'))
print(f'Updated {len(translations)}')
