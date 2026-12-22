import json,time
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
E={l.split('=',1)[0]:l.split('=',1)[1].strip().strip('"\'') for l in (Path.home()/'.config/l10n/hosted-weblate.env').read_text().splitlines() if '=' in l and not l.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Token '+E['HOSTED_WEBLATE_TOKEN'],'Accept':'application/json'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=5,connect=5,read=3,status=5,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET',)),respect_retry_after_header=True)))
P=Path(__file__).parent
for component in ['immich','glossary']:
 url=f'https://hosted.weblate.org/api/translations/immich/{component}/sv/units/?page_size=100'
 units=[]
 while url:
  r=s.get(url,timeout=120); r.raise_for_status(); d=r.json(); units.extend(d['results']); url=d.get('next')
  print(component,len(units),'/',d.get('count'),flush=True)
 (P/f'{component}-units.json').write_text(json.dumps(units,ensure_ascii=False,indent=2)+'\n')
 print('saved',component,len(units))
