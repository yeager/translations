import json,re,requests
from pathlib import Path
D=Path(__file__).parent;T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});rows=json.loads((D/'cookbook-targets.json').read_text());writes=[]
def placeholders(text):return sorted(re.findall(r'%\d+\$s|%[udsn]|%s',text))
for x in rows:
 for form,target in x['target'].items():assert placeholders(x['source_forms'][form])==placeholders(target),(x['source_forms'][form],target)
 p={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target']}}};r=s.patch('https://rest.api.transifex.com/resource_translations/'+x['id'],json=p,timeout=90);r.raise_for_status();writes.append(r.json())
(D/'api-write-response.json').write_text(json.dumps({'data':writes},ensure_ascii=False,indent=2)+'\n');reads=[]
for x in rows:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=60);r.raise_for_status();z=r.json()['data'];a=z['attributes'];got=a.get('strings') or {};assert got==x['target'],(x['id'],got,x['target']);assert a.get('reviewed') is False and a.get('proofread') is False;reads.append({'id':x['id'],'target':got,'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
(D/'api-readback.json').write_text(json.dumps({'verified':len(reads),'rows':reads},ensure_ascii=False,indent=2)+'\n');print('Patched and verified',len(reads),'strings /',sum(len(x['target']) for x in rows),'forms; reviewer flags remain false')
