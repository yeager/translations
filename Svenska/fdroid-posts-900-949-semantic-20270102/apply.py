from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={905: [('har F-Droid-projektet fått två virtuella maskiner donerade', 'har F-Droid-projektet fått två virtuella maskiner i gåva')], 909: [('Vi fick två stora virtuella maskiner donerade av', 'Vi fick två stora virtuella maskiner i gåva av')], 922: [('en nedbantad version', 'en avskalad version'), ('några mindre saker tas bort', 'några mindre funktioner tas bort')], 937: [('beskära inzoomningsbara detaljer', 'beskära detaljer som går att zooma in på')], 946: [('en virtuell mapp för populära och senaste filer', 'en virtuell mapp för populära och nyligen använda filer')], 949: [('dra och släppa för att stänga popup- eller bild-i-bild-läget', 'stänga popup- eller bild-i-bild-läget genom att dra och släppa')]}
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
