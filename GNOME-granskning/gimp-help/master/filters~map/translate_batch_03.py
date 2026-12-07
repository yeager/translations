from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po'
catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Tile…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Plattlägg…</guimenuitem></menuchoice>.',
'<quote>Tile</quote> filter options':'Filteralternativ för <quote>Plattlägg</quote>',
'Tile to New Size':'Plattlägg till ny storlek',
'New width':'Ny bredd',
'New height':'Ny höjd',
'Input boxes and their arrow-heads allow you to enter the dimensions for the new image.':'Med inmatningsfälten och pilknapparna kan du ange den nya bildens mått.',
"<emphasis>The new image must be bigger than the original one</emphasis>. Else, you will get an image sample only. Choose sizes which are multiple of original sizes if you don't want to have truncated tiles.":'<emphasis>Den nya bilden måste vara större än originalbilden</emphasis>, annars får du bara ett bildutsnitt. Välj mått som är multiplar av originalbildens mått om plattorna inte ska beskäras.',
'By default, <guilabel>New width</guilabel> and <guilabel>New height</guilabel> are linked, indicated by the <placeholder-1/> chain symbol below the input boxes. If you want to set them separately, click on that chain symbol to unlink them.':'Som standard är <guilabel>Ny bredd</guilabel> och <guilabel>Ny höjd</guilabel> länkade. Det visas med kedjesymbolen <placeholder-1/> under inmatningsfälten. Klicka på kedjesymbolen om du vill ange måtten separat.',
'New image':'Ny bild',
'Keep this option checked to avoid modifying your original image.':'Låt det här alternativet vara markerat så att originalbilden inte ändras.',
'Tile Seamless':'Plattlägg sömlöst',
'An example of Tile Seamless.':'Ett exempel på Plattlägg sömlöst.',
'Filter applied':'Filter tillämpat',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Tile Seamless…</guimenuitem></menuchoice>':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Plattlägg sömlöst…</guimenuitem></menuchoice>',
'<quote>Tile Seamless</quote> filter options':'Filteralternativ för <quote>Plattlägg sömlöst</quote>',
'Presets':'Förinställningar',
'Input Type':'Indatatyp',
'Clipping':'Klippning',
'Blending Options':'Blandningsalternativ',
'Merge filter':'Sammanfoga filter',
'Split view':'Delad vy',
'Example for the <quote>Small Tiles</quote> filter':'Exempel på filtret <quote>Små plattor</quote>',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Small Tiles…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Små plattor…</guimenuitem></menuchoice>.',
'<quote>Small Tiles</quote> filter options':'Filteralternativ för <quote>Små plattor</quote>',
'All tiles':'Alla plattor',
'All tiles will be flipped.':'Alla plattor vänds.',
'Alternate tiles':'Varannan platta',
'Only odd tiles will be flipped.':'Endast udda plattor vänds.',
'Explicit tile':'Enskild platta',
'You can define a particular tile using both <guilabel>Row</guilabel> and <guilabel>Column</guilabel> input boxes. This tile will be marked with a box in Preview. Press <guibutton>Apply</guibutton> to mark this explicit tile. Repeat this procedure to mark more than one tile.':'Du kan ange en viss platta med inmatningsfälten <guilabel>Rad</guilabel> och <guilabel>Kolumn</guilabel>. Plattan markeras med en ruta i förhandsvisningen. Klicka på <guibutton>Verkställ</guibutton> för att markera plattan. Upprepa för att markera fler plattor.',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete}
missing=sorted(set(translations)-set(entries))
if missing: raise SystemExit(f'Missing current POT entries: {missing!r}')
for s,t in translations.items():
 e=entries[s]; e.msgstr=t; e.flags=[f for f in e.flags if f!='fuzzy']; e.fuzzy=False
catalog.save(str(catalog_path))
source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8')
source_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile(); batch.metadata=catalog.metadata.copy(); batch.header=catalog.header
ref=polib.POFile(); ref.metadata=catalog.metadata.copy(); ref.header=catalog.header
for s in translations:
 batch.append(entries[s]); ref.append(source_entries[s])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-03.po'))
ref.save(str(root/'batch-03-reference.pot'))
print(f'Updated {len(translations)}; active catalog {sum(1 for e in catalog if not e.obsolete)} entries')
