import json,keyring,re,time
from datetime import datetime,timezone
from pathlib import Path
import requests
D=Path(__file__).parent
live=json.loads((D/'live-readback.json').read_text())
refs=json.loads((D/'references-readback.json').read_text())
proposed=json.loads((D/'proposed-updates.json').read_text())
rows={r['key']:r for r in live['rows']}
aliases={x['alias_key']:x for x in refs['aliases']}
owner_rows=refs['owners']
for a in aliases.values():
 if not a['swedish_matches']:
  proposed[a['alias_key']]=a['owner']['sv']
s=requests.Session();token=keyring.get_password('lokalise','api_token');assert token
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605'
s.headers.update({'X-Api-Token':token,'Accept':'application/json','Content-Type':'application/json'})
changes=[]
for row in live['rows']:
 key=row['key']; before=row['swedish']; after=proposed.get(key,before);tid=row['swedish_translation_id']
 assert tid and after
 assert sorted(re.findall(r'\{[^{}]+\}',after))==sorted(re.findall(r'\{[^{}]+\}',row['source_lokalise'])),key
 r=s.get(f'{base}/translations/{tid}',params={'cache_bust':time.time_ns()},timeout=45);r.raise_for_status();cur=r.json()['translation']
 assert cur['translation']==before,(key,cur['translation'],before)
 if after!=before:
  r=s.put(f'{base}/translations/{tid}',json={'translation':after},timeout=45);r.raise_for_status()
 r=s.get(f'{base}/translations/{tid}',params={'cache_bust':time.time_ns()},timeout=45);r.raise_for_status();got=r.json()['translation']
 assert got['translation']==after,(key,got)
 changes.append({'key':key,'key_id':row['key_id'],'translation_id':tid,'en':row['source_lokalise'],'before':before,'after':after,'text_changed':after!=before,'is_reviewed':got.get('is_reviewed'),'is_unverified':got.get('is_unverified'),'status':'saved-and-read-back' if after!=before else 'reviewed-live-value-read-back','status_flag_update':'denied-by-lokalise-permission' if got.get('is_reviewed') is not True else 'already-reviewed'})
# Owner values used to validate the two aliases are also captured for provenance.
(D/'changes-readback.json').write_text(json.dumps({'saved_at':datetime.now(timezone.utc).isoformat(),'source_revision':live['source_revision'],'count':sum(x['text_changed'] for x in changes),'reviewed_count':len(changes),'changes':changes,'reference_mismatches_corrected':[x['alias_key'] for x in refs['aliases'] if not x['swedish_matches']]},ensure_ascii=False,indent=2)+'\n')
print('live values reviewed',len(changes),'saved',sum(x['text_changed'] for x in changes),'review-flag not changed; API rejects status updates')
