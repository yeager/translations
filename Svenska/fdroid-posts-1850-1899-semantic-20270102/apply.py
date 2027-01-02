from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1850: [('blockerar enkla försök att stänga appen', 'hindrar att appen stängs av misstag')], 1854: [('förbättrad lokalisering i F-Droids förråd', 'lokaliseringsförbättringar i F-Droids förråd')], 1856: [('Som del av Linguine-bidraget', 'Som en del av Linguine-bidraget')], 1862: [('**[@Izzy](https://forum.f-droid.org/u/izzy)**s tredje F-Droid-artikel', 'den tredje F-Droid-artikeln av **[@Izzy](https://forum.f-droid.org/u/izzy)**'), ('ta en titt på', 'ta en titt på följande:')], 1869: [('är en säker och end-to-end-krypterad synkronisering av personlig information', 'synkroniserar personlig information säkert med totalsträckskryptering')], 1877: [('om du närmar dig eller avlägsnar dig från viktmålet', 'om din vikt närmar sig eller avlägsnar sig från målet')], 1880: [('Begär åtkomst till exakt plats', 'Begär åtkomst till exakt platsinformation')], 1884: [('vyn för kanal- och flödeshantering', 'vyn för hantering av kanaler och flöden')], 1885: [('versionsanteckningarna', 'versionsinformationen')], 1894: [('musikspelare med Material-design', 'musikspelare med Material Design')], 1898: [('en begäran om användarrecension', 'en uppmaning till användare att recensera appen')]}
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
