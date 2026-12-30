import sys,json,requests,polib,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'cacti-sv'))
from credential import get_token
s=requests.Session();s.headers['Authorization']='Token '+get_token()
url='https://translate.cacti.net/api/translations/cacti/slowlog/sv/file/'
d=json.loads((root/'delta.json').read_text())
report={}
try:
 r=s.get(url,params={'format':'po'},timeout=40);report['preflight_http']=r.status_code
 if not r.ok:raise RuntimeError('preflight unavailable')
 po=polib.pofile(r.text)
 e=po.find(d['source'])
 if not e or e.fuzzy or e.obsolete:raise RuntimeError('source missing or fuzzy')
 if e.msgstr==d['after']:report['result']='already-correct'
 elif e.msgstr!=d['before']:report['result']='changed-since-review'
 else:
  out=polib.POFile();out.metadata=po.metadata
  out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d['after']))
  r=s.post(url,data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(out).encode(),'text/x-gettext-translation')},timeout=40)
  report['upload_http']=r.status_code
  if r.ok:
   time.sleep(2);r=s.get(url,params={'format':'po'},timeout=40);report['readback_http']=r.status_code
   back=polib.pofile(r.text).find(d['source']) if r.ok else None
   report['result']='verified' if back and back.msgstr==d['after'] else 'unconfirmed'
  else:report['result']='upload-unconfirmed'
except (requests.RequestException,RuntimeError) as e:
 report['result']='unconfirmed';report['error_type']=type(e).__name__
(root/'submission.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
