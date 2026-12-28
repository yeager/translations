import requests,time,json,pathlib,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/openhangar/openhangar/en/units/?page_size=1000'
rows=[]
while u:
 for n in range(6):
  try:
   r=s.get(u,timeout=120)
   if r.status_code==429:time.sleep(min(180,int(r.headers.get('Retry-After','15'))));continue
   r.raise_for_status();break
  except requests.RequestException:
   if n==5:raise
   time.sleep(5*(n+1))
 else:raise RuntimeError('rate limit')
 j=r.json();rows.extend(j['results']);u=j['next'];print(len(rows),'/',j['count'],flush=True)
 pathlib.Path('openhangar-source-units.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 time.sleep(3)
assert len(rows)==len(set(x['id_hash'] for x in rows))
d=pathlib.Path('blocked-draft-input/openhangar/openhangar');d.mkdir(parents=True,exist_ok=True)
p=polib.POFile();p.metadata={'Language':'en','Content-Type':'text/plain; charset=UTF-8'}
manifest=[]
for i,x in enumerate(rows):
 a=x['source'];manifest.append({'index':i,'id_hash':x['id_hash'],'source':a,'context':x['context'],'location':x['location']})
 p.append(polib.POEntry(msgctxt=str(x['id_hash']),msgid=a[0],msgid_plural=a[1] if len(a)>1 else ''))
p.save(str(d/'source.po'));(d/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
