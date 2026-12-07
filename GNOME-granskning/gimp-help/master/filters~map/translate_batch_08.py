from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po';catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'Recursive Transform':'Rekursiv transformering',
'This filter applies a transformation recursively.':'Det här filtret tillämpar en transformering rekursivt.',
'<placeholder-1/> Diamonds for shearing':'<placeholder-1/> Diamanter för skevning',
'Shear':'Skevning',
'<placeholder-1/> Squares for scaling horizontally or vertically.':'<placeholder-1/> Kvadrater för skalning vågrätt eller lodrätt.',
'Scale horizontally':'Skala vågrätt',
'<placeholder-1/> Small diamonds for changing perspective, in large squares for Scaling in all directions.':'<placeholder-1/> Små diamanter ändrar perspektivet; stora kvadrater används för skalning i alla riktningar.',
'Changing perspective':'Perspektivändring',
'Change perspective':'Ändra perspektiv',
'The same pressing <keycap>Ctrl</keycap>':'Samma sak genom att trycka på <keycap>Ctrl</keycap>',
'Scaling in all directions':'Skala i alla riktningar',
'Scaling':'Skalning',
'As in Unified Transform tool, this filter display a frame around the image with several kind of handles: <placeholder-1/> and outside the frame, the mouse pointer comes with a rotation icon: click-and-drag to rotate around the pivot. This pivot is, by default, at the center of the image: click-and-drag to move it.':'Verktyget Enhetlig transformering har också en ram runt bilden med flera typer av handtag: <placeholder-1/>. Utanför ramen ändras muspekaren till en rotationsikon; klicka och dra för att rotera runt vridningscentrum. Det ligger som standard mitt i bilden. Klicka och dra för att flytta det.',
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Recursive Transform…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Rekursiv transformering…</guimenuitem></menuchoice>.',
'<quote>Recursive Transform</quote> filter options':'Filteralternativ för <quote>Rekursiv transformering</quote>',
'First iteration':'Första iterationen',
'This option is used when the number of iterations has been set. Then the transformation starts at the position determined by this option.':'Alternativet används när antalet iterationer har angetts. Transformeringen börjar då vid den position som anges här.',
'Original image. Iterations = 3. Fade = 0.797':'Originalbild. Iterationer = 3. Tona ut = 0.797',
'First Iteration = 2':'Första iteration = 2',
'Number of iterations.':'Antal iterationer.',
'Fade color':'Färg för uttoning',
'The color that will be used to fade. Default is transparency. You can change this color selecting a new color by clicking in the color swatch or using the color picker on the right.':'Färgen som används vid uttoningen. Standardvärdet är genomskinlighet. Ändra färgen genom att klicka på färgrutan eller använda färgväljaren till höger.',
'Fade opacity':'Opacitet för uttoning',
'Amount by which to scale opacity of each iterated image.':'Anger hur mycket opaciteten för varje itererad bild ska skalas.',
'Paste below':'Klistra in under',
'Paste iterated images below each other.':'Klistra in de itererade bilderna under varandra.',
'Resampling method':'Omsamplingsmetod',
'Interpolation methods are described in <xref linkend="gimp-tool-interpolation-methods"/>':'Interpoleringsmetoder beskrivs i <xref linkend="gimp-tool-interpolation-methods"/>',
'<placeholder-1/> Add transform':'<placeholder-1/> Lägg till transformering',
'<placeholder-1/> Duplicate transform':'<placeholder-1/> Duplicera transformering',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete};missing=sorted(set(translations)-set(entries))
if missing:raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path))
source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');source_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(source_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-08.po'));ref.save(str(root/'batch-08-reference.pot'))
print(f'Updated {len(translations)}')
