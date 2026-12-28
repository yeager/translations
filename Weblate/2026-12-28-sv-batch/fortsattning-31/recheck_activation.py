import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
keys=['helixscreen/helixscreen','darktable/darktable-ui','abstract-play/gameslib-results','libreget/frontend','yumaplayer/yumaplayer','openhangar/openhangar','meadowboard/web','rotorflight/rotorflight-configurator','pokemon-studio/pokemon-studio']
out={}
for key in keys:
 try:
  r=s.get('https://hosted.weblate.org/api/translations/'+key+'/sv/',timeout=90)
  if r.status_code==429:print('rate limited',r.headers.get('Retry-After'),flush=True);break
  result={'check':r.status_code}
  if r.status_code==404:
   time.sleep(3);r=s.post('https://hosted.weblate.org/api/components/'+key+'/translations/',json={'language_code':'sv'},timeout=90)
   result.update({'create':r.status_code,'detail':r.text[:400] if not r.ok else ''})
  elif r.ok:result['total']=r.json().get('total')
  out[key]=result;print(key,result,flush=True)
 except requests.RequestException as e:out[key]={'error':type(e).__name__}
 open('activation-recheck.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
 time.sleep(3)
