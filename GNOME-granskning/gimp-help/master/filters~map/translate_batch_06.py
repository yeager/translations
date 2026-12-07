from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po'
catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'Tilt':'Lutning',
'Vertical camera panning. Moves line of sight upwards/downwards.':'Vertikal panorering av kameran. Flyttar siktlinjen uppåt eller nedåt.',
'Spin':'Rotera',
'Spin angle around camera axis. Rotates planet around line of sight.':'Rotationsvinkel runt kamerans axel. Roterar planeten kring siktlinjen.',
'Zoom':'Zoom',
'Zoom level. Zooms planet in/out.':'Zoomnivå. Zoomar in eller ut planeten.',
'Inverse transform':'Inverterad transformering',
'Do the inverse mapping; useful for touching up zenith, nadir or other parts of panorama.':'Utför den omvända avbildningen. Det är användbart för att retuschera zenit, nadir eller andra delar av panoramat.',
'<quote>Cubic</quote> may give better result.':'<quote>Kubisk</quote> kan ge ett bättre resultat.',
'Using Little Planet filter with an equirectangular image':'Använda filtret Liten planet med en ekvirektangulär bild',
'Ettling_Isar_panorama.jpg by © Simon Waldherr under <ulink url="https://creativecommons.org/licenses/by-sa/4.0"> CC by-sa 4.0</ulink>':'Bilden Ettling_Isar_panorama.jpg © Simon Waldherr, licensierad enligt <ulink url="https://creativecommons.org/licenses/by-sa/4.0"> CC by-sa 4.0</ulink>',
'GIMP opened this 16000×8000 pixels original image in a 1000×500 px frame at zoom 6.25. This is a screenshot scaled to 600×300 px. Note the empty sky, the horizon perfectly horizontal, the vanishing perspective.':'GIMP öppnade originalbilden på 16 000 × 8 000 bildpunkter i en ram på 1 000 × 500 bildpunkter med zoomnivån 6,25. Skärmbilden är skalad till 600 × 300 bildpunkter. Lägg märke till den tomma himlen, den helt vågräta horisonten och flyktperspektivet.',
'Using Little Planet filter with a normal image':'Använda filtret Liten planet med en vanlig bild',
'Your panorama rarely satisfies conditions necessary for this filter, especially if you cut it off a larger image. The Little Planet filter brings left and right image sides together, and creates an unwanted sharp limit if sides are different. An uneven horizon gives an irregular circle. A blue empty sky occupying the upper half of the image and a horizontal horizon are perfect. Usually, you will have to prepare your panorama before using filter.':'Ett panorama uppfyller sällan villkoren för det här filtret, särskilt om det har beskurits ur en större bild. Filtret Liten planet sammanför bildens vänstra och högra kanter. Om kanterna inte passar ihop uppstår en oönskad skarp skarv. En ojämn horisont ger en oregelbunden cirkel. Bäst blir resultatet med en blå, tom himmel över bildens övre halva och en vågrät horisont. Vanligtvis behöver du förbereda panoramat innan du använder filtret.',
'Original Images':'Originalbilder',
'Original panorama':'Originalpanorama',
'Filter applied directly with default options':'Filtret tillämpat direkt med standardalternativen',
'Wipe sky: with Color Picker, darker blue to toolbox foreground and lighter blue to toolbox background. Rectangular selection of sky including a small part of horizon. In the selection, draw a Gradient from top to bottom.':'Ta bort himlen: använd Färgväljaren för att ange den mörkare blå färgen som verktygslådans förgrundsfärg och den ljusare blå som bakgrundsfärg. Markera himlen rektangulärt, inklusive en liten del av horisonten. Dra en gradient uppifrån och ned i markeringen.',
'Select the left border of the image.':'Markera bildens vänstra kant.',
'Copy the selection and Paste it as New layer.':'Kopiera markeringen och klistra in den som ett nytt lager.',
'<keycap>Q</keycap> shortcut to open the Align tool.':'Kortkommandot <keycap>Q</keycap> öppnar justeringsverktyget.',
'Click on new layer (superimposed on selection area): new layer limits appear. Align new layer to image right side.':'Klicka på det nya lagret (som ligger över markeringsområdet): lagrets gränser visas. Justera det nya lagret mot bildens högra sida.',
'Select&gt;None.':'Markera&gt;Ingen.',
'Flip new layer horizontally.':'Vänd det nya lagret vågrätt.',
'New layer aligned to image right side and flipped: left and right image sides are now the same. Sky wiped out. Horizon horizontalized.':'Det nya lagret har justerats mot bildens högra sida och vänts vågrätt: bildens vänstra och högra sidor är nu lika. Himlen har tagits bort och horisonten gjorts vågrät.',
'Add a black Layer Mask to new layer.':'Lägg till en svart lagermask på det nya lagret.',
'Apply a black-to-white gradient to layer mask.':'Tillämpa en gradient från svart till vitt på lagermasken.',
'Apply Little planet filter.':'Tillämpa filtret Liten planet.',
'Results':'Resultat',
'Prepared image':'Förberedd bild',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete}
missing=sorted(set(translations)-set(entries))
if missing: raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path))
source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');src_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(src_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-06.po'));ref.save(str(root/'batch-06-reference.pot'))
print(f'Updated {len(translations)}; total catalog has {len(catalog)} PO entries.')
