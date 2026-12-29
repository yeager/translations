import requests,time,json
from auth import token
from pathlib import Path
s=requests.Session();s.headers['Authorization']='Token '+token()
keys=['helixscreen/helixscreen','darktable/darktable-ui','abstract-play/gameslib-results','libreget/frontend','yumaplayer/yumaplayer','openhangar/openhangar','meadowboard/web','rotorflight/rotorflight-configurator','pokemon-studio/pokemon-studio']
prior=json.load(open('activation-recheck.json'));out={}
for key in keys:
 while True:
  r=s.get('https://hosted.weblate.org/api/components/'+key+'/',timeout=60)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 if r.ok:
  j=r.json()
  out[key]={'http':200,**{k:j.get(k) for k in ['new_lang','effective_new_lang','language_regex','filemask','template','web_url']},'last_activation':prior.get(key)}
 else:out[key]={'http':r.status_code}
 Path('activation-settings-401.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(key,out[key].get('effective_new_lang'),out[key].get('language_regex'),flush=True)
 time.sleep(3)
