import gzip,json,time
from pathlib import Path
import requests
ROOT=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-translations-main-20261208/Transifex/2026-12-12/stellarium-core')
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'};BASE='https://rest.api.transifex.com';RID='o:stellarium:p:stellarium:r:po-stellarium-planetary-features-stellarium-planetary-features-pot--master';s=requests.Session()
def fetch(reviewed):
 params={'filter[resource]':RID,'filter[language]':'l:sv','filter[reviewed]':'true' if reviewed else 'false','include':'resource_string'};url=BASE+'/resource_translations';rows=[]
 while url:
  for attempt in range(8):
   r=s.get(url,headers=H,params=params if url==BASE+'/resource_translations' else None,timeout=90)
   if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
   r.raise_for_status();break
  else:raise RuntimeError('repeated API failure')
  data=r.json();strings={o['id']:o for o in data.get('included',[])}
  for x in data['data']:
   a=x['attributes'];srid=x['relationships']['resource_string']['data']['id'];src=strings[srid]['attributes']
   rows.append({'id':x['id'],'resource_string_id':srid,'source':src.get('strings',{}).get('other',''),'source_forms':src.get('strings',{}),'target':a.get('strings',{}).get('other',''),'target_forms':a.get('strings',{}),'context':src.get('context') or '', 'reviewed':a.get('reviewed')})
  url=data.get('links',{}).get('next')
  # Transifex returns an absolute next URL with its own cursor and filters.
  # Do not pass params again on these URLs or requests will duplicate filters.
 return rows
unreviewed=fetch(False);reviewed=fetch(True)
if len(unreviewed)+len(reviewed)!=23227:raise RuntimeError(f'API row count mismatch: {len(unreviewed)} + {len(reviewed)}')
for name,rows in [('planetary-features-unreviewed-live-20261212.json.gz',unreviewed),('planetary-features-reviewed-live-20261212.json.gz',reviewed),('planetary-features-live-20261212.json.gz',reviewed+unreviewed)]:
 tmp=Path(str(ROOT/name)+'.tmp')
 with gzip.open(tmp,'wt',encoding='utf-8') as f:json.dump(rows,f,ensure_ascii=False,separators=(',',':'))
 tmp.replace(ROOT/name)
print('API translated rows: reviewed',len(reviewed),'unreviewed',len(unreviewed),'total',len(reviewed)+len(unreviewed),'untranslated',23227-len(unreviewed)-len(reviewed))
