import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/omniget/frontend-json/sv/units/'
def req(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=90,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
j=req('GET',base,params={'q':'state:untranslated','page_size':100})
u=next(x for x in j['results'] if x['context']=='guildchat.signin.token_where')
source='In the web app, open the developer tools, go to Network, pick any request to discord.com/api and copy the Authorization header.'
target='Öppna utvecklarverktygen i webbappen, gå till Nätverk, välj en begäran till discord.com/api och kopiera Authorization-huvudet.'
assert u['source']==[source] and u['target']==[''] and not u['approved']
req('PATCH',u['url'],json={'target':[target],'state':20})
v=req('GET',u['url']);assert v['target']==[target]
Path('omniget-token-help-391-readback.json').write_text(json.dumps({'context':u['context'],'source':source,'target':target,'verified':True},ensure_ascii=False,indent=2))
print('Verifierad',u['context'])
