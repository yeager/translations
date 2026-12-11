import json,time
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import requests
ROOT=Path(__file__).resolve().parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'};B='https://rest.api.transifex.com'
resources=json.loads((ROOT/'resources.json').read_text())
def fetch(r):
 s=requests.Session()
 for n in range(8):
  q=s.get(B+'/resource_language_stats/'+r['id']+':l:sv',headers=H,timeout=60)
  if q.status_code==429 or q.status_code>=500:time.sleep(min(2**n,30));continue
  q.raise_for_status();return q.json()['data']
 raise RuntimeError(r['name'])
with ThreadPoolExecutor(max_workers=5) as pool:
 stats=list(pool.map(fetch,resources))
(ROOT/'stats-live-current.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
attrs=[x['attributes'] for x in stats]
print('Resources',len(stats),'strings',sum(x['total_strings'] for x in attrs),'translated',sum(x['translated_strings'] for x in attrs),'reviewed',sum(x['reviewed_strings'] for x in attrs),'unreviewed',sum(x['total_strings']-x['reviewed_strings'] for x in attrs))
