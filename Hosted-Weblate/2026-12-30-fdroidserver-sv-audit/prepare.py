import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
out=polib.POFile();out.metadata=live.metadata
delta=[]
for i in [336,362]:
 e=live[i]
 before=dict(e.msgstr_plural) if e.msgid_plural else e.msgstr
 if i==336:e.msgstr='Uppdatera och cachelagra genomsökarregler och signaturer från nätverket'
 else:e.msgstr_plural={0:'Genomsökaren hittade {} problem',1:'Genomsökaren hittade {} problem'}
 after=dict(e.msgstr_plural) if e.msgid_plural else e.msgstr
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':before,'after':after})
 out.append(e)
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(t for e in out for t in (e.msgstr_plural.values() if e.msgid_plural else [e.msgstr]))+'\n')
