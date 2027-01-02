from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={500: [('Spela gokartracing med Tux och hans vänner', 'Kör gokart med Tux och hans vänner')], 507: [('fick en större version', 'fick en större uppdatering')], 518: [('Arbetet är till 80 % klart och mer än 50 % har redan slagits samman.', 'Arbetet är till 80 % klart och mer än 50 % har redan slagits samman med huvudgrenen.')], 538: [('Den nya kartan har en mer framträdande plats, den aktuella positionen används som standard och reseöversikten visar en varningsikon om något är fel.', 'Den nya kartan får större utrymme. Appen använder den aktuella positionen som standard och reseöversikten visar en varningsikon om något är fel.')], 539: [('Version 0.19.0 är snabbare genom att databaslås inte längre behövs, innehåller många uppdaterade översättningar och visar inte längre utkast två gånger.', 'Version 0.19.0 är snabbare eftersom databaslås inte längre behövs. Den innehåller också många uppdaterade översättningar och visar inte längre utkast två gånger.')], 544: [('Menyn döljs nu automatiskt och har fått ett förbättrat utseende, animerade övergångar och mycket mer, inklusive felrättningar.', 'Menyn döljs nu automatiskt och har fått ett förbättrat utseende. Versionen innehåller också animerade övergångar, felrättningar och mycket annat.')]}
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
