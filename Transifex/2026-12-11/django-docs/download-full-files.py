import json, time
from pathlib import Path
import requests

D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com/'
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
PROJECT='o:django:p:django-docs'
S=requests.Session()
def all_pages(endpoint, params):
    url=BASE+endpoint; out=[]
    while url:
        r=S.get(url,headers=H,params=params,timeout=90);r.raise_for_status();body=r.json();out.extend(body.get('data',[]));url=body.get('links',{}).get('next');params=None
    return out
resources=all_pages('resources',{'filter[project]':PROJECT})
(D/'resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2)+'\n')
for i,res in enumerate(resources,1):
    rid=res['id'];slug=res['attributes']['slug']
    body={'data':{'type':'resource_translations_async_downloads','relationships':{'resource':{'data':{'type':'resources','id':rid}},'language':{'data':{'type':'languages','id':'l:sv'}}},'attributes':{'callback_url':None,'content_encoding':'text','file_type':'default','mode':'default','pseudo':False}}}
    r=S.post(BASE+'resource_translations_async_downloads',headers=H,json=body,timeout=90);r.raise_for_status()
    status_url=r.headers.get('Content-Location') or r.json()['data']['links']['self']
    for _ in range(60):
        q=S.get(status_url,headers=H,allow_redirects=False,timeout=90)
        if q.status_code==303:
            blob=S.get(q.headers['Location'],timeout=90);blob.raise_for_status();break
        q.raise_for_status()
        state=q.json()['data']['attributes'].get('status')
        if state=='failed':raise RuntimeError(f'{slug}: Transifex export failed')
        time.sleep(2)
    else: raise TimeoutError(f'{slug}: export still pending')
    if not blob.content: raise RuntimeError(f'{slug}: empty export')
    path=D/f'{slug}.sv.po';path.write_bytes(blob.content)
    print(f'{i}/{len(resources)} {slug}: saved full translation file ({len(blob.content)} bytes)')
