import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; batch=json.load(open(p/'pantry-reviewed-batch-023.json'))
token=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET']),respect_retry_after_header=True)))
out=[]
for row in batch['rows']:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); q.raise_for_status(); strings=q.json()['data']['attributes']['strings']; assert strings==row['target']; out.append({'source_id':row['source_id'],'translation_id':row['translation_id'],'strings':strings,'matches_reviewed_target':True})
(p/'pantry-reviewed-batch-023-readback.json').write_text(json.dumps({'resource':'pantry','batch_number':23,'verified_count':len(out),'readback':out},ensure_ascii=False,indent=2)+'\n'); print('API readback:',len(out),'entries; all forms match')
