from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1303: [('sorgliga känslor', 'känslor av sorg')], 1308: [('intressanta platser', 'intressanta platser')], 1311: [('Visare för OpenTopoMap', 'Kartvisare för OpenTopoMap')], 1315: [('en mycket liten musikspelare', 'en resurssnål musikspelare')], 1318: [('En märkbar uppdatering även för', 'En uppmärksammad uppdatering även för'), ('förbättringar av bygget', 'förbättringar av byggprocessen')], 1320: [('rättar layouten på mycket små och stora skärmar och uppdateringsknappen', 'rättar layouten på mycket små och mycket stora skärmar samt uppdateringsknappen'), ('en animering när bilder läses in', 'en animering för bildinläsning')], 1326: [('Bygga Android-SDK som fri programvara', 'Att bygga Android-SDK som fri programvara')], 1330: [('VM-avbilden', 'VM-avbildningen'), ('hämta NDK-versioner som saknas när de behövs', 'vid behov hämta de NDK-versioner som saknas')], 1336: [('drastiskt mindre ledig tid', 'mycket mindre ledig tid')], 1338: [('en fullfjädrad webbapp med många unika och inbyggda funktioner', 'ett fullfungerande webbskal med många unika och inbyggda funktioner')], 1346: [('en webbläsare för Arch Linux-paket', 'en app för att bläddra bland Arch Linux-paket')], 1347: [('En till Pro-version', 'Ytterligare en Pro-version')]}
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
