from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po'
catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'<placeholder-1/> Remove transform':'<placeholder-1/> Ta bort transformering',
'To add, duplicate or remove transform.':'Lägg till, duplicera eller ta bort en transformering.',
'Using Recursive Transform Filter':'Använda filtret Rekursiv transformering',
'You can use this filter to create a Droste effect, 3D effects, trees.':'Filtret kan användas för att skapa en Drosteeffekt, 3D-effekter och träd.',
'<quote>Papertile</quote> filter example.':'Exempel på filtret <quote>Pappersplattor</quote>.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Paper Tile…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Pappersplattor…</guimenuitem></menuchoice>.',
'<quote>Paper Tile</quote> filter options':'Filteralternativ för <quote>Pappersplattor</quote>',
'Tile Width':'Plattbredd',
'Tile Height':'Platthöjd',
'Filter starts cutting image before it displaces pieces; so, piece size and number of pieces in horizontal (Width) and vertical (Height) directions must be convenient to image size.':'Filtret beskär bilden innan det förskjuter delarna. Delarnas storlek och antalet delar i vågrät (bredd) respektive lodrät (höjd) riktning måste därför anpassas efter bildens storlek.',
'When these options are linked, tiles are square.':'När de här alternativen är länkade blir plattorna kvadratiska.',
'Move rate':'Förflyttningsgrad',
'This is the maximum displacement percentage against the side size of squares.':'Det här är den maximala förskjutningen i procent av kvadraternas sidlängd.',
'Wrap around':'Slå runt',
'As tiles move, some can go out image borders. If this option is checked, what goes out on one side goes in on the opposite side.':'När plattorna flyttas kan några hamna utanför bildens kanter. Om alternativet är markerat förs de som lämnar ena sidan in igen från den motsatta sidan.',
'Fractional type':'Hantering av delpixlar',
'Force':'Tvinga',
'Remaining pixels will be cut also.':'Även återstående bildpunkter beskärs.',
'Ignore':'Ignorera',
'<guilabel>Background Type</guilabel> option is not taken into account and remaining pixels are kept.':'Alternativet <guilabel>Bakgrundstyp</guilabel> ignoreras och återstående bildpunkter behålls.',
'Background':'Bakgrund',
'Remaining pixels will be replaced with the background type defined in the following section.':'Återstående bildpunkter ersätts med den bakgrundstyp som anges i nästa avsnitt.',
'Inverted image':'Inverterad bild',
'Background colors will be inverted (255-value in every color channel).':'Bakgrundsfärgerna inverteras (255 minus värdet i varje färgkanal).',
'Transparent':'Genomskinlig',
'Background will be transparent.':'Bakgrunden blir genomskinlig.',
'Image':'Bild',
'Background colors will be unchanged. The original image is the background.':'Bakgrundsfärgerna ändras inte. Originalbilden används som bakgrund.',
'Color':'Färg',
'Remaining pixels will be replaced by the color you can select. Default is the Foreground color of toolbox. You can choose another color using the color button or the color picker.':'Återstående bildpunkter ersätts med den färg du väljer. Som standard används verktygslådans förgrundsfärg. Du kan välja en annan färg med färgknappen eller färgväljaren.',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete}
missing=sorted(set(translations)-set(entries))
if missing: raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src]; e.msgstr=target; e.flags=[f for f in e.flags if f!='fuzzy']; e.fuzzy=False
catalog.save(str(catalog_path))
source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8')
src_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile(); batch.metadata=catalog.metadata.copy(); batch.header=catalog.header
ref=polib.POFile(); ref.metadata=catalog.metadata.copy(); ref.header=catalog.header
for src in translations: batch.append(entries[src]); ref.append(src_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-04.po'))
ref.save(str(root/'batch-04-reference.pot'))
print(f'Updated {len(translations)}; total catalog has {len(catalog)} PO entries.')
