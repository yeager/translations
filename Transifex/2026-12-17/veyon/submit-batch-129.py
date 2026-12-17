import json
from pathlib import Path
from urllib.parse import urlencode
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
RID='o:veyon-solutions:p:veyon:r:veyon_50'
rows=json.loads((P/'review-batch-129.json').read_text())
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
base='https://rest.api.transifex.com';before=[];patch=[]
# Confirm every target's source and live value from a fresh resource query before writing.
url=base+'/resource_translations?'+urlencode({'filter[resource]':RID,'filter[language]':'l:sv','include':'resource_string'});fresh=[];included={}
while url:
 r=s.get(url,timeout=60);r.raise_for_status();b=r.json();fresh+=b.get('data',[]);included.update({x['id']:x for x in b.get('included',[])});url=b.get('links',{}).get('next')
current={}
for tr in fresh:
 sid=tr.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=tr.get('attributes',{});current[tr['id']]={'source':included.get(sid,{}).get('attributes',{}).get('strings',{}),'target':a.get('strings',{}),'reviewed':a.get('reviewed')}
assert len(current)==1131,len(current)
for x in rows:
 c=current.get(x['translation_id']);assert c and c['source']==x['source'],x['translation_id'];assert x['resource']==RID
 before.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':c['source'],'target':c['target']})
 if c['target']!=x['target']:patch.append({'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['target']}})
for i in range(0,len(patch),50):
 r=s.patch(base+'/resource_translations',json={'data':patch[i:i+50]},timeout=120)
 if r.status_code not in (200,202):raise RuntimeError(f'patch failed {r.status_code}: {r.text[:500]}')
# Freshly read the entire resource again and verify all reused translations.
s.headers['Accept']='application/vnd.api+json';url=base+'/resource_translations?'+urlencode({'filter[resource]':RID,'filter[language]':'l:sv','include':'resource_string'});fresh=[];included={}
while url:
 r=s.get(url,timeout=60);r.raise_for_status();b=r.json();fresh+=b.get('data',[]);included.update({x['id']:x for x in b.get('included',[])});url=b.get('links',{}).get('next')
current={}
for tr in fresh:
 sid=tr.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=tr.get('attributes',{});current[tr['id']]={'source':included.get(sid,{}).get('attributes',{}).get('strings',{}),'target':a.get('strings',{}),'reviewed':a.get('reviewed')}
read=[]
for x in rows:
 c=current[x['translation_id']];assert c['source']==x['source'] and c['target']==x['target'],x['translation_id'];read.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':c['source'],'target':c['target'],'reviewed':c['reviewed']})
(P/'review-batch-129-api-actions.json').write_text(json.dumps({'preflight':before,'patched':len(patch),'patch_history':patch},ensure_ascii=False,indent=2)+'\n')
(P/'review-batch-129-readback.json').write_text(json.dumps({'records':read,'confirmed':len(read),'resource_readback_count':len(fresh),'patched':len(patch)},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'patched':len(patch),'confirmed':len(read),'full_resource_readback':len(fresh)}))
