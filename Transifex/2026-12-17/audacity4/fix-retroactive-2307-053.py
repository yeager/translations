import json
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)))
B='https://rest.api.transifex.com'
rid='o:audacity:p:audacity:r:audacity4:s:86594ab63758a0cca18367e77de48684'
tid=rid+':l:sv'; source={'other':'Show clipping in waveform'}; old={'other':'Visa överstyrning i vågformen'}; target={'other':'Visa klippning i vågformen'}
r=s.get(B+'/resource_strings/'+rid,timeout=60); r.raise_for_status(); actual_source=r.json()['data']['attributes'].get('strings') or {}
t=s.get(B+'/resource_translations/'+tid,timeout=60); t.raise_for_status(); actual_target=t.json()['data']['attributes'].get('strings') or {}
if actual_source!=source or actual_target not in (old,target): raise SystemExit(json.dumps({'preflight_conflict':True,'source':actual_source,'target':actual_target},ensure_ascii=False))
if actual_target!=target:
 q=s.patch(B+'/resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':target}}},timeout=60); q.raise_for_status()
t=s.get(B+'/resource_translations/'+tid,timeout=60); t.raise_for_status(); got=t.json()['data']['attributes'].get('strings') or {}
obj={'row':2307,'resource_string_id':rid,'translation_id':tid,'source':actual_source,'previous_target':actual_target,'reviewed_target':target,'api_readback':got,'confirmed':got==target,'reason':'Retroactive semantic correction: “clipping” in the waveform is audio clipping, not overdriving/overload. Corrected to klippning; the same source/context wording is reviewed in batch 053.'}
(P/'retroactive-correction-2307-053.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'row':2307,'patched':actual_target!=target,'readback_confirmed':got==target},ensure_ascii=False))
if got!=target: raise SystemExit(1)
