import json,time,urllib.request,urllib.error
from pathlib import Path
D=Path(__file__).parent
p=Path('/home/yeager/.config/l10n/hosted-weblate.env')
token=next(x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if x.startswith('HOSTED_WEBLATE_TOKEN='))
headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'}
def call(req):
 for attempt in range(8):
  try:
   with urllib.request.urlopen(req,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code not in (429,500,502,503,504) or attempt==7: raise
   time.sleep(min(2**attempt,20))
  except (urllib.error.URLError,TimeoutError) as e:
   if attempt==7: raise
   time.sleep(min(2**attempt,20))
def get(url):
 return call(urllib.request.Request(url,headers=headers))
def patch(uid,target):
 data=json.dumps({'target':[target],'state':20,'fuzzy':False},ensure_ascii=False).encode()
 return call(urllib.request.Request(f'https://hosted.weblate.org/api/units/{uid}/',data=data,method='PATCH',headers=headers))
proposals=json.loads((D/'catalog-review-proposals.json').read_text())
gloss=json.loads((D/'glossary-review.json').read_text())['rows']
changed=[x for x in proposals+gloss if x['old_target']!=x['new_target']]
log=D/'api-patch-log.jsonl'; prior={}
if log.exists():
 for line in log.read_text().splitlines():
  if line.strip():
   q=json.loads(line);prior[q['id']]=q
for i,x in enumerate(changed,1):
 uid=x['id']; current=get(f'https://hosted.weblate.org/api/units/{uid}/')
 if current.get('source',[None])[0]!=x['source']:
  raise RuntimeError(f"Source changed for unit {uid}: {current.get('source')}")
 now=(current.get('target') or [''])[0]
 if now!=x['new_target']:
  if now!=x['old_target']:
   raise RuntimeError(f"Target changed independently for unit {uid}: {now!r}")
  result=patch(uid,x['new_target'])
  if (result.get('target') or [''])[0]!=x['new_target']:
   raise RuntimeError(f"PATCH response mismatch for unit {uid}")
 rec={'id':uid,'source':x['source'],'target':x['new_target'],'patch_response_verified':True}
 if prior.get(uid)!=rec:
  with log.open('a') as f:f.write(json.dumps(rec,ensure_ascii=False)+'\n')
 if i%50==0: print('PATCHED',i,'/',len(changed),flush=True)
# Full paginated component readbacks.
readbacks={}
for slug in ['countries-languages','glossary']:
 url=f'https://hosted.weblate.org/api/translations/tuner/{slug}/sv/units/?page_size=100';allrows=[]
 while url:
  page=get(url);allrows.extend(page.get('results',[]));url=page.get('next')
 readbacks[slug]=allrows
 (D/f'{slug}.readback.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
stats={}
for slug,rows in readbacks.items():
 byid={u['id']:u for u in rows}; props=[x for x in changed if x['id'] in byid]
 bad=[]
 for x in props:
  u=byid[x['id']]
  if (u.get('target') or [''])[0]!=x['new_target'] or u.get('fuzzy') or u.get('state')!=20: bad.append(x['id'])
 stats[slug]={'total':len(rows),'translated':sum(u.get('translated',False) for u in rows),'fuzzy':sum(u.get('fuzzy',False) for u in rows),'failing_checks':sum(u.get('has_failing_check',False) for u in rows),'reviewed':len(rows),'readback_checked':len(props),'readback_failures':bad}
if any(v['readback_failures'] for v in stats.values()): raise RuntimeError('readback mismatch: '+json.dumps(stats))
(D/'api-readback-summary.json').write_text(json.dumps({'reviewed_changes':len(changed),'readback':stats},ensure_ascii=False,indent=2)+'\n')
print('PATCHED',len(changed),'VERIFIED',sum(x['readback_checked'] for x in stats.values()),'STATS',json.dumps(stats,ensure_ascii=False))
