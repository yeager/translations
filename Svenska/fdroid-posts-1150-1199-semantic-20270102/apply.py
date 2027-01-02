from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1153: [('WebSockets med protokollet wss för strömningsadressen', 'WebSockets med wss i strömningsadressen')], 1160: [('7 Youtubers', '7 Youtube-profiler')], 1161: [('val av egen ikon från lagringen', 'val av en egen ikon från enhetens lagring')], 1166: [('rättningar av den allmänna översta raden i terminalläget och av långt knapptryck', 'rättningar för den gemensamma översta tangentraden i terminalläget och för långa knapptryck')], 1185: [('återskapas och därmed kasseras vid behov', 'återskapas vid behov och därför kan tas bort när den inte används')], 1187: [('den som F-Droid-appen ursprungligen förgrenades från', 'den app som F-Droid-appen ursprungligen byggde vidare på')], 1188: [('Läs hela berättelsen', 'Läs hela artikeln')], 1198: [('slumpmässig eller smart blandning av kön', 'sortering av kön med slumpmässig eller smart blandning')]}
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
