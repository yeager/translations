from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1406: [('med felrättningar och små förbättringar', 'med felrättningar och små förbättringar:')], 1407: [('Rättade omnämnanden i gruppchattar när smeknamnet slutar med en punkt, behörighetsfrågor efter direktdelning, CVE-2018-18467, omsändning av filer som inte skickats i gruppchattar och diverse fel för Android 9.', 'Rättade fel med omnämnanden i gruppchattar när smeknamnet slutar med en punkt, behörighetsfrågor efter direktdelning, CVE-2018-18467 och omsändning av filer som inte skickats i gruppchattar, samt diverse fel för Android 9.')], 1408: [('bokmärkta kontakters smeknamn', 'smeknamn i bokmärken')], 1414: [('frånkopplade tjänster', 'tjänster utan internetanslutning')], 1420: [('enkelt installera det', 'enkelt installera den')], 1426: [('datautbyte i närheten och utan nätanslutning', 'datautbyte mellan enheter i närheten och utan nätanslutning')], 1430: [('i **[Suntimes](https://f-droid.org/packages/com.forrestguice.suntimeswidget/)** 0.9.0', 'i **[Suntimes](https://f-droid.org/packages/com.forrestguice.suntimeswidget/)** v0.9.0')], 1441: [('med följande ändringar', 'med följande ändringar:')], 1446: [('[vägtyp]', '[typ av körväg (tracktype)]')], 1447: [('från 1.39.0 till 1.41.2', 'från 1.39.0 till 1.41.2:')], 1449: [('hålla ned fliken', 'hålla fingret på fliken')]}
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
