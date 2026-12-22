import json,time
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=2,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
changes={
'Sold Beer Brands':'Ölmärken som säljs',
"[translate with synonyms or related terms for 'Sold Beer Brands', separated by commas]":'ölmärken, ölsorter, ölutbud, öl som säljs',
'Fully serviced and has additional amenities like a laundry, swimming pool or similar recreation facilities':'Komplett service med extra bekvämligheter, till exempel tvättstuga, pool eller liknande fritidsanläggningar',
'Canoe Access':'Kanotiläggningsplats',
'Accessible Spaces':'Tillgänglighetsanpassade platser',
'Capacity (Persons)':'Kapacitet (personer)',
'Capacity (Tents)':'Kapacitet (tält)',
"[translate with synonyms or related terms for 'Toilet Disposal', separated by commas]":'latrintömning, tömning av latrin, tömningsstation för latrin, toalettömning, tömning av kemtoalett',
'Side-Hipped':'Sidovalmat tak',
'Pole / Stake':'Stolpe/påle',
'Preferred Channel Port':'Föredragen farled åt babord',
}
rows=json.load(open(P/'unreviewed-gap.json')); bysrc={r['source'].get('other',''):[] for r in rows}; source_by_id={r['id']:r['source'].get('other','') for r in rows}
for r in rows:bysrc.setdefault(r['source'].get('other',''),[]).append(r)
proposals=[]
for src,new in changes.items():
 matches=bysrc.get(src,[])
 if not matches: raise SystemExit('missing source '+src)
 for r in matches:
  old=r['target'].get('other','')
  if old==new: continue
  proposals.append({'id':r['id'],'resource':r['resource'],'source':src,'old':old,'target':new})
for n,p in enumerate(proposals,1):
 u='https://rest.api.transifex.com/resource_translations/'+p['id']
 g=s.get(u,timeout=60); g.raise_for_status(); d=g.json()['data']; a=d['attributes']; src=source_by_id.get(p['id'])
 if src!=p['source']: raise SystemExit('source changed '+p['id'])
 if a.get('strings',{}).get('other')!=p['old']: raise SystemExit('target changed '+p['id'])
 if a.get('reviewed') is True: raise SystemExit('review locked '+p['id'])
 body={'data':{'id':p['id'],'type':'resource_translations','attributes':{'strings':{'other':p['target']}}}}
 q=s.patch(u,json=body,timeout=60); q.raise_for_status()
 verify=s.get(u,timeout=60); verify.raise_for_status(); got=verify.json()['data']['attributes'].get('strings',{}).get('other')
 if got!=p['target']: raise SystemExit('readback mismatch '+p['id'])
 p['readback']=got
 time.sleep(.2)
(P/'corrections-readback.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n')
print('submitted and readback verified',len(proposals))
