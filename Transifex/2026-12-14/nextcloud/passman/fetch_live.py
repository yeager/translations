import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
s=requests.Session();s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],respect_retry_after_header=True)))
out=pathlib.Path(__file__).parent
for kind,endpoint in [('translations','resource_translations'),('sources','resource_strings')]:
 u='https://rest.api.transifex.com/'+endpoint;params={'filter[resource]':'o:nextcloud:p:nextcloud:r:passman'}
 if kind=='translations':params['filter[language]']='l:sv'
 rows=[]
 while u:
  r=s.get(u,headers=h,params=params,timeout=90);r.raise_for_status();d=r.json();rows.extend(d['data']);u=d.get('links',{}).get('next');params=None
 (out/f'passman-live-{kind}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(kind,len(rows))
