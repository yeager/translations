from pathlib import Path
import polib
f=Path('ui/xui/main-menu.cc');s=f.read_text()
a=s.index('    static constexpr const char *face_button_index_to_name_map')
b=s.index('    bool is_keyboard',a)
part=s[a:b]
import re
part=re.sub(r'"([^"\n]+)"',lambda m:'N_("'+m[1]+'")' if m[1] not in ['A','B','X','Y'] else m[0],part)
s=s[:a]+part+s[b:]
replacements={
 'ImGui::CollapsingHeader("Input Mapping")':'ImGui::CollapsingHeader(_("Input Mapping"))',
 'ImGui::TableSetupColumn("Emulated Input")':'ImGui::TableSetupColumn(_("Emulated Input"))',
 'ImGui::TableSetupColumn("Host Input")':'ImGui::TableSetupColumn(_("Host Input"))',
 'ImGui::Text("%s", face_button_index_to_name_map[i])':'ImGui::Text("%s", _(face_button_index_to_name_map[i]))',
 'ImGui::Text("%s", axis_index_to_name_map[i - num_face_buttons])':'ImGui::Text("%s", _(axis_index_to_name_map[i - num_face_buttons]))',
 'ImGui::Text("Press a key to rebind")':'ImGui::Text("%s", _("Press a key to rebind"))',
 'const char *remap_button_text = "Invalid"':'const char *remap_button_text = _("Invalid")',
}
for x,y in replacements.items():
 assert s.count(x)==1,(x,s.count(x));s=s.replace(x,y)
f.write_text(s)
translations={
 'Back':'Tillbaka','Guide':'Guide','Start':'Start','Left Stick Button':'Vänster styrspaksknapp','Right Stick Button':'Höger styrspaksknapp',
 'White':'Vit','Black':'Svart','DPad Up':'Styrkors upp','DPad Down':'Styrkors ned','DPad Left':'Styrkors vänster','DPad Right':'Styrkors höger',
 'Left Stick Up':'Vänster styrspak upp','Left Stick Left':'Vänster styrspak vänster','Left Stick Right':'Vänster styrspak höger','Left Stick Down':'Vänster styrspak ned',
 'Left Trigger':'Vänster avtryckare','Right Stick Up':'Höger styrspak upp','Right Stick Left':'Höger styrspak vänster','Right Stick Right':'Höger styrspak höger','Right Stick Down':'Höger styrspak ned','Right Trigger':'Höger avtryckare',
 'Left Stick Axis X':'Vänster styrspaks X-axel','Left Stick Axis Y':'Vänster styrspaks Y-axel','Right Stick Axis X':'Höger styrspaks X-axel','Right Stick Axis Y':'Höger styrspaks Y-axel',
 'Left Trigger Axis':'Vänster avtryckares axel','Right Trigger Axis':'Höger avtryckares axel',
 'Input Mapping':'Inmatningsmappning','Emulated Input':'Emulerad inmatning','Host Input':'Värdens inmatning','Press a key to rebind':'Tryck på en tangent för att ändra bindningen','Invalid':'Ogiltig',
}
po=Path('po/sv.po');p=polib.pofile(str(po));existing={e.msgid:e for e in p if not e.obsolete}
with po.open('a') as out:
 for k,v in translations.items():
  if k in existing:
   print('Existing',k,repr(existing[k].msgstr));continue
  out.write('\n'+str(polib.POEntry(msgid=k,msgstr=v,occurrences=[('ui/xui/main-menu.cc','')]))+'\n')
