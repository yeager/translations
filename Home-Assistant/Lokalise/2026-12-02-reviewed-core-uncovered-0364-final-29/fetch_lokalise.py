import json,time,keyring,requests
from datetime import datetime,timezone
from pathlib import Path
D=Path(__file__).parent
candidate=json.loads((D.parent/'2026-12-02-reviewed-core-uncovered-0364-candidate-29.json').read_text())
items=candidate['keys']; assert len(items)==29 and len({x['key'] for x in items})==29
order=json.loads(Path('/home/yeager/Dokument/ChatGPT/l10n/.ha_lokalise_key_order_20261127.json').read_text()); idx={x['key']:str(x['key_id']) for x in order}
token=keyring.get_password('lokalise','api_token');assert token
s=requests.Session();s.headers.update({'X-Api-Token':token,'Accept':'application/json'})
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605/keys'
found={}
for start in range(0,len(items),20):
 chunk=items[start:start+20]; names=','.join(x['key'] for x in chunk)
 r=s.get(base,params={'filter_keys':names,'include_translations':1,'limit':500},timeout=60)
 if r.status_code==429:
  time.sleep(float(r.headers.get('Retry-After','10')));r=s.get(base,params={'filter_keys':names,'include_translations':1,'limit':500},timeout=60)
 r.raise_for_status()
 for k in r.json()['keys']:
  name=k['key_name']['other'];trs={x['language_iso']:x for x in k.get('translations',[])};found[name]=(k,trs)
 print('queried',min(start+20,len(items)),'/',len(items),'resolved',len(found),flush=True)
rows=[];missing=[]
for src in items:
 name=src['key']
 if name not in found:missing.append(name);continue
 k,trs=found[name];en=trs.get('en');sv=trs.get('sv')
 if not en or not sv:missing.append(name);continue
 names=k['key_name'];rows.append({'key':name,'source_core':src['source'],'key_id':str(k['key_id']),'key_names':names,'source_lokalise':en['translation'],'source_translation_id':str(en['translation_id']),'swedish':sv['translation'],'swedish_translation_id':str(sv['translation_id']),'is_plural':bool(k.get('is_plural')),'plural_translations':sv.get('plural_translations'),'is_archived':bool(k.get('is_archived')),'is_unverified':bool(sv.get('is_unverified')),'name_matches':all(v==name for v in names.values()),'cached_key_id_matches':idx.get(name)==str(k['key_id']) if name in idx else None,'source_matches_core_directly':src['source']==en['translation']})
out={'source_revision':candidate['source_revision'],'fetched_at':datetime.now(timezone.utc).isoformat(),'rows':rows,'issues':{'missing_from_lokalise_or_language':missing,'source_mismatches':[x['key'] for x in rows if not x['source_matches_core_directly']],'key_name_mismatches':[x['key'] for x in rows if not x['name_matches']],'cached_key_id_mismatches':[x['key'] for x in rows if x['cached_key_id_matches'] is False],'not_in_cached_key_order':[x['key'] for x in rows if x['cached_key_id_matches'] is None]}}
(D/'live-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('rows',len(rows),'issues',json.dumps(out['issues'],ensure_ascii=False))
print('blank',sum(not x['swedish'] for x in rows),'plural',sum(x['is_plural'] for x in rows),'unverified',sum(x['is_unverified'] for x in rows),'stale-cache',len(out['issues']['not_in_cached_key_order']))
