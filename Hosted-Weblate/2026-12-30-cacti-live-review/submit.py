"""Submit only reviewed units whose source and target still match the snapshot."""
import json,sys,pathlib,subprocess,tempfile,concurrent.futures,collections
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'cacti-sv'))
from credential import get_token
from corrections import FIX
cfg='header = "Authorization: Token '+get_token()+'"\nheader = "Accept: application/json"\n'
snapshot=json.loads((root/'live-checks.json').read_text())
idx={u['id']:u for v in snapshot.values() for u in v['units']}
def call(id,payload=None):
 args=['curl','-fsS','--max-time','60','--config','-']
 with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8') as f:
  if payload is not None:
   json.dump(payload,f,ensure_ascii=False);f.flush()
   args+=['-X','PATCH','-H','Content-Type: application/json','--data-binary','@'+f.name]
  p=subprocess.run(args+[f'https://translate.cacti.net/api/units/{id}/'],input=cfg,text=True,capture_output=True,check=True)
  return json.loads(p.stdout)
def work(item):
 id,value=item;target=value if isinstance(value,list) else [value]
 try:
  cur=call(id);old=idx[id]
  if cur['source']!=old['source']:return {'id':id,'result':'source-changed'}
  if cur['target']==target:return {'id':id,'result':'already-correct'}
  if cur['target']!=old['target'] or cur['state']!=old['state']:return {'id':id,'result':'changed-since-review'}
  call(id,{'target':target,'state':20})
  back=call(id)
  return {'id':id,'result':'verified' if back['target']==target and back['state']==20 else 'readback-mismatch'}
 except Exception as e:return {'id':id,'result':type(e).__name__}
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(work,FIX.items()))
 (root/'receipts.json').write_text(json.dumps(results,indent=2)+'\n')
 print(dict(collections.Counter(r['result'] for r in results)))
