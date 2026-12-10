import json, time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text())
conf={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);conf[k]=v.strip().strip('"\'')
TOKEN=conf['TRANSIFEX_TOKEN']
BASE='https://rest.api.transifex.com'
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
S=requests.Session()
S.headers.update(H)
RID='o:openxcom:p:openxcom-mods:r:brutal-ai'

def get_all(endpoint,params):
 url=BASE+'/'+endpoint;out=[]
 while url:
  r=S.get(url,params=params,timeout=90);r.raise_for_status();j=r.json();out.extend(j['data']);url=j.get('links',{}).get('next');params=None
 return out

def current():
 ss=get_all('resource_strings',{'filter[resource]':RID})
 ts=get_all('resource_translations',{'filter[resource]':RID,'filter[language]':'l:sv'})
 sm={x['id']:x for x in ss}; tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 return sm,tm
sm,tm=current()
assert len(sm)==len(rows)==118, (len(sm),len(rows))
for x in rows:
 s=sm[x['string_id']]
 assert s['attributes']['strings'].get('other')==x['source'].get('other'), 'source changed '+x['string_id']
 live=tm.get(x['string_id'])
 assert live and live['id']==x['translation_id'], 'translation ID changed '+x['string_id']
 old=(live['attributes'].get('strings') or {}).get('other')
 expected=(x.get('target') or {}).get('other')
 initial=(json.loads((D/'live.json').read_text()))
 initial={q['string_id']:q for q in initial}[x['string_id']]
 old_initial=(initial.get('target') or {}).get('other')
 assert old==old_initial, f'live target changed since snapshot: {x["key"]}'
 if old==expected: continue
 if old is not None and old!='':
  print('REVIEWED REPLACEMENT',x['key'],'old target found; proposed replacement remains manual')
patch=[x for x in rows if (tm[x['string_id']]['attributes'].get('strings') or {}).get('other')!=x['target']['other']]
for i in range(0,len(patch),80):
 batch=patch[i:i+80]
 payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']['other']}}} for x in batch]}
 r=S.patch(BASE+'/resource_translations',json=payload,timeout=120);r.raise_for_status()
 print('saved batch',i+1,'-',i+len(batch))
# Freshly read every source/translation after writes.
sm,tm=current();read=[]
for x in rows:
 a=tm[x['string_id']]['attributes'];val=(a.get('strings') or {}).get('other')
 rec={**x,'readback':val,'reviewed_after_translation':a.get('reviewed'),'proofread_after_translation':a.get('proofread')}
 if val!=x['target']['other']:raise RuntimeError('translation readback mismatch '+x['string_id'])
 read.append(rec)
flag_error=None
try:
 payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]}
 r=S.patch(BASE+'/resource_translations',json=payload,timeout=120);r.raise_for_status()
except requests.RequestException as e:
 flag_error=f'{type(e).__name__}: {e.response.status_code if e.response is not None else "network"}'
# One fresh live readback after the flag attempt, including targets and reviewer flags.
sm,tm=current()
for rec in read:
 a=tm[rec['string_id']]['attributes'];rec['reviewed_after_flag_attempt']=a.get('reviewed');rec['proofread_after_flag_attempt']=a.get('proofread')
 rec['readback_after_flag_attempt']=(a.get('strings') or {}).get('other')
 if rec['readback_after_flag_attempt']!=rec['target']['other']:raise RuntimeError('post-flag readback mismatch '+rec['string_id'])
summary={'resource':RID,'rows_reviewed':len(rows),'target_updates':len(patch),'targets_read_back':sum(x['readback_after_flag_attempt']==x['target']['other'] for x in read),'reviewed_flags_true':sum(x['reviewed_after_flag_attempt'] is True for x in read),'proofread_flags_true':sum(x['proofread_after_flag_attempt'] is True for x in read),'flag_patch_error':flag_error,'source_drift':0,'snapshot_target_drift':0}
(D/'readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
(D/'api-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
