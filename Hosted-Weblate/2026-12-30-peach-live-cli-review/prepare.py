import json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile('/tmp/peach-dev-live.po')
units={e.msgctxt:e for e in live if e.msgctxt}
sv=json.load(open('/tmp/peach-dev-live-sv.json'))
spec=[('issue_intake','type <typ>','type <type>'),('issue_intake','reopen <typ>','reopen <type>'),('check_public_text','peach-public-text: <skäl>','peach-public-text: <reason>')]
rows={}
for group,old,new in spec:
 key=group+'.description'
 e=units[key];before=rows.get(key,{}).get('after',e.msgstr)
 assert before==sv[group]['description'] if key not in rows else True
 assert before.count(old)==1,(key,old)
 rows[key]={'key':key,'before':e.msgstr,'after':before.replace(old,new),'source':e.msgid}
out=polib.POFile();out.metadata=live.metadata
qa=polib.POFile();qa.metadata=live.metadata
for k,d in rows.items():
 out.append(polib.POEntry(msgctxt=k,msgid=d['source'],msgstr=d['after']))
 qa.append(polib.POEntry(msgctxt=k,msgid=d['before'],msgstr=d['after']))
out.save(str(p/'dev.po'));qa.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(list(rows.values()),ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(d['after'] for d in rows.values())+'\n')
