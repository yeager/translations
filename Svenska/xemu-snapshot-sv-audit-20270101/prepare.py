from pathlib import Path
import polib
f=Path('ui/xui/main-menu.cc');s=f.read_text()
a=s.index('bool MainMenuSnapshotsView::BigSnapshotButton');b=s.index('MainMenuSystemView::MainMenuSystemView',a);part=s[a:b]
replacements={
 'data->xbe_title_name :\n                                                    "(Unknown XBE Title Name)"':'data->xbe_title_name :\n                                                    _("(Unknown XBE Title Name)")',
 'g_strdup_printf("Bound to F%d",':'g_strdup_printf(_("Bound to F%d"),',
 'InputTextWithHint("##search", "Search or name new snapshot...",':'InputTextWithHint("##search", _("Search or name new snapshot..."),',
 'Button(snapshot_with_create_name_exists ? "Replace" : "Create",':'Button(snapshot_with_create_name_exists ? _("Replace") : _("Create"),',
 'SetTooltip("A snapshot with the name \\"%s\\" already exists. "\n                          "This button will overwrite the existing snapshot.",':'SetTooltip(_("A snapshot with the name \\"%s\\" already exists. "\n                           "This button will overwrite the existing snapshot."),',
 'g_strdup_printf("Bind to F%d",':'g_strdup_printf(_("Bind to F%d"),',
}
for x,y in replacements.items():
 assert part.count(x)==1,(x,part.count(x));part=part.replace(x,y)
for k in ['Press Create to create new snapshot','No snapshots match filter criteria','No snapshots to display']:
 x='msg = "'+k+'";';assert part.count(x)==1;part=part.replace(x,'msg = _("'+k+'");')
for k in ['Load','Keybinding','Unbind','Replace','Delete']:
 method='BeginMenu' if k=='Keybinding' else 'MenuItem'
 x=method+'("'+k+'")';assert part.count(x)==1;part=part.replace(x,method+'(_("'+k+'"))')
s=s[:a]+part+s[b:];f.write_text(s)
pairs={
 '(Unknown XBE Title Name)':'(Okänt XBE-titelnamn)',
 'Bound to F%d':'Bunden till F%d',
 'Search or name new snapshot...':'Sök eller namnge en ny ögonblicksbild...',
 'Replace':'Ersätt','Create':'Skapa',
 'A snapshot with the name "%s" already exists. This button will overwrite the existing snapshot.':'En ögonblicksbild med namnet "%s" finns redan. Knappen skriver över den befintliga ögonblicksbilden.',
 'Press Create to create new snapshot':'Tryck på Skapa för att skapa en ny ögonblicksbild',
 'No snapshots match filter criteria':'Inga ögonblicksbilder matchar filtervillkoren',
 'No snapshots to display':'Inga ögonblicksbilder att visa',
 'Load':'Läs in','Keybinding':'Tangentbindning','Unbind':'Ta bort bindning','Delete':'Ta bort',
 'Bind to F%d':'Bind till F%d',
}
po=Path('po/sv.po');p=polib.pofile(str(po))
with po.open('a') as out:
 for k,v in pairs.items():
  assert p.find(k) is None,k
  flags=['c-format'] if '%s' in k or '%d' in k else []
  out.write('\n'+str(polib.POEntry(msgid=k,msgstr=v,flags=flags,occurrences=[('ui/xui/main-menu.cc','')]))+'\n')
po.write_bytes(po.read_bytes().rstrip(b'\n')+b'\n')
