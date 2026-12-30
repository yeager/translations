"""Reconcile reviewed Cacti translations against live Weblate units."""
import json, pathlib, sys, urllib.request, urllib.parse, urllib.error
root=pathlib.Path(__file__).resolve().parent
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

rows=[r for d in ('cacti-semantic-audit','cacti-status-language') for r in json.loads((base/d/'changes.json').read_text())]
apply='--apply' in sys.argv
results=[]
if apply:
    rows=json.loads((root/'preflight.json').read_text())
for r in rows:
    record=dict(r)
    try:
        if apply:
            if r.get('result')!='ready':
                results.append(record); continue
            u=api('/api/units/'+str(r['id'])+'/')
            matches=[u] if u['source']==[r['source']] else []
        else:
            q='source:"'+r['source'][:45].replace('"','')+'"'
            path='/api/translations/cacti/'+r['component']+'/sv/units/?'+urllib.parse.urlencode({'q':q,'page_size':100})
            matches=[]
            for _ in range(20):
                page=api(path)
                matches.extend(u for u in page['results'] if u['source']==[r['source']])
                path=page.get('next')
                if not path: break
            else: raise ValueError('pagination-limit')
        if len(matches)!=1:
            record['result']='missing-or-ambiguous'
        else:
            u=matches[0]
            record.update(id=u['id'],live_target=u['target'],live_state=u['state'])
            if u['target']==[r['after']]: record['result']='already-correct'
            elif u['target']!=[r['before']] or u['state']!=20: record['result']='changed-or-unreviewed'
            elif not apply: record['result']='ready'
            else:
                api('/api/units/'+str(u['id'])+'/',{'target':[r['after']],'state':20})
                back=api('/api/units/'+str(u['id'])+'/')
                record['result']='verified' if back['target']==[r['after']] and back['state']==20 else 'readback-mismatch'
    except (OSError,ValueError,KeyError,__import__("subprocess").SubprocessError) as e:
        record['result']='error'; record['error_type']=type(e).__name__
    results.append(record)
    print(r['component'],record['result'],flush=True)
(root/('receipts.json' if apply else 'preflight.json')).write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
