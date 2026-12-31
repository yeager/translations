import sys,pathlib,json,polib,time
r=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE,download
data=download('pypa','warehouse')
(r/'readback.po').write_bytes(data)
p=polib.pofile(data.decode())
changes=json.loads((r/'change.json').read_text())
results=[]
for x in changes:
 matches=[e for e in p if not e.obsolete and e.msgid==x['source'] and e.msgctxt==x['context']]
 assert len(matches)==1
 results.append({'source':x['source'],'verified':matches[0].msgstr==x['after'],'actual':matches[0].msgstr})
for item,n in zip(results[1:],[214753431,214753890]):
 q=session.get(BASE+f'/api/units/{n}/',timeout=90);q.raise_for_status()
 u=q.json()
 assert u['source']==[item['source']]
 item['state']=u['state'];item['unit_id']=n
 item['reason']='read-only' if u['state']==100 else 'unconfirmed'
(r/'result.json').write_text(json.dumps({'readback':results},ensure_ascii=False,indent=2)+'\n')
print([(x['source'][:55],x['verified'],x.get('reason')) for x in results])
