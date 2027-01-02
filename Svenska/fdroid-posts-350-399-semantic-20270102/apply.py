from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={352: [('För den som inte redan har hört det har', 'Om du inte redan har hört det har')], 370: [('Uppdateringen rättar också krascher och flera mindre problem.', 'Uppdateringen rättar också fel som orsakade krascher och flera mindre problem.')], 375: [('Vi verkar ha automatiskt hämtat en förhandsversion som kraschar när databasen öppnas.', 'Vi verkar ha hämtat en förhandsversion automatiskt. Den kraschar när databasen öppnas.')], 389: [('Mycket liten musikspelare', 'Mycket avskalad musikspelare')], 398: [('mot hamburgare och pizza', 'mot bilder av hamburgare och pizza')]}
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
