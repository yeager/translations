from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
172:('skydda gemenskapsdriven innovation','skydda innovation som drivs av gemenskapen'),
298:'Är du säker på att du vill tillåta att %1$s utlöser destruktiva åtgärder med panikknappen?',
324:('Du kan lägga till egna speglar på samma sätt som vanliga förråd.','Egna speglar kan läggas till på samma sätt som ett vanligt förråd.'),
396:'Ge behörigheten Bluetooth eller Enheter i närheten!',
451:('gå över från Privileged Extension','byta från Privileged Extension'),
465:('behörighet för ”okända källor”','behörighet att ”installera okända appar”'),
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,v in fix.items():
 e=p[i];assert e.msgstr and not e.msgid_plural
 if isinstance(v,tuple):
  assert v[0] in e.msgstr;v=e.msgstr.replace(*v)
 changes.append({'source':e.msgid,'before':e.msgstr,'after':v})
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
