from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po'
catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'To have preview working as usual.':'För att förhandsvisningen ska fungera som vanligt.',
'General Options':'Allmänna alternativ',
'<quote>Map Object</quote> options (General)':'Alternativ för <quote>Avbilda objekt</quote> (allmänt)',
'When this option is checked, a new image is created with the result of the filter, preserving the original image.':'När det här alternativet är markerat skapas en ny bild med filtrets resultat, och originalbilden bevaras.',
'Create new layer':'Skapa nytt lager',
'When this option is checked, a new layer is created with the result of the filter, leaving the original layer unchanged. This has no effect if <guilabel>Create new image</guilabel> is also checked.':'När det här alternativet är markerat skapas ett nytt lager med filtrets resultat, medan originallagret lämnas oförändrat. Alternativet har ingen effekt om även <guilabel>Skapa ny bild</guilabel> är markerat.',
'Antialiasing':'Kantutjämning',
'Enabling this setting allows you to remove or reduce the aliasing effect that can show up on borders. When checked, this enables the following settings:':'Aktivera inställningen för att ta bort eller minska trappstegseffekter vid kanterna. När den är markerad blir följande inställningar tillgängliga:',
'Defines the anti-aliasing quality. A higher value gives better quality at the cost of being slower.':'Anger kvaliteten på kantutjämningen. Ett högre värde ger bättre kvalitet men gör filtret långsammare.',
'Threshold':'Tröskelvärde',
'Defines anti-aliasing limits. Anti-aliasing stops when the value difference between pixels becomes lower than the value set here.':'Anger gränsen för kantutjämningen. Den avbryts när skillnaden i värde mellan bildpunkter blir mindre än det angivna värdet.',
'Light':'Ljus',
'<quote>Map Object</quote> options (Light)':'Alternativ för <quote>Avbilda objekt</quote> (ljus)',
'Light source type':'Typ av ljuskälla',
'You can select among <emphasis>Point light</emphasis>, <emphasis>Directional light</emphasis> and <emphasis>No light</emphasis>.':'Du kan välja mellan <emphasis>Punktljus</emphasis>, <emphasis>Riktat ljus</emphasis> och <emphasis>Inget ljus</emphasis>.',
'Light source color':'Färg på ljuskälla',
'Press this button to open the Color Selector dialog.':'Klicka på knappen för att öppna dialogen Färgväljare.',
'Viewpoint':'Utsiktspunkt',
'<quote>Map Object</quote> options (Viewpoint)':'Alternativ för <quote>Avbilda objekt</quote> (utsiktspunkt)',
'Viewpoint Position':'Position för utsiktspunkt',
'When <guilabel>Light Source Type</guilabel> is set to "Point Light", changing the X, Y, and Z values moves the "viewer" closer to or further from the object in those directions.':'När <guilabel>Typ av ljuskälla</guilabel> är inställd på ”Punktljus” flyttas vyn närmare eller längre från objektet i motsvarande riktningar när du ändrar X-, Y- och Z-värdena.',
'Note that this will not visually affect images set to "Plane" in the <guilabel>Map To</guilabel> field.':'Det här påverkar inte bilder visuellt om <guilabel>Avbilda på</guilabel> är inställt på ”Plan”.',
'First Axis':'Första axel',
'Second Axis':'Andra axel',
'When <guilabel>Map To</guilabel> is set to "Plane", changing the X, Y, and Z values simulates the effect of tilting the plane on the Y and Z axes. This impacts how the Material tab settings affect the render.':'När <guilabel>Avbilda på</guilabel> är inställt på ”Plan” simulerar ändring av X-, Y- och Z-värdena att planet lutas längs Y- och Z-axlarna. Det påverkar hur inställningarna på fliken Material påverkar renderingen.',
'<quote>Map Object</quote> options (Orientation)':'Alternativ för <quote>Avbilda objekt</quote> (orientering)',
'Material':'Material',
'<quote>Map Object</quote> options (Material)':'Alternativ för <quote>Avbilda objekt</quote> (material)',
'Amount of color to show where no light falls directly.':'Mängden färg som visas där inget ljus faller direkt.',
'Diffuse':'Diffus',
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
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-05.po'));ref.save(str(root/'batch-05-reference.pot'))
print(f'Updated {len(translations)}; total catalog has {len(catalog)} PO entries.')
