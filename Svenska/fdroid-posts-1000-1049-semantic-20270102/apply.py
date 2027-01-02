from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1001: [('F-Droid-sweatshirtar', 'F-Droid-sweatshirts'), ('de t-shirts', 'de T-tröjor')], 1008: [('ny identifiering av medier för AutoUpload', 'ny medieidentifiering för AutoUpload')], 1009: [('och använda näringsämnet fibrer samt sätta mål för mättat fett och fibrer', 'samt aktivera stöd för fiberinnehåll och sätta mål för mättat fett och fibrer')], 1011: [('en Raspberry Pi-dator som körs', 'en Raspberry Pi-dator i drift')], 1025: [('i vyn Appdetaljer', 'i vyn med appinformation')], 1029: [('en klickbar lista över APK-filer på HTML-indexsidan för utbyte', 'en klickbar lista över APK-filer på HTML-indexsidan för närhetsutbyte')], 1032: [('https://www.wikipedia.or)', 'https://www.wikipedia.org)')], 1044: [('Väck telefonen genom att vinka över närhetssensorn så att skärmen slås på.', 'Vinka över närhetssensorn för att väcka telefonen och slå på skärmen.')]}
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
