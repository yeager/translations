from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={
87:[('vyn Appdetaljer','vyn med appinformation')],
94:[('hjälpa dem integrera F-Droid som inbyggd standardbutik','hjälpa dem att integrera F-Droid som standardbutik direkt i ROM:en')],
96:[('De finns redan på många språk.','Delarna har redan översatts till många språk.')],
105:[('publicera egna, fjärrlagrade förråd','publicera egna förråd på en server')],
107:[('Android som en helt fri programvaruplattform','Android som en komplett plattform för fri programvara')],
118:[('Lär dig hur du gör för din app genom att läsa','Läs om hur du ställer in detta för din app i')],
124:[('lägga till Janus-identifiering i F-Droids Android-klient','lägga till stöd för att upptäcka Janus i F-Droids Android-klient')],
}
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
