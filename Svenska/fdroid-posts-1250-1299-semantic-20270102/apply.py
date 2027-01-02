from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1253: [('förbättrar cachelagringen för att minska dataanvändningen, ökar synkroniseringshastigheten, lägger till en förenklad kinesisk översättning och innehåller några mindre rättningar', 'förbättrar cachelagringen för att minska dataanvändningen och gör synkroniseringen snabbare. Den lägger också till en översättning till förenklad kinesiska och innehåller några mindre rättningar')], 1258: [('en ny platsrad', 'en ny rad för plats')], 1260: [('utbytbara transporter', 'utbytbara transportmekanismer')], 1287: [('visning av vem som delat vidare eller favoritmarkerat ett inlägg', 'visning av vilka som delat vidare eller favoritmarkerat ett inlägg')], 1290: [('Kontakterna följer en struktur som liknar samtalsloggens med åtgärder på vardera sidan om kontakten.', 'Kontaktvyn har nu en struktur som liknar samtalsloggens, med åtgärder på vardera sidan om kontakten.')], 1293: [('en kraschfix och bättre positionsbestämning när en inspelning startar', 'en rättning för en krasch och bättre positionsbestämning när en spårning startar')], 1299: [('en mycket enkel rankningsalgoritm', 'en mycket enkel algoritm för rangordning')]}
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
