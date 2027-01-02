from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={704: [('** OpenFool är ett kortspel med fri och öppen källkod för Fool (Durak), för datorer och Android.', '** är en fri implementation av kortspelet Fool (Durak) med öppen källkod för datorer och Android.')], 717: [('Det rättar en krasch', 'Uppdateringen rättar en krasch')], 718: [('ger ny frivillig anonym datadelning', 'ger möjlighet att frivilligt dela data anonymt')], 723: [('och tacka för de senaste 17 TWIF-numren', 'och tacka för att ha skrivit de senaste 17 TWIF-numren')], 745: [('en fristående torrentklient för Android, släppte version 1.8', 'en fristående torrentklient för Android, fick version 1.8')], 746: [('har nu följande.', 'har nu följande nyheter:')]}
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
