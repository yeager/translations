from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
'Touch to view details and allow others to swap your apps.':'Tryck för att visa detaljer och låta andra utbyta appar med dig.',
'Actions to be taken in case of emergency':'Åtgärder som ska vidtas i nödfall',
'Destructive actions':'Destruktiva åtgärder',
'App will hide itself':'Appen kommer att dölja sig själv',
'Repository':'Förråd',
}
changes=[]
for e in p:
 if e.msgid.startswith('In a panic event, this will show the Calculator icon and name'):
  new='Vid en paniksituation visas namnet och ikonen för Kalkylator för den här appen på startskärmen och i appmenyn. Använd inställningarna för appikoner för att återställa standardikonen och standardnamnet.\n\nObs! Aviseringar använder alltid standardikonen och standardnamnet.'
 elif e.msgid in fix:new=fix[e.msgid]
 else:continue
 if e.msgstr!=new:
  changes.append({'source':e.msgid,'before':e.msgstr,'after':new})
  e.msgstr=new
p.save(str(r/'submitted.po'))
f=polib.POFile();f.metadata=p.metadata
for e in p:
 if any(c['source']==e.msgid for c in changes):f.append(e)
f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
