from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={866: [('Det här är problem som tekniskt sett inte är fel, men som saknar relevans i det sammanhang där F-Droid använder koden.', 'De här problemen är tekniskt sett inga fel och saknar relevans för hur F-Droid använder koden.')], 884: [('Om du har missat det är', 'För dig som har missat det kan vi berätta att')], 886: [('För dig som är nyfiken på den _första_ säkerhetsgranskningen, som gjordes 2015, ser [det här inlägget]({% post_url 2018-01-20-upcoming-security-audit %}) tillbaka på den.', '[Det här inlägget]({% post_url 2018-01-20-upcoming-security-audit %}) ser tillbaka på den _första_ säkerhetsgranskningen från 2015 för dig som är nyfiken.')], 888: [('med en nästlad byggserver inuti', 'med en nästlad byggserver')], 890: [('Aktivera alla aviseringar för kompatibla Fitbit-enheter', 'Aktivera alla aviseringar på kompatibla Fitbit-enheter')], 892: [('Den här veckan uppdaterades **24** appar, den klart lugnaste veckan sedan TWIF började.', 'Den här veckan uppdaterades **24** appar. Det är med stor marginal den lugnaste veckan sedan TWIF började.')], 897: [('GIF-filer kan importeras från Android-tangentbordet och instanser kan följas från profiler.', 'Du kan importera GIF-filer från Android-tangentbordet och följa instanser från profiler.')], 898: [('automatisk escapning av smeknamnsomnämnanden som börjar med snedstreck', 'automatisk escape-hantering av omnämnanden med smeknamn som börjar med snedstreck')]}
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
