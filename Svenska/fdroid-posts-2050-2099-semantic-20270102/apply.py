from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={2051: [('för bättre robusthet och respons', 'för ökad stabilitet och snabbare respons'), ('följa Material-design bättre', 'följa riktlinjerna för Material Design bättre')], 2052: [('med följande förbättringar', 'med följande förbättringar:')], 2057: [('Redigeringsvyn', 'Skrivvyn')], 2062: [('klippa ut, kopiera, flytta och arkivera flera anteckningar samtidigt','klippa ut, kopiera, flytta och byta anteckningsbok för flera anteckningar samtidigt')], 2066: [('med följande ändringar', 'med följande ändringar:')], 2073: [('en räknare för det totala antalet vid avsnittet med olästa artiklar', 'en räknare vid avsnittet med olästa artiklar som visar det totala antalet')], 2078: [('det senaste avsnitt som markerats som sett', 'det senast sedda avsnittet enligt markeringen')], 2086: [('databasuppdateringsfel', 'fel vid databasuppdatering')], 2087: [('en ny åtgärd kallad PlayMediaOperationPlugin och andra förbättringar', 'en ny åtgärd, PlayMediaOperationPlugin, och andra förbättringar')], 2097: [('Då ser åtkomstloggens data ut så här', 'Då ser uppgifterna i åtkomstloggen ut så här:')]}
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
