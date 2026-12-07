from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po';catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'Map filters use an object named <emphasis>map</emphasis> to modify an image: you map the image to the object. So, you can create 3D effects by mapping your image to another previously embossed image (<quote>Bumpmap</quote> Filter) or to a sphere (<quote>Map Object</quote> filter). You can also map a part of the image elsewhere into the same image (<quote>Illusion</quote> and <quote>Tile Seamless</quote> filters), bend a text along a curve (<quote>Displace</quote> filter), etc.':'Filter i kategorin Karta använder ett objekt som kallas <emphasis>karta</emphasis> för att ändra en bild: bilden avbildas på objektet. På så sätt kan du skapa 3D-effekter genom att avbilda bilden på en annan bild som tidigare fått relief (filtret <quote>Bumpmappning</quote>) eller på en sfär (filtret <quote>Avbilda objekt</quote>). Du kan också avbilda en del av bilden på en annan plats i samma bild (filtren <quote>Illusion</quote> och <quote>Plattlägg sömlöst</quote>), böja text längs en kurva (filtret <quote>Förskjut</quote>) med mera.',
'This category describes the following filters:':'I den här kategorin beskrivs följande filter:',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Illusion…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Illusion…</guimenuitem></menuchoice>.',
'<quote>Illusion</quote> filter options':'Filteralternativ för <quote>Illusion</quote>',
'Illusion type':'Typ av illusion',
'You have two arrangement types for copies in image:':'Du kan välja mellan två sätt att ordna kopiorna i bilden:',
'From left to right: original image, Type 1, Type 2, with Divisions=4':'Från vänster till höger: originalbild, typ 1 och typ 2 med Indelningar = 4',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Fractal trace…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Fraktalspår…</guimenuitem></menuchoice>.',
'<quote>Fractal trace</quote> filter options':'Filteralternativ för <quote>Fraktalspår</quote>',
'Fractal type':'Fraktaltyp',
'You choose between <quote>Mandelbrot</quote> and <quote>Julia</quote>.':'Du kan välja mellan <quote>Mandelbrot</quote> och <quote>Julia</quote>.',
'X1':'X1','X2':'X2','Y1':'Y1','Y2':'Y2',
'These parameters are similar to Left, Right, Top, Bottom and Iterations parameters of the <link linkend="plug-in-fractalexplorer">Fractal Explorer</link> filter. They allow you to vary fractal spreading and detail depth.':'Parametrarna motsvarar Vänster, Höger, Överkant, Underkant och Iterationer i filtret <link linkend="plug-in-fractalexplorer">Fraktalutforskaren</link>. De låter dig variera fraktalens utbredning och detaljrikedom.',
'JX':'JX','JY':'JY',
'Julia seed X and Y value positions. Only shown when fractal type is Julia.':'X- och Y-koordinaterna för Julia-fröet. Visas bara när fraktaltypen är Julia.',
'Bailout length':'Avbrottslängd',
'Abyss policy':'Avgrundspolicy',
'Mapping image to fractal may reveal empty areas. These options allows you to set displacement behavior on active layer or selection edges. They are described in <xref linkend="abyss-policy"/>':'När bilden avbildas på fraktalen kan tomma områden bli synliga. Med de här alternativen anger du hur förskjutningen hanteras vid kanterna på det aktiva lagret eller markeringen. De beskrivs i <xref linkend="abyss-policy"/>',
'The displacement map has four gray stripes with values of 210, 160, 110, and 60, respectively.':'Förskjutningskartan har fyra grå ränder med värdena 210, 160, 110 respektive 60.',
'Horizontal displacement coefficient is 30. Vacated pixels are black. The image areas corresponding to light gray (128) were displaced 19 and 8 pixels to the left. The image areas corresponding to dark gray (127) were displaced 4 and 15 pixels to the right.':'Den vågräta förskjutningskoefficienten är 30. Tomma bildpunkter är svarta. Bildområdena som motsvarar ljusgrått (128) försköts 19 respektive 8 bildpunkter åt vänster. Områdena som motsvarar mörkgrått (127) försköts 4 respektive 15 bildpunkter åt höger.',
'This filter uses a <quote>displace-map</quote> to displace corresponding pixels of the image. This filter displaces the content of the specified drawable (active layer or selection) by the amounts specified in Horizontal and vertical Displacement multiplied by the intensity of the corresponding pixel in the <quote>displace map</quote> drawables. <emphasis> Both Horizontal and Vertical displace maps should be grayscale images and have the same size as the drawable </emphasis>. This filter allows interesting distortion effects.':'Filtret använder en <quote>förskjutningskarta</quote> för att förskjuta motsvarande bildpunkter. Innehållet i det angivna bildelementet (det aktiva lagret eller markeringen) förskjuts med de angivna värdena för vågrät och lodrät förskjutning, multiplicerade med intensiteten hos motsvarande bildpunkt i <quote>förskjutningskarta</quote>-bildelementet. <emphasis>Både vågräta och lodräta förskjutningskartor ska vara gråskalebilder och ha samma storlek som bildelementet.</emphasis> Filtret ger intressanta förvrängningseffekter.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Displace…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Förskjut…</guimenuitem></menuchoice>.',
'Horizontal/Radial':'Vågrät/radiell',
'Vertical/Angular':'Lodrät/vinkel',
'Clicking on one of the image buttons opens a small file browser with two panels where you can select a <ulink url="https://en.wikipedia.org/wiki/Displacement_mapping">displacement map</ulink>. The left panel shows images present on your screen. The right panel shows the layers of the selected image. Double click on the wanted layer to select the map.':'När du klickar på en av bildknapparna öppnas en liten filväljare med två paneler där du kan välja en <ulink url="https://en.wikipedia.org/wiki/Displacement_mapping">förskjutningskarta</ulink>. Den vänstra panelen visar bilder som är öppna på skärmen. Den högra visar lagren i den valda bilden. Dubbelklicka på önskat lager för att välja kartan.',
'You can select different maps for Horizontal and Vertical displacements.':'Du kan välja olika kartor för vågrät och lodrät förskjutning.',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete};missing=sorted(set(translations)-set(entries))
if missing:raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path));source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');source_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(source_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-11.po'));ref.save(str(root/'batch-11-reference.pot'))
print(f'Updated {len(translations)}')
