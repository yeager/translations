import json,re
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text())
initial={x['string_id']:x for x in json.loads((D/'live.json').read_text())}
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
BASE='https://rest.api.transifex.com';RID='o:openxcom:p:openxcom-mods:r:commendations-mod'
S=requests.Session();S.headers.update({'Authorization':'Bearer '+conf['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
def get_all(endpoint,params):
 url=BASE+'/'+endpoint;out=[]
 while url:
  r=S.get(url,params=params,timeout=90);r.raise_for_status();j=r.json();out.extend(j['data']);url=j.get('links',{}).get('next');params=None
 return out
def current():
 ss=get_all('resource_strings',{'filter[resource]':RID});ts=get_all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'})
 return {x['id']:x for x in ss},{x['relationships']['resource_string']['data']['id']:x for x in ts}
sm,tm=current();assert len(sm)==len(rows)==183,(len(sm),len(rows))
for x in rows:
 assert sm[x['string_id']]['attributes']['strings'].get('other','')==x['source'].get('other',''),'source drift '+x['key']
 live=tm.get(x['string_id']);assert live and live['id']==x['translation_id'],'translation ID drift '+x['key']
 assert (live['attributes'].get('strings') or {}).get('other','')==(initial[x['string_id']].get('target') or {}).get('other',''),'live target drift; refusing to overwrite '+x['key']
pat=re.compile(r'\{[^{}]+\}')
for x in rows:assert sorted(pat.findall(x['source'].get('other','')))==sorted(pat.findall(x['target'].get('other',''))),'placeholder mismatch '+x['key']
patch=[x for x in rows if (tm[x['string_id']]['attributes'].get('strings') or {}).get('other','')!=x['target']['other']]
for i in range(0,len(patch),80):
 batch=patch[i:i+80];payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']['other']}}} for x in batch]}
 r=S.patch(BASE+'/resource_translations',json=payload,timeout=120);r.raise_for_status();print('updated',i+1,'-',i+len(batch))
sm,tm=current();read=[]
for x in rows:
 a=tm[x['string_id']]['attributes'];val=(a.get('strings') or {}).get('other','');assert val==x['target']['other'],'readback mismatch '+x['key']
 read.append({**x,'readback':val,'reviewed_after_translation':a.get('reviewed'),'proofread_after_translation':a.get('proofread')})
flag_error=None
try:
 payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]};r=S.patch(BASE+'/resource_translations',json=payload,timeout=120);r.raise_for_status()
except requests.RequestException as e:flag_error=f'{type(e).__name__}: {e.response.status_code if e.response is not None else "network"}'
sm,tm=current()
for rec in read:
 a=tm[rec['string_id']]['attributes'];rec['reviewed_after_flag_attempt']=a.get('reviewed');rec['proofread_after_flag_attempt']=a.get('proofread');rec['readback_after_flag_attempt']=(a.get('strings') or {}).get('other','');assert rec['readback_after_flag_attempt']==rec['target']['other'],'post-flag mismatch '+rec['key']
summary={'resource':RID,'rows_manually_reviewed':len(rows),'target_updates':len(patch),'targets_read_back':sum(x['readback_after_flag_attempt']==x['target']['other'] for x in read),'reviewed_flags_true':sum(x['reviewed_after_flag_attempt'] is True for x in read),'proofread_flags_true':sum(x['proofread_after_flag_attempt'] is True for x in read),'reviewed_flag_api_error':flag_error,'source_drift':0,'snapshot_target_drift':0}
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');(D/'api-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False))
