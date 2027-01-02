from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={652: [('förhoppningsvis rättat det inför 3.1', 'förhoppningsvis rättat problemen inför 3.1')], 655: [('tar de gärna emot dina synpunkter', 'tar skribenten gärna emot dina synpunkter')], 657: [('snygg minimalistisk design', 'en snygg, minimalistisk design')], 672: [('har släppt en ny huvudversion, 4.0', 'har fått en ny huvudversion, 4.0')], 677: [('lägger till conveying och priority till riktningsberoende nycklar', 'lägger till `conveying` och `priority` till riktningsberoende nycklar')], 688: [('med allt som behövs för att skapa en appbutik', 'med allt som behövs för att skapa och driva en appbutik')], 690: [('sprida ordet om F-Droid', 'sprida kunskap om F-Droid')]}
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
