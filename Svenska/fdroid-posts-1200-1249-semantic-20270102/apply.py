from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1203: [('Youtube-klienten', 'YouTube-klienten'), ('från Youtube', 'från YouTube')], 1208: [('från Youtube', 'från YouTube'), ('bläddra på Youtube', 'bläddra på YouTube')], 1210: [('reaktioner kan nu använda egna emojier', 'du kan nu reagera med egna emojier')], 1230: [('på den öppna versionen', 'i den öppna versionen')], 1237: [('en komplett Matrix-installation av företagsklass', 'en komplett Matrix-installation för företagsbruk')], 1248: [('öppna det i en lokal app', 'öppna den i en lokal app')]}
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
