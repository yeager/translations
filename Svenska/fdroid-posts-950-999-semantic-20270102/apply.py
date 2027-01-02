from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={950: [('hos Youtube', 'hos YouTube')], 951: [('och rättar en krasch vid start med kartor som inte använder latinska tecken', 'och rätta en krasch vid start med kartor som inte använder latinska tecken')], 954: [('Sista tid för nästa TWIF', 'Sista tidpunkt för bidrag till nästa TWIF')], 963: [('Vagrant är vänliga nog att stå för värdskapet', 'Vagrant står vänligt nog för värdskapet')], 979: [('med ett fingertippstryck', 'med ett tryck på skärmen')], 988: [('direkt, kontextmedveten', 'direkt, en lista över populära filer, en virtuell mapp för populära och senast använda filer, kontextmedveten')]}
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
