import json,requests
from pathlib import Path
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent; all_rows=json.loads((P/'reviewed-rows-all.json').read_text());live=json.loads((P/'live-rows.json').read_text());byid={x['resource_string_id']:x for x in live};by_source={}
for x in live:by_source.setdefault((x['resource'],json.dumps(x['source_forms'],ensure_ascii=False,sort_keys=True)),[]).append(x)
rows=[]
for old in all_rows:
 matches=by_source.get((old['resource'],json.dumps(old['source'],ensure_ascii=False,sort_keys=True)),[])
 if len(matches)!=1:continue
 cur=matches[0]
 if cur['target_forms']!=old['reviewed_target']:
  rows.append({'resource':cur['resource'],'resource_string_id':cur['resource_string_id'],'translation_id':cur['translation_id'],'resource_row':old['resource_row'],'global_row':old['global_row'],'source':old['source'],'previous_reviewed_target':old['reviewed_target'],'old':cur['target_forms'],'target':cur['target_forms'].get('other',''),'note':'Live-target delta; re-reviewed in current project context.','review_date':'2026-12-17'})
fix={'Use groups of users with associated Intune devices':'Använd användargrupper med tillhörande Intune-enheter'}
for x in rows:
 src=x['source'].get('other','')
 if src in fix:x['target']=fix[src]
P.joinpath('review-batch-049.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
E={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'});s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')))))
base='https://rest.api.transifex.com';payload=[]
for x in rows:
 a=s.get(base+'/resource_strings/'+x['resource_string_id'],timeout=60);a.raise_for_status();src=a.json()['data']['attributes'].get('strings') or {}
 b=s.get(base+'/resource_translations/'+x['translation_id'],timeout=60);b.raise_for_status();oldlive=b.json()['data']['attributes'].get('strings') or {}
 if src!=x['source'] or oldlive!=x['old']:raise RuntimeError('Live source or target changed: '+x['resource_string_id'])
 if oldlive!={'other':x['target']}:payload.append({'id':x['translation_id'],'attributes':{'strings':{'other':x['target']}}})
if payload:
 r=s.patch(base+'/resource_translations',json={'data':[{'type':'resource_translations',**x} for x in payload]},timeout=120)
 if r.status_code not in (200,202):raise RuntimeError(f'PATCH failed {r.status_code} {r.text[:500]}')
read=[]
for x in rows:
 a=s.get(base+'/resource_strings/'+x['resource_string_id'],timeout=60);a.raise_for_status();src=a.json()['data']['attributes'].get('strings') or {}
 b=s.get(base+'/resource_translations/'+x['translation_id'],timeout=60);b.raise_for_status();t=b.json()['data']['attributes']
 if src!=x['source'] or (t.get('strings') or {})!={'other':x['target']}:raise RuntimeError('Readback mismatch '+x['resource_string_id'])
 read.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'source':src,'target':t['strings'],'reviewed_flag':t.get('reviewed'),'status':'readback-confirmed'})
(P/'review-batch-049-readback.json').write_text(json.dumps({'count':len(read),'records':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rereviewed':len(rows),'target_updates':len(payload),'readback_verified':True,'rows':[x['source']['other'] for x in rows]},ensure_ascii=False))
