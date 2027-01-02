from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={
24:[('lokala grupper','språkgrupper'),('en [tysk grupp]','en [tysk språkgrupp]')],
25:[('en egen lokal grupp','en egen språkgrupp')],
46:[('Tredjepartsbutiker skrapar andra appbutiker efter APK-filer','Appbutiker från tredje part hämtar APK-filer genom att skrapa innehållet i andra appbutiker')],
53:[('det fördefinierade appförrådet som utvecklaren har skapat','det hårdkodade appförrådet som utvecklaren har angett')],
56:[('Så för F-Droid appar till Kuba','Så hjälper F-Droid till att sprida appar på Kuba')],
60:[('den lilla mängd dyr bandbredd de har','den knappa och dyra bandbredd de har')],
61:[('För att skilja sig från den hårda konkurrensen','För att sticka ut i den hårda konkurrensen')],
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
