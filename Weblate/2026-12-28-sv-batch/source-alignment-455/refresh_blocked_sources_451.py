import requests,time,json,polib,collections,pathlib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
keys=['helixscreen/helixscreen','darktable/darktable-ui','abstract-play/gameslib-results','libreget/frontend','yumaplayer/yumaplayer','openhangar/openhangar','meadowboard/web','rotorflight/rotorflight-configurator','pokemon-studio/pokemon-studio']
root=pathlib.Path('source-refresh-451');root.mkdir(exist_ok=True)
report={}
for key in keys:
 f=root/(key.replace('/','--')+'.po')
 if not f.exists():
  for i in range(5):
   r=s.get('https://hosted.weblate.org/api/translations/'+key+'/en/file/',params={'format':'po'},timeout=90)
   if r.status_code!=429:break
   delay=int(r.headers.get('Retry-After','60'))
   if delay>180:raise RuntimeError('Rate limited '+str(delay))
   time.sleep(delay+2)
  r.raise_for_status();p=polib.pofile(r.text)
  if not p:raise RuntimeError('Empty export '+key)
  f.write_bytes(r.content);time.sleep(3)
 p=polib.pofile(str(f))
 old=json.load(open('blocked-units-422/'+key.replace('/','--')+'.json'))['rows']
 a=collections.Counter((x.get('context') or '',x['source'][0],x['source'][1] if len(x['source'])>1 else '') for x in old)
 b=collections.Counter((e.msgctxt or '',e.msgstr or e.msgid,e.msgid_plural or '') for e in p)
 added=list((b-a).elements());removed=list((a-b).elements())
 report[key]={'old':sum(a.values()),'current':sum(b.values()),'added':added,'removed':removed}
 (root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(key,'old',sum(a.values()),'current',sum(b.values()),'added',len(added),'removed',len(removed),flush=True)
