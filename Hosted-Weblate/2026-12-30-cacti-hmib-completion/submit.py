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

rows=json.loads((root/f'preflight-{suffix}.json').read_text())
results=[]
for r in rows:
    record=dict(r)
    if r['result']=='ready':
        try:
            path='/api/units/'+str(r['id'])+'/'
            u=api(path)
            if u['source']!=r['source'] or u['target']!=r['before'] or u['state']!=r['live_state']:
                record['result']='changed-since-preflight'
            else:
                api(path,{'target':r['after'],'state':20})
                back=api(path)
                record['result']='verified' if back['source']==r['source'] and back['target']==r['after'] and back['state']==20 else 'readback-mismatch'
        except (OSError,ValueError,KeyError,__import__('subprocess').SubprocessError) as e:
            record['result']='error'; record['error_type']=type(e).__name__
    results.append(record)
(root/f'receipts-{suffix}.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print([(r['source'][0][:24],r['result']) for r in results])
