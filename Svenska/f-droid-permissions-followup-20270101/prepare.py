from pathlib import Path
import sys,json,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
rows=json.loads((p.parent/'swedish-weblate-inventory-20270101/suggestions.json').read_text())
fixes={
37:'Tillåter att appen anger önskade mått för systemets bakgrundsbild.',
51:'Starta förgrundstjänster från bakgrunden',
}
raw=session.get(BASE+'/api/translations/f-droid/website/sv/file/',timeout=90)
raw.raise_for_status()
(p/'website.original').write_bytes(raw.content)
s=raw.text
changes=[]
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,new in fixes.items():
 u=rows[i]
 live=session.get(BASE+f"/api/units/{u['id']}/",timeout=30);live.raise_for_status();j=live.json()
 assert j['source']==u['source'] and j['target']==u['target']
 old=u['target'][0]
 a=json.dumps(old,ensure_ascii=False);b=json.dumps(new,ensure_ascii=False)
 assert s.count(a)==1,(i,s.count(a))
 s=s.replace(a,b,1)
 changes.append({'component':'website','id':u['id'],'source':u['source'][0],'old':old,'new':new})
 po.append(polib.POEntry(msgctxt=str(u['id']),msgid=u['source'][0],msgstr=new))
assert json.loads(s)!=json.loads(raw.content)
(p/'website.submitted').write_text(s)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(fixes.values())+'\n')
print('Prepared',len(changes))
