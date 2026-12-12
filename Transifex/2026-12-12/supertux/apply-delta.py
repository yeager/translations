import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.load(open(D/'changed-targets-review.json'))
writes=[x for x in rows if x['reviewed_target_forms']!=x['target_forms']]
read=[]
for x in writes:
    url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
    q=s.get(url,timeout=40); q.raise_for_status(); attrs=q.json()['data']['attributes']; live=attrs.get('strings') or {}
    if live!=x['target_forms']:
        raise SystemExit('Live value changed after snapshot; inspect before writing '+x['translation_id'])
    payload={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':x['reviewed_target_forms']}}}
    q=s.patch(url,json=payload,timeout=60); q.raise_for_status()
    q=s.get(url,timeout=40); q.raise_for_status(); actual=q.json()['data']['attributes'].get('strings') or {}
    read.append({'translation_id':x['translation_id'],'source':x['source_forms'],'expected':x['reviewed_target_forms'],'actual':actual,'match':actual==x['reviewed_target_forms']})
(D/'manual-corrections-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'manual_rows':sum(x['review_basis']=='manual_line_review' for x in rows),'tm_reused_rows':sum(x['review_basis']=='exact_same_resource_source_target_in_tm' for x in rows),'corrections':len(writes),'readback':len(read),'all_match':all(x['match'] for x in read)},ensure_ascii=False))
