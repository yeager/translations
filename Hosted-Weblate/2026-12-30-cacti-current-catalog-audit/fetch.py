import concurrent.futures, json, pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'cacti-sv'))
from credential import get_token
cfg='header = "Authorization: Token '+get_token()+'"\n'
names=json.loads((root.parent/'cacti-sv/components.json').read_text())
def fetch(name):
 p=subprocess.run(['curl','-fsS','--retry','2','--max-time','90','--config','-',f'https://translate.cacti.net/api/translations/cacti/{name}/sv/file/'],input=cfg.encode(),capture_output=True)
 if p.returncode:return {'component':name,'error':p.returncode}
 data=p.stdout
 if b'msgid ""' not in data[:4096]:return {'component':name,'error':'unexpected-format'}
 import hashlib
 (root/'catalogs'/f'{name}.po').write_bytes(data)
 return {'component':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(fetch,names))
(root/'fetch-results.json').write_text(json.dumps(results,indent=2)+'\n')
print('Downloaded',sum('sha256' in r for r in results),'of',len(results),'errors',[r['component'] for r in results if 'error' in r])
