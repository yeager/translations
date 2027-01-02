from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={606: [('misstag i arkiveringsreglerna', 'misstag i arkiveringspolicyn')], 608: [('En uppdatering alldeles nyss gjorde dock det.', 'Den senaste uppdateringen innehöll dock nya byggen.')], 610: [('verkar antalet växa stadigt och organiskt', 'verkar antalet växa stadigt på naturlig väg')], 626: [('Anpassa din biorytm till solen', 'Anpassa din dygnsrytm till solen')], 635: [('med [för många ändringar för att lista]', 'med [för många ändringar för att räkna upp dem]')], 641: [('Helskärmsinställningen delades upp i tre alternativ, volyminställningen respekteras och funktionen ”stäng av skärmen” togs bort', 'Helskärmsinställningen delades upp i tre alternativ, appen följer nu volyminställningen och funktionen ”stäng av skärmen” togs bort'), ('Det rättas i 1.5.1', 'Felet har rättats i 1.5.1')], 647: [('visar utbyte via USB- och SD-kort', 'visar filutbyte via USB-minnen och SD-kort'), ('Bland apparna har Tutanota kommit in', 'Bland apparna har Tutanota kommit med')], 649: [('tog in **[@Bubu](https://forum.f-droid.org/u/Bubu)**s FOSS-byggvariant', 'tog in FOSS-byggvarianten från **[@Bubu](https://forum.f-droid.org/u/Bubu)**')]}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,repls in fix.items():
 e=po[i];old=e.msgstr
 for a,b in repls:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(index=i,source=e.msgid,context=e.msgctxt,before=old,after=e.msgstr))
 focus.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
fd,tmp=tempfile.mkstemp(dir=dest.parent)
with os.fdopen(fd,'w') as f:f.write(str(po))
os.chmod(tmp,dest.stat().st_mode & 0o777);os.replace(tmp,dest)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
