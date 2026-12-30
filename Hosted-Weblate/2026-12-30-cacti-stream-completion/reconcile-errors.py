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

rows=json.loads((root/'receipts-000.json').read_text())
for r in rows:
    if r['result']!='error':continue
    try:
        path='/api/units/'+str(r['id'])+'/'
        u=api(path)
        if u['source']!=r['source']:r['result']='source-changed'
        elif u['target']==r['after'] and u['state']==20:r['result']='verified-after-error'
        elif u['target']==r['before'] and u['state']==r['live_state']:
            api(path,{'target':r['after'],'state':20})
            back=api(path)
            r['result']='verified-after-retry' if back['source']==r['source'] and back['target']==r['after'] and back['state']==20 else 'readback-mismatch'
        else:r['result']='changed-since-preflight'
    except (OSError,ValueError,KeyError,__import__('subprocess').SubprocessError) as e:
        r['result']='retry-error';r['error_type']=type(e).__name__
(root/'receipts-000-reconciled.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
import collections
print(dict(collections.Counter(r['result'] for r in rows)))
