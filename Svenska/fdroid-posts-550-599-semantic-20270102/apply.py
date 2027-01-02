from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={559: [('reproducerbara byggen sitter fortfarande fast', 'arbetet med reproducerbara byggen har fortfarande fastnat')], 566: [('Tunn klient för Deluges torrentbakgrundstjänst', 'Lättviktig klient för Deluges torrenttjänst')], 579: [('I det här numret släpper vi F-Droid 1.3, bygger Briar reproducerbart och har nu F-Droid-tröjor att köpa.', 'I det här numret berättar vi om släppet av F-Droid 1.3, reproducerbara byggen av Briar och F-Droid-tröjorna som nu finns att köpa.')], 588: [('versionsmeddelande', 'meddelande om lanseringen')], 591: [('släppte version 2.3 med en italiensk översättning och andra uppdaterade översättningar, bättre minnesanvändning vid bilduppladdning samt andra mindre förbättringar och rättningar.', 'släppte version 2.3. Den innehåller en italiensk översättning, uppdaterade översättningar till andra språk, effektivare minnesanvändning vid bilduppladdning samt andra mindre förbättringar och rättningar.')], 598: [('bättre skalbarhet med mindre minnes- och batteriförbrukning samt kortare tid i nätverket samt förbättringar av gränssnittet', 'bättre skalbarhet med lägre minnes- och batteriförbrukning och mindre nätverksanvändning samt förbättringar av gränssnittet')]}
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
