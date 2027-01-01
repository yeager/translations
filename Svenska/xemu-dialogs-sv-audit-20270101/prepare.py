from pathlib import Path
import polib
files={}
def edit(path,old,new,count=1):
 p=Path(path);s=p.read_text();assert s.count(old)==count,(path,old,s.count(old));p.write_text(s.replace(old,new))
f='ui/xui/update.cc'
for k in ['An error has occured. Try again.','Checking for update...','Downloading update...','Update successful! Restart to launch updated version of xemu.','Update availability unknown.','This version of xemu is up to date.','An updated version of xemu is available!']:
 edit(f,'"'+k+'"','N_("'+k+'")')
edit(f,'available_msg[updater.get_update_availability()]','_(available_msg[updater.get_update_availability()])')
edit(f,'status_msg[updater.get_status()]','_(status_msg[updater.get_status()])')
edit(f,'SmallButton("Release notes...")','SmallButton(_("Release notes..."))')
edit('ui/xui/github-issue.cc','MenuItem("Report GitHub Title Issue...",','MenuItem(_("Report GitHub Title Issue..."),')
for f,k in [('ui/xui/notifications.cc','Error'),('ui/xui/snapshot-manager.cc','DVD Drive Image')]:
 edit(f,'OpenPopup("'+k+'")','OpenPopup(_("'+k+'"))')
 edit(f,'BeginPopupModal("'+k+'",','BeginPopupModal(_("'+k+'"),')
pairs={
 'An error has occured. Try again.':'Ett fel uppstod. Försök igen.',
 'Checking for update...':'Söker efter uppdateringar...',
 'Downloading update...':'Hämtar uppdateringen...',
 'Update successful! Restart to launch updated version of xemu.':'Uppdateringen lyckades! Starta om för att öppna den uppdaterade versionen av xemu.',
 'Update availability unknown.':'Det är okänt om en uppdatering finns.',
 'This version of xemu is up to date.':'Den här versionen av xemu är aktuell.',
 'An updated version of xemu is available!':'En nyare version av xemu är tillgänglig!',
 'Release notes...':'Versionsinformation...',
 'Report GitHub Title Issue...':'Rapportera ett problem med speltiteln på GitHub...',
 'Error':'Fel','DVD Drive Image':'DVD-enhetens skivavbild',
}
p=Path('po/sv.po');old=polib.pofile(str(p))
with p.open('a') as out:
 for k,v in pairs.items():
  e=old.find(k)
  if e is not None:
   print('Existing',k,repr(e.msgstr));continue
  out.write('\n'+str(polib.POEntry(msgid=k,msgstr=v,occurrences=[('ui/xui/update.cc','')]))+'\n')
p.write_bytes(p.read_bytes().rstrip(b'\n')+b'\n')
