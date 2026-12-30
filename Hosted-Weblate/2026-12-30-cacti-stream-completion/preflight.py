"""Reconcile reviewed Cacti translations against live Weblate units."""
import json, pathlib, sys, urllib.request, urllib.parse, urllib.error
root=pathlib.Path(__file__).resolve().parent
suffix=sys.argv[1] if len(sys.argv)>1 else '000'
base=root.parent
sys.path.insert(0,str(base/'cacti-sv'))
from credential import get_token
token=get_token()
def api(path, payload=None):
    url=path if path.startswith('https://translate.cacti.net/') else 'https://translate.cacti.net'+path
    import subprocess, tempfile
    cfg='header = "Authorization: Token '+token+'"\nheader = "Accept: application/json"\n'
    args=['curl','-fsS','--max-time','45','--config','-']
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8') as f:
        if payload is not None:
            json.dump(payload,f,ensure_ascii=False); f.flush()
            args+=['-X','PATCH','-H','Content-Type: application/json','--data-binary','@'+f.name]
        result=subprocess.run(args+[url],input=cfg,text=True,capture_output=True,check=True)
        return json.loads(result.stdout)

rows=json.loads((root/f'changes-{suffix}.json').read_text())
units={}
path='/api/translations/cacti/stream/sv/units/?page_size=100'
while path:
    page=api(path)
    for u in page['results']: units.setdefault(tuple(u['source']),[]).append(u)
    path=page.get('next')
results=[]
for r in rows:
    record=dict(r)
    found=units.get(tuple(r['source']),[])
    if r.get('context'): found=[u for u in found if u.get('context')==r['context']]
    if len(found)!=1: record['result']='missing-or-ambiguous'
    else:
        u=found[0]
        record.update(id=u['id'],live_target=u['target'],live_state=u['state'])
        if u['target']==r['after'] and u['state']>=20: record['result']='already-correct'
        elif u['target']!=r['before'] or u['state'] not in (0,10): record['result']='changed-or-unreviewed'
        else: record['result']='ready'
    results.append(record)
(root/f'preflight-{suffix}.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
import collections
print(dict(collections.Counter(r['result'] for r in results)))
